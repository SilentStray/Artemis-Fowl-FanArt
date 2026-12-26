import hashlib,shutil,json
from pathlib import Path
from PIL import Image,ImageChops
R=Path("REPO"); L=R/"local-assets/AF-001/debut/concepts-1"; D=R/"characters/AF-001-artemis-fowl-ii"; O=D/"references/age-12"
h=lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()
S={"face":"references/off-front.png","face-sheet":"sheets/artemis-12-face-sheet-v3.png","body-sheet":"sheets/artemis-12-body-sheet-v3.png"}
out=[]
for k,p in S.items():
    a=Image.open(L/p).convert("RGB"); t=O/f"artemis-age12-v2-{k}.png"; assert not t.exists(); im=Image.new("RGB",a.size); im.paste(a); im.save(t,optimize=True)
    b=Image.open(t); assert not b.info and ImageChops.difference(a,b.convert("RGB")).getbbox() is None
    out.append({"view":k,"file":f"references/age-12/{t.name}","sha256":h(t),"original_sha256":h(L/p),"size":list(a.size)}); print(t.name,t.stat().st_size//1024,"KB")
src={}
heads={"front":"references/off-front.png","three-quarter-left":"references/off-tq-l.png","three-quarter-right":"references/off-tq-r.png","left":"references/off-side-l-2.png","right":"references/x-side-r.png","back":"jobs/s2-back/01.png"}
heads.update({f"expression-{k}":f"references/off-{k}.png" for k in("sly","brow","annoyed","thinking","surprised","worried","cold")})
body={"front":"jobs/v4-body-front/01.png","three-quarter":"jobs/v5-body-three-quarter/01.png","left":"references/x-body-left.png","right":"references/x-body-right.png","back":"jobs/v4-body-back/01.png"}
mk=lambda d:{k:{"local_file":p,"sha256":h(L/p)} for k,p in d.items()}
f=D/"face-manifest.json"; old=json.loads(f.read_text(encoding="utf-8"))
new={"character_id":"AF-001","variant":"debut","decision":"D-021","identity_locked":True,
 "locked_face":{"label":"cross X","image_sha256":h(L/"references/locked-face-v4-X-age12.png"),"local_path":"local-assets/AF-001/debut/concepts-1/references/locked-face-v4-X-age12.png","made_by":"Direct blend, 65 percent version E and 35 percent version 3; neck and collar repaired by the image model"},
 "approved_set":{"decision":"D-022","note":"PNG copies without embedded metadata; pixels identical to the originals. The jacket is made plain and the collar mark removed. Head and hair pixels are those the owner approved.","outfit_edit":{"job_prefix":"p1-","seeds":"20262001-20262011","method":"Image model redrew the jacket; only the area below the collar was then copied onto the approved pictures"},"files":out,"sheet_sources":{"folder":"local-assets/AF-001/debut/concepts-1 (local only)","face_sheet":mk(heads),"body_sheet":mk(body)}},
 "superseded":{"note":"Earlier face and views (D-014 to D-016). Kept for the record; do not use for new work.",**{k:v for k,v in old.items() if k not in("character_id","variant")}}}
f.write_text(json.dumps(new,ensure_ascii=False,indent=2)+"\n",encoding="utf-8",newline="\n")
c=D/"character.json"; j=json.loads(c.read_text(encoding="utf-8")); j["approved_reference"]={"view":"face","file":out[0]["file"],"sha256":out[0]["sha256"],"locked_face_sha256":new["locked_face"]["image_sha256"],"decision":"D-021, D-022"}; c.write_text(json.dumps(j,ensure_ascii=False,indent=2)+"\n",encoding="utf-8",newline="\n")
def sub(p,a,b): p=Path(p); s=p.read_text(encoding="utf-8"); assert s.count(a)==1,(p.name,a[:50],s.count(a)); p.write_text(s.replace(a,b),encoding="utf-8",newline="\n")
sub(D/"approvals.md","\n**Not approved yet:**",f"""| 2026-12-24 | Owner | **Locked face for age 12: cross X.** Replaces C soft | D-021, SHA-256 {new['locked_face']['image_sha256'][:16]} | Between version E and version 3, because version 3 alone looked about 14. |
| 2026-12-24 | Owner | **Face sheet and body sheet for age 12.** Replaces the D-016 set | D-022, SHA-256 {out[1]['sha256'][:16]} and {out[2]['sha256'][:16]} | Owner approved both sheets and asked for a plain suit and no mark on the collar. Both changes were made afterwards; the finished face sheet was shown to the owner with the push. |

**Not approved yet:**""")
r=D/"references/README.md"; s=r.read_text(encoding="utf-8").split("\n",1)[1]
r.write_text(f"""# Approved reference images - AF-001

## Use these: age 12, version 2 (D-021, D-022)
Private reference only: not for publication, and no rights to the underlying character are claimed. Do not replace these files; a new version needs the owner's approval and a new name. Hashes are in [face-manifest.json](../face-manifest.json).

![face](age-12/artemis-age12-v2-face.png)

![face sheet](age-12/artemis-age12-v2-face-sheet.png)

![body sheet](age-12/artemis-age12-v2-body-sheet.png)

## Superseded: version 1 (D-014 to D-016)
Kept for the record. The owner replaced this face because it looked about 9. Files in `age-12/` without `v2` in the name: `artemis-age12-face`, `-front`, `-three-quarter`, `-left`, `-right`, `-back`.
""",encoding="utf-8",newline="\n")
sub(D/"profile.md","age-12 face locked (D-014, face-manifest.json)","age-12 face locked (D-021) and reference sheets approved (D-022, face-manifest.json)")
dec=R/"DECISIONS.md"; s=dec.read_text(encoding="utf-8").rstrip()+f"""
| D-022 | 2026-12-24 | Owner approved | AF-001 age-12 face sheet and body sheet are the official reference set, with a plain charcoal suit and no mark on the collar. Published to the private repository at the owner's request. Supersedes the D-016 set, which is kept. |
| D-023 | 2026-12-24 | Owner decided | Make description profiles for all characters, races, creatures and technology before starting on Holly's pictures. The owner allowed the agent to read whatever passages this needs. Book text still never goes into Git: only short descriptions in our own words with locators. |
"""; dec.write_text(s,encoding="utf-8",newline="\n")
sub(R/"AGENTS.md","Consult CREATION-WORKFLOW.md for the limited AF-001","On 2026-12-24 the owner allowed reading the passages needed for description profiles of characters, races, creatures and technology (D-023); other uses still need permission. Consult CREATION-WORKFLOW.md for the earlier AF-001")
sub(R/"HANDOFF.md","ask again for other characters. Only the owner may verify entries.","widened to description profiles of all characters, races, creatures and technology on 2026-12-24 (D-023). Only the owner may verify entries.")
sub(R/"HANDOFF.md","## Findings to respect","""## State on 2026-12-24
- AF-001 at 12: face X locked (D-021); face sheet and body sheet are the official set (D-022). Files: `characters/AF-001-artemis-fowl-ii/references/age-12/artemis-age12-v2-*.png`. 3D is on hold (D-018).
- Descriptions from the books: every roster entry AF-002 to AF-050 has a `description.md`; also `characters/minor-characters.md`, `worldbuilding/species/profiles.md`, `worldbuilding/creatures.md` and `worldbuilding/technology.md`. All rows are unverified and come from targeted searches, not a line-by-line read.
- Locators read `AF-B<book> <section>/<block>` in the local index of the owner's copies. A local script confirmed that each passage exists, contains a keyword for the claim, and shares no run of six words with our wording. The agent also compared every row with its passage. That is not owner verification.
- Owner decisions open: keep or retire AF-024 (name not found in the books); spelling of AF-041.
- Next: first face ideas for Holly (AF-002) for the owner to choose from.

## Findings to respect""")
sub(R/"DASHBOARD.md","| Phase I profiles / audit plans | 8 / 8 |","| Phase I profiles / audit plans | 8 / 8 |\n| Description pages from the books | 49 roster entries plus AF-001's own profile; races, creatures and technology done; all unverified |")
sub(R/"DASHBOARD.md","| Approved reference sets, LoRAs, meshes and rigs | 0 / 8 |","| Approved reference sets | 1 / 8 (AF-001 at age 12, D-022) |\n| Approved LoRAs, meshes and rigs | 0 / 8 |")
B=R/"local-assets/_backups/AF-001-official-v2"; B.mkdir(parents=True)
fs=[L/v["local_file"] for g in(mk(heads),mk(body)) for v in g.values()]+[L/p for p in S.values()]+[L/"references/locked-face-v4-X-age12.png"]
lines=[]
for q in dict.fromkeys(fs): n=str(q.relative_to(L)).replace("\\","__").replace("/","__"); shutil.copy2(q,B/n); assert h(B/n)==h(q); lines.append(f"{h(q)}  {n}")
(B/"SHA256SUMS.txt").write_text("\n".join(lines)+"\n"); print("backup",len(lines))
