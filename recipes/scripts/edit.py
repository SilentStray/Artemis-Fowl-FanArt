import os,sys,time
sys.path.insert(0,os.path.join(os.environ["TEMP"],"af")); from gen import W,jobs,config
def n(k,**i): return {"class_type":k,"inputs":i}
def edit(srcs,prompt,seed,name,size=None):
    out=W/"jobs"/name
    if (out/"job.json").exists(): return
    s=config.load(); g={"unet":n("UNETLoader",unet_name="qwen_image_2.1_turbo_int8_convrot.safetensors",weight_dtype="default"),
    "clip":n("CLIPLoader",clip_name="qwen3vl_8b_int8_convrot.safetensors",type="qwen_image",device="default"),"vae":n("VAELoader",vae_name="qwen_image_2.1_vae_bf16.safetensors"),
    "cache":n("QwenImage21Cache",model=["unet",0],device="auto",dtype="default"),
    "enc":n("TextEncodeQwenImage21",clip=["clip",0],vae=["vae",0],prompt=prompt,negative_prompt="",resolution=0),
    "guide":n("CFGGuider",model=["cache",0],positive=["enc",0],negative=["enc",1],cfg=1.0),"samp":n("KSamplerSelect",sampler_name="euler"),
    "sig":n("ManualSigmas",sigmas="1.0, 0.978453, 0.95418, 0.926626, 0.89508, 0.845148, 0.704534, 0.414568, 0"),"noise":n("RandomNoise",noise_seed=seed),
    "out":n("SamplerCustomAdvanced",noise=["noise",0],guider=["guide",0],sampler=["samp",0],sigmas=["sig",0],latent_image=["enc",2]),
    "dec":n("VAEDecode",samples=["out",0],vae=["vae",0]),"save":n("SaveImage",images=["dec",0],filename_prefix="artemis_studio/af001/"+name)}
    if size: g["size"]=n("EmptyLatentImage",width=size[0],height=size[1],batch_size=1); g["out"]["inputs"]["latent_image"]=["size",0]
    for i,p in enumerate(srcs,1):
        g[f"img{i}"]=n("LoadImage",image=jobs.stage_image(W/p,s["comfyui_root"])); g["enc"]["inputs"][f"images.image_{i}"]=[f"img{i}",0]
    t=time.time(); r=jobs.run(g,out,s,"AF-001 "+name); print(name,r["status"],r["provenance_complete"],round(time.time()-t),"s",flush=True)
C="jobs/r4-C1/01.png"
COL=("Make both irises a deep sapphire blue, make the skin much paler and cooler, like porcelain that never sees the sun, with no blush, and make the hair pure jet black, combed neatly back with one thin loose strand on the forehead. "
"Keep the same boy, the same facial features, eye shape, nose, mouth, ears, age, pose, framing, suit, tie, lighting and background. Natural photographic skin texture.")
G={"1":"Make this boy's face leaner: remove the baby fat from his cheeks so they are flat and slightly hollow, with a slimmer jawline. ",
"2":"Make this boy's face clearly gaunt: hollow cheeks with soft shadows under the cheekbones, a narrow lean jaw and pointed chin, a thinner neck, and slight tired creases under the eyes. ",
"3":"Make this boy's face very gaunt and drawn: deeply hollow cheeks, prominent cheekbones, narrow bony jaw and pointed chin, thin neck, slightly sunken tired eyes with faint creases. "}
if __name__=="__main__":
    for k in sys.argv[1]: edit([C],G[k]+COL,76000+int(k),f"r6-C-gaunt{k}")
