import sys,json,os,stat,shutil
from pathlib import Path
sys.path.insert(0,"."); from PIL import Image,ImageChops; from studio import core
W=core.workspace("AF-001","debut","concepts-1"); D=Path("characters/AF-001-artemis-fowl-ii"); G=D/"references/age-12"; G.mkdir(parents=True)
V=[("face","references/locked-face-soft.png","face"),("front","references/front-body-waistcoat.png","front"),("three-quarter","jobs/r11-three-quarter/01.png","three-quarter"),("left","jobs/r12-left/01.png","side"),("right","jobs/r12-right/01.png","side-right"),("back","jobs/r11-back/01.png","back")]
B=core.ROOT/"local-assets/_backups/AF-001-approved-views"; B.mkdir(parents=True); m=core.read_json(W/"identity.json"); m["references"]=[]; out=[]
for n,p,view in V:
    im=Image.open(W/p).convert("RGB"); dst=G/f"artemis-age12-{n}.png"; im.save(dst,optimize=True)
    assert ImageChops.difference(im,Image.open(dst).convert("RGB")).getbbox() is None and b"tEXt" not in dst.read_bytes()
    L=W/f"references/approved-{n}.png"; shutil.copy2(dst,L); shutil.copy2(dst,B/dst.name); os.chmod(L,stat.S_IREAD)
    rec=core.reference_record(W,f"references/approved-{n}.png",view) if view in core.VIEWS else None
    if rec: rec["status"]="approved"; m["references"].append(rec)
    else: print("view not in manifest list:",view)
    job=W/p; job=job.parent/"job.json"; j=json.loads(job.read_text(encoding="utf-8")) if job.exists() else {}
    out.append({"view":n,"file":f"references/age-12/{dst.name}","sha256":core.sha256(dst),"original_sha256":core.sha256(W/p),"size":list(im.size),"seed":(j.get("seeds") or [None])[0],"job_id":j.get("prompt_id"),"models":[x["name"] for x in j.get("models",[])]})
(W/"identity.json").write_text(json.dumps(m,indent=2)+"\n",encoding="utf-8"); core.check_gate(W,core.load_identity(W,"AF-001","debut","concepts-1"),"blender"); print("3D gate ok")
r=lambda p:Path(p).read_text(encoding="utf-8"); w=lambda p,s:Path(p).write_text(s,encoding="utf-8",newline="\n")
def sub(p,a,b): s=r(p); assert s.count(a)==1,(p,a[:50],s.count(a)); w(p,s.replace(a,b))
f=json.loads(r(D/"face-manifest.json")); f["approved_views"]={"decision":"D-016","note":"PNG copies without embedded metadata; pixels identical to the originals. Heights differ by about 3% between views; normalise to 146 cm in 3D.","views":out}; f["front_body"]["approved_scope"]="outfit and reference view"; w(D/"face-manifest.json",json.dumps(f,indent=2)+"\n")
sub(D/"approvals.md","\n**Not approved yet:** reference set, dataset,","| 2026-12-23 | Owner | Reference set for age 12: front, three-quarter, left, right, back | D-016 | Approved as the basis for the 3D model. Owner also asked for the images to be pushed to the private GitHub repository. |\n\n**Not approved yet:** dataset,")
s=r("DECISIONS.md").rstrip("\n"); w("DECISIONS.md",s+"\n| D-016 | 2026-12-23 | Owner approved | AF-001 age-12 reference set of five body views plus the locked face, for the first 3D model. Owner-approved reference images may be stored in this private repository under characters/*/references/. All other generated images, books, weights and 3D files stay local. Partly supersedes D-005. |\n")
s=r(".gitignore").rstrip("\n"); w(".gitignore",s+"\n\n# Owner-approved reference images only (D-016)\n!/characters/*/references/**/*.png\n")
sub("AGENTS.md","Keep all local binaries outside Git.","Keep all local binaries outside Git, except owner-approved reference images under characters/*/references/ (D-016).")
sub("README.md","model weights or binary assets.","model weights or binary assets; the only exception is owner-approved reference images under characters/*/references/ (D-016).")
sub("HANDOFF.md","**Next: full-body and side views made from the locked face.**","Five reference views approved (D-016). **Next: first rough 3D model at 146 cm.**")
w(D/"references/README.md","# Approved reference images - AF-001\n\nAge 12 (D-014 to D-016). Private reference only: not for publication, and no rights to the underlying character are claimed. Do not replace these files; a new version needs the owner's approval and a new name. Hashes and seeds are in [face-manifest.json](../face-manifest.json).\n\n"+"\n\n".join(f"**{n}**\n\n![{n}](age-12/artemis-age12-{n}.png)" for n,_,_ in V)+"\n")
c=json.loads(r(D/"character.json")); c["gates"]["identity"]="reference_set_approved_age_12"; w(D/"character.json",json.dumps(c,indent=2,ensure_ascii=False)+"\n")
