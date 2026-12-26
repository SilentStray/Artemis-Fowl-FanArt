import os,sys,time
sys.path.insert(0,os.path.join(os.environ["TEMP"],"af")); from gen import W,jobs,config
def n(k,**i): return {"class_type":k,"inputs":i}
def flux(prompt,seed,w,h,name,guidance=2.4,steps=22,init=None,denoise=1.0):
    g={"unet":n("UNETLoader",unet_name="flux1-dev-fp8.safetensors",weight_dtype="default"),
    "clip":n("DualCLIPLoader",clip_name1="t5xxl_fp8_e4m3fn.safetensors",clip_name2="clip_l.safetensors",type="flux",device="default"),
    "vae":n("VAELoader",vae_name="ae.safetensors"),"text":n("CLIPTextEncode",clip=["clip",0],text=prompt),
    "guid":n("FluxGuidance",conditioning=["text",0],guidance=guidance),"guide":n("BasicGuider",model=["unet",0],conditioning=["guid",0]),
    "samp":n("KSamplerSelect",sampler_name="euler"),"sig":n("BasicScheduler",model=["unet",0],scheduler="beta",steps=steps,denoise=denoise),
    "noise":n("RandomNoise",noise_seed=seed),"lat":n("EmptySD3LatentImage",width=w,height=h,batch_size=1),
    "out":n("SamplerCustomAdvanced",noise=["noise",0],guider=["guide",0],sampler=["samp",0],sigmas=["sig",0],latent_image=["lat",0]),
    "dec":n("VAEDecode",samples=["out",0],vae=["vae",0]),"save":n("SaveImage",images=["dec",0],filename_prefix="artemis_studio/af001/"+name)}
    out=W/"jobs"/name
    if (out/"job.json").exists(): return
    t=time.time(); r=jobs.run(g,out,config.load(),"AF-001 "+name); print(name,r["status"],r["provenance_complete"],round(time.time()-t),"s",flush=True)
P=("Documentary portrait photograph, 2001, 85mm, soft window light, plain grey wall. Head and shoulders of a twelve-year-old Irish schoolboy with a distinctive, unusual face: {f} "
"Thin, slightly hollow cheeks, chalk-white skin, bluish shadows and faint tired creases under deep blue eyes, high broad forehead, long thin dark eyebrows, short raven-black hair swept back with one loose strand. {x} "
"Charcoal suit jacket, white shirt, dark tie. Natural unretouched skin, pores, true-to-life child, not a model.")
if __name__=="__main__":
    from gen2f import F
    for k in sys.argv[2]:
        f,x=F[k]; f=f.replace("A boy with ","")
        for s in range(int(sys.argv[3])): flux(P.format(f=f,x=x),73000+ord(k)*10+s,832,1024,f"{sys.argv[1]}-{k}{s+1}")
