import os,sys,time,json
sys.path.insert(0,os.path.join(os.environ["TEMP"],"af")); from gen import W,jobs,config
from PIL import Image
def n(k,**i): return {"class_type":k,"inputs":i}
s=config.load(); st=lambda p:jobs.stage_image(W/p,s["comfyui_root"]); T=W/"trial"; T.mkdir(exist_ok=True)
def go(name,g):
    out=W/"jobs"/name
    if not (out/"job.json").exists():
        t=time.time(); r=jobs.run(g,out,s,"AF-001 "+name); print(name,r["status"],round(time.time()-t),"s",r.get("error") or "",flush=True)
    return f"jobs/{name}/01.png"
def canvas(src,w,h,dst):
    im=Image.open(W/src).convert("RGB"); k=min(w/im.width,h/im.height); im=im.resize((round(im.width*k),round(im.height*k)),Image.LANCZOS); c=Image.new("RGB",(w,h),"#808080"); c.paste(im,((w-im.width)//2,(h-im.height)//2)); c.save(T/dst); return "trial/"+dst
def q21(name,prompt,srcs,seed):
    g={"unet":n("UNETLoader",unet_name="qwen_image_2.1_int8_convrot.safetensors",weight_dtype="default"),"clip":n("CLIPLoader",clip_name="qwen3vl_8b_int8_convrot.safetensors",type="qwen_image",device="default"),"vae":n("VAELoader",vae_name="qwen_image_2.1_vae_bf16.safetensors"),
    "enc":n("TextEncodeQwenImage21",clip=["clip",0],vae=["vae",0],prompt=prompt,negative_prompt="",resolution=0),"samp":n("KSamplerSelect",sampler_name="euler"),"sig":n("BasicScheduler",model=["unet",0],scheduler="simple",steps=25,denoise=1.0),
    "out":n("SamplerCustom",model=["unet",0],add_noise=True,noise_seed=seed,cfg=1.0,positive=["enc",0],negative=["enc",1],sampler=["samp",0],sigmas=["sig",0],latent_image=["enc",2]),"dec":n("VAEDecode",samples=["out",0],vae=["vae",0]),"save":n("SaveImage",images=["dec",0],filename_prefix="artemis_studio/af001/"+name)}
    for i,p in enumerate(srcs,1): g[f"img{i}"]=n("LoadImage",image=st(p)); g["enc"]["inputs"][f"images.image_{i}"]=[f"img{i}",0]
    return go(name,g)
def angle(name,view,seed,src="references/locked-face-soft.png"):
    g={"unet":n("UNETLoader",unet_name="qwen_image_edit_2511_int8_convrot.safetensors",weight_dtype="default"),"fast":n("LoraLoaderModelOnly",model=["unet",0],lora_name="Qwen-Image-Edit-2511-Lightning-8steps-V1.0-bf16.safetensors",strength_model=1.0),"ang":n("LoraLoaderModelOnly",model=["fast",0],lora_name="qwen-image-edit-2511-multiple-angles-lora.safetensors",strength_model=1.0),
    "shift":n("ModelSamplingAuraFlow",model=["ang",0],shift=3.1),"norm":n("CFGNorm",model=["shift",0],strength=1.0),"clip":n("CLIPLoader",clip_name="qwen_2.5_vl_7b_fp8_scaled.safetensors",type="qwen_image",device="default"),"vae":n("VAELoader",vae_name="qwen_image_vae.safetensors"),
    "img":n("LoadImage",image=st(src)),"scale":n("FluxKontextImageScale",image=["img",0]),"pos":n("TextEncodeQwenImageEditPlus",clip=["clip",0],vae=["vae",0],image1=["scale",0],prompt=view),"neg":n("TextEncodeQwenImageEditPlus",clip=["clip",0],vae=["vae",0],image1=["scale",0],prompt=""),
    "p2":n("FluxKontextMultiReferenceLatentMethod",conditioning=["pos",0],reference_latents_method="index_timestep_zero"),"n2":n("FluxKontextMultiReferenceLatentMethod",conditioning=["neg",0],reference_latents_method="index_timestep_zero"),
    "lat":n("VAEEncode",pixels=["scale",0],vae=["vae",0]),"k":n("KSampler",model=["norm",0],positive=["p2",0],negative=["n2",0],latent_image=["lat",0],seed=seed,steps=8,cfg=1.0,sampler_name="euler",scheduler="simple",denoise=1.0),"dec":n("VAEDecode",samples=["k",0],vae=["vae",0]),"save":n("SaveImage",images=["dec",0],filename_prefix="artemis_studio/af001/"+name)}
    return go(name,g)
BG="one plain white background"
SHEET=f"Make a character turnaround sheet of the person in the picture: four views of this person in one row, each the same size, from the front, in a three-quarter view, from the side and from behind, framed the same way as in the picture, the same face, hair and clothes, on {BG}."
def expr(e): return f"Make four close-up photographs of the person in the first picture, in one row, each a square of the same size, separated, never overlapping, on {BG}. The second picture shows this person from the front, the side and the back. The same face, hair, skin, clothes and accessories in all four, with anything worn on the head kept on; only the facial expression changes. Each one shows the head and shoulders from the front, looking at the camera, with space above the head. From left to right: "+"; ".join(e)+". Sharp focus, natural skin texture."
if __name__=="__main__":
    if sys.argv[1]=="sheet":
        sh=q21("t1-sheet",SHEET,[canvas("references/front-body-waistcoat.png",1344,768,"body-canvas.png")],20261025); f=canvas("references/locked-face-soft.png",2048,512,"face-canvas.png")
        q21("t1-expr-a",expr(["calm, neutral face","small, sly, knowing smile with closed lips","one eyebrow raised, sceptical","annoyed, slight frown"]),[f,sh],20261026)
        q21("t1-expr-b",expr(["deep in thought, eyes slightly narrowed","surprised, raised eyebrows","tired and worried","cold, confident stare"]),[f,sh],20261027)
    else:
        for i,(k,v) in enumerate({"fl":"front-left quarter view eye-level shot","fr":"front-right quarter view eye-level shot","l":"left side view eye-level shot","r":"right side view eye-level shot","up":"front view elevated shot","low":"front view low-angle shot"}.items()): angle("t1-ang-"+k,f"<sks> {v} close-up",20261100+i)
