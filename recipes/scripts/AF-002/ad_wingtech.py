"""Both wing sets through the downloaded tech models (D-090), like the helmet. 1: each older model paints its idea over the approved picture. 2: Qwen builds each idea as a real object that keeps the approved design. Plus one version in the style of the new helmet from words alone."""
src=open("local-assets/night-2026-12-26/ss_addons2_full.py",encoding="utf-8").read(); exec(src[:src.index('I="illustro')]); exec(src[src.index('def flux('):src.index('C="wide view')])
K=Kit(work("AF-002"),"AF-002"); r0=K.run; PO="civitai\\photoreal_pony_v2.safetensors"; Q="score_9, score_8_up, score_7_up, rating_safe, "
NEG="person, people, man, woman, face, body, bird, insect, animal, text, watermark, blurry, cartoon, shiny chrome, neon, extra wings"
def over(ref,w,h,den):
    def run(nm,g):
        g.update({"im":n("LoadImage",image=jobs.stage_image(K.W/ref,s["comfyui_root"])),"sc":n("ImageScale",image=["im",0],upscale_method="lanczos",width=w,height=h,crop="center")}); g["enc"]=n("VAEEncode",pixels=["sc",0],vae=g["dec"]["inputs"]["vae"]); g["k"]["inputs"].update(latent_image=["enc",0],denoise=den); r0(nm,g)
    return run
IT={"df":("references/approved-dragonfly-v3.png","mechanical flying backpack with four oval wings, two on each side, dull olive green engine housing with cooling slots, dark metal frame, red fuel tank with metal bands, pull cord starter, brown leather straps, cream cloth wings on metal frames, techwear engineering details, panel lines, product photograph, plain grey background",
 " It is still the old, sturdy, engine-driven flying pack: exactly four oval wings of aged cream cloth on metal rims, two left and two right, dull olive green engine housing, dark metal frame, pull-cord starter with wooden handle, red-brown fuel tank with metal bands across the bottom, brown leather straps."),
"hb":("references/approved-hummingbird-v2.png","sleek futuristic flying backpack with one pair of long narrow transparent wings, teardrop shaped body in pearl cream and matte black, blue honeycomb solar panel, four red light bars, thin bronze lines, techwear engineering details, panel lines, product photograph, plain grey background",
 " It is still the sleek modern flying pack: exactly two long narrow clear insect-like wings with fine golden veins, one left and one right, teardrop-shaped body in cream and matte black with thin bronze lines, blue honeycomb solar panel above four red light bars, small round button at the side.")}
END=" Same view, same size, same position and same overall outline as in the first picture, perfectly mirrored left and right. Matte materials, no person, all surfaces unmarked, plain even mid-grey background, soft even light, realistic product photograph, sharp fine detail."
M=("armormix","techneco","technoir","techwear","techwear2")
for a,(it,(ref,p,keep)) in enumerate(IT.items()):
    o=98100+100*a; K.run=over(ref,1024,512,.52)
    for i,(k,f,t) in enumerate((("armormix","sd15\\armormix.safetensors",""),("techneco","sd15\\techneco.safetensors","armor, machine, "),("technoir","sd15\\tech_noir.safetensors",""))): sd(f"wt1-{it}-{k}","illustro_v3_sd15.safetensors",t+p,[(f,.75)],1024,512,o+i,6.5,-2,None)
    K.run=over(ref,1408,704,.55)
    sd(f"wt1-{it}-techwear",PO,Q+"techwear, "+p,[("other\\techwear_pony.safetensors",.85)],1408,704,o+4,6,-2,None)
    sd(f"wt1-{it}-techwear2",PO,Q+"t3chw34r, "+p,[("other\\techwear_illustrious.safetensors",.75)],1408,704,o+5,6,-2,None)
K.run=r0
for a,(it,(ref,p,keep)) in enumerate(IT.items()):
    o=98150+100*a
    for i,k in enumerate(M): K.qwen(f"wt2-{it}-{k}","Redesign the flying pack in the first picture so it looks a little sleeker and more technical, borrowing panel shapes, plating, joints and mechanical details from the second picture."+keep+END,o+i,[ref,f"jobs/wt1-{it}-{k}/01.png"],1536,768)
    K.qwen(f"wt2-{it}-circuit","Give the flying pack in the first picture the same design language as the helmet in the second picture: crisp interlocking matte panels, fine engraved circuit-like tracks with neat forty-five degree bends ending in tiny round points on the housing and frame, small flush screws, clean dark grey trim."+keep+END,o+9,[ref,"trial/helmet-final-grey.png"],1536,768)
