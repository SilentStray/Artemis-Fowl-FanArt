"""Local asset manifests and deterministic workflow compilation; no AI calls."""
import hashlib
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "local-assets"
SLUG = re.compile(r"[a-z0-9][a-z0-9_-]{0,63}\Z")
CHARACTER = re.compile(r"AF-\d{3}\Z")
HEX = re.compile(r"[a-f0-9]{64}\Z")
VIEWS = {"front", "side", "side-right", "back", "three-quarter", "face", "expression"}
IMAGE_EXTENSIONS = {".png", ".jpg", ".jpeg", ".webp"}
STAGES = {"concept", "reference"}

def registry():
    return json.loads((ROOT / "characters/registry.json").read_text(encoding="utf-8"))["characters"]

def character(cid):
    return next((r for r in registry() if r["id"] == cid), None)

def local_path(root, path):
    root = Path(root).resolve()
    p = Path(path)
    if p.is_absolute() or ".." in p.parts:
        raise ValueError("Use a relative path within the local asset workspace")
    target = (root / p).resolve()
    if not target.is_relative_to(root):
        raise ValueError("Path escapes local asset workspace")
    return target

def workspace(cid, variant, revision):
    if not CHARACTER.fullmatch(cid) or not character(cid):
        raise ValueError("Unknown character ID")
    if not SLUG.fullmatch(variant) or not SLUG.fullmatch(revision):
        raise ValueError("Use lowercase variant/revision slugs")
    return local_path(ASSETS, Path(cid) / variant / revision)

def sha256(path):
    with Path(path).open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()

def read_json(path):
    return json.loads(Path(path).read_text(encoding="utf-8-sig"))

def write_new(path, value):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("x", encoding="utf-8") as f:
        json.dump(value, f, ensure_ascii=False, indent=2)
        f.write("\n")

def initialize(cid, variant, revision):
    path = workspace(cid, variant, revision)
    if (path / "identity.json").exists():
        raise ValueError("Workspace already initialized")
    template = read_json(ROOT / "production/templates/identity.json")
    template.update(character_id=cid, variant=variant, identity_revision=revision)
    for folder in ("concepts", "references", "comfy", "blender", "renders", "exports", "jobs"):
        local_path(path, folder).mkdir(parents=True, exist_ok=True)
    write_new(local_path(path, "identity.json"), template)
    return path

def load_identity(path, cid, variant, revision):
    m = read_json(local_path(path, "identity.json"))
    if not isinstance(m, dict) or m.get("schema_version") != 1:
        raise ValueError("Unsupported identity schema")
    if (m.get("character_id"), m.get("variant"), m.get("identity_revision")) != (cid, variant, revision):
        raise ValueError("Identity key mismatch")
    if m.get("status") not in ("draft", "concept_approved", "identity_locked"):
        raise ValueError("Unknown identity status")
    return m

def validate_refs(path, m, required=()):
    refs = m.get("references")
    if not isinstance(refs, list):
        raise ValueError("References must be a list")
    approved = {}
    for ref in refs:
        if not isinstance(ref, dict) or ref.get("view") not in VIEWS:
            raise ValueError("Invalid reference view")
        if ref.get("status") != "approved":
            continue
        view = ref["view"]
        if view in approved:
            raise ValueError("Duplicate approved reference view: " + view)
        asset = local_path(path, ref["path"])
        if asset.suffix.lower() not in IMAGE_EXTENSIONS or not asset.is_file():
            raise ValueError("Missing or unsupported reference: " + view)
        if not isinstance(ref.get("sha256"), str) or not HEX.fullmatch(ref["sha256"]) or sha256(asset) != ref["sha256"]:
            raise ValueError("Reference hash mismatch: " + view)
        approved[view] = asset
    missing = set(required) - set(approved)
    if missing:
        raise ValueError("Missing approved views: " + ", ".join(sorted(missing)))
    return approved

def check_gate(path, m, stage):
    if stage not in {"concept", "reference", "blender"}:
        raise ValueError("Unknown production stage")
    for key in ("profile_commit", "specification_decision", "style_decision"):
        if not isinstance(m.get(key), str) or not m[key].strip():
            raise ValueError("Owner-reviewed " + key + " required")
    if stage != "concept":
        if m.get("status") != "identity_locked" or not m.get("identity_decision"):
            raise ValueError("Owner identity lock required")
        validate_refs(path, m, ("front", "side", "back") if stage == "blender" else ("face",))
    if stage == "blender":
        height = m.get("height_m")
        if type(height) not in (int, float) or not 0 < height <= 20:
            raise ValueError("Owner-approved height required")
    # These are manifest checks, not proof of genuine owner approval.

def reference_record(path, relative, view):
    if view not in VIEWS:
        raise ValueError("Unknown view")
    asset = local_path(path, relative)
    if asset.suffix.lower() not in IMAGE_EXTENSIONS or not asset.is_file():
        raise ValueError("Choose an existing supported image")
    return {"view": view, "path": asset.relative_to(path.resolve()).as_posix(),
            "sha256": sha256(asset), "status": "candidate"}

def compile_concept(checkpoint, positive, negative, seed, width=768, height=1024, steps=25):
    """Basic ComfyUI SD-family txt2img API graph; no identity guarantee."""
    if not isinstance(checkpoint, str) or not checkpoint.strip() or ".." in Path(checkpoint.replace("\\", "/")).parts:
        raise ValueError("Supply a local ComfyUI checkpoint name")
    if Path(checkpoint.replace("\\", "/")).is_absolute() or ":" in checkpoint:
        raise ValueError("Checkpoint must be a relative name")
    if not isinstance(positive, str) or not positive.strip() or not isinstance(negative, str):
        raise ValueError("Supply positive and negative prompt strings")
    if type(seed) is not int or not 0 <= seed < 2**64:
        raise ValueError("Seed must be an unsigned 64-bit integer")
    if any(type(n) is not int or n % 8 or not 256 <= n <= 1536 for n in (width, height)):
        raise ValueError("Dimensions must be multiples of eight between 256 and 1536")
    if type(steps) is not int or not 1 <= steps <= 100:
        raise ValueError("Steps must be 1–100")
    def node(kind, **inputs):
        return {"class_type": kind, "inputs": inputs}
    return {
        "1": node("CheckpointLoaderSimple", ckpt_name=checkpoint),
        "2": node("CLIPTextEncode", text=positive, clip=["1", 1]),
        "3": node("CLIPTextEncode", text=negative, clip=["1", 1]),
        "4": node("EmptyLatentImage", width=width, height=height, batch_size=1),
        "5": node("KSampler", model=["1", 0], positive=["2", 0], negative=["3", 0],
                  latent_image=["4", 0], seed=seed, steps=steps, cfg=6.0,
                  sampler_name="euler", scheduler="normal", denoise=1.0),
        "6": node("VAEDecode", samples=["5", 0], vae=["1", 2]),
        "7": node("SaveImage", images=["6", 0], filename_prefix="ArtemisStudio/concept"),
    }

def status():
    result = []
    for r in registry():
        phase = r.get("phase")
        if phase != 1:
            continue
        profile = read_json(ROOT / r["profile"])
        result.append({"id": r["id"], "name": r["name"],
                       "research": profile.get("research_status"),
                       "gates": profile.get("gates"), "lora": profile.get("lora", {}).get("status")})
    return result

def check_release(m, source):
    """Check declared approval fields and source hash; human review remains authoritative."""
    if not isinstance(m.get("release_decision"), str) or not m["release_decision"].strip():
        raise ValueError("Owner release decision required")
    qa = m.get("qa", {})
    if any(qa.get(k) != "approved" for k in ("identity", "multiview", "mesh", "rig", "release")):
        raise ValueError("All QA gates must be approved")
    if m.get("blender", {}).get("source_sha256") != sha256(source):
        raise ValueError("Approved Blender source hash mismatch")
