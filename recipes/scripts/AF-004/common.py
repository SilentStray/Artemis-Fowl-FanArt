"""Shared by Foaly's picture scripts. Run them from the main folder."""
import sys,time; sys.path.insert(0,"."); from studio import core,jobs,config
W=core.workspace("AF-004","debut","concepts-1"); core.check_gate(W,core.load_identity(W,"AF-004","debut","concepts-1"),"concept"); s=config.load()
def n(k,**i): return {"class_type":k,"inputs":i}
def run(name,g):
    out=W/"jobs"/name
    if (out/"job.json").exists(): print(name,"exists"); return
    t=time.time()
    try: r=jobs.run(g,out,s,"AF-004 "+name); print(name,r["status"],r["provenance_complete"],round(time.time()-t),"s",flush=True)
    except Exception as e: print(name,"ERROR",repr(e)[:400],flush=True)
def multi(name,prompt,ps,seed):
    imgs={f"img{i}":n("LoadImage",image=jobs.stage_image(W/p,s["comfyui_root"])) for i,p in enumerate(ps,1)}
    run(name,{"unet":n("UNETLoader",unet_name="qwen_image_2.1_int8_convrot.safetensors",weight_dtype="default"),"clip":n("CLIPLoader",clip_name="qwen3vl_8b_int8_convrot.safetensors",type="qwen_image",device="default"),"vae":n("VAELoader",vae_name="qwen_image_2.1_vae_bf16.safetensors"),**imgs,
    "enc":n("TextEncodeQwenImage21",**{"clip":["clip",0],"vae":["vae",0],"prompt":prompt,"negative_prompt":"","resolution":0,**{f"images.image_{i}":[f"img{i}",0] for i in range(1,len(ps)+1)}}),"samp":n("KSamplerSelect",sampler_name="euler"),"sig":n("BasicScheduler",model=["unet",0],scheduler="simple",steps=25,denoise=1.0),
    "out":n("SamplerCustom",model=["unet",0],add_noise=True,noise_seed=seed,cfg=1.0,positive=["enc",0],negative=["enc",1],sampler=["samp",0],sigmas=["sig",0],latent_image=["enc",2]),"dec":n("VAEDecode",samples=["out",0],vae=["vae",0]),"save":n("SaveImage",images=["dec",0],filename_prefix="artemis_studio/af004/"+name)})
def new(name,prompt,seed,b=1,w=1024,h=1312):
    run(name,{"unet":n("UNETLoader",unet_name="qwen_image_2.1_int8_convrot.safetensors",weight_dtype="default"),"clip":n("CLIPLoader",clip_name="qwen3vl_8b_int8_convrot.safetensors",type="qwen_image",device="default"),"vae":n("VAELoader",vae_name="qwen_image_2.1_vae_bf16.safetensors"),
    "enc":n("TextEncodeQwenImage21",clip=["clip",0],vae=["vae",0],prompt=prompt,negative_prompt="",resolution=1024),"lat":n("EmptySD3LatentImage",width=w,height=h,batch_size=b),"samp":n("KSamplerSelect",sampler_name="euler"),"sig":n("BasicScheduler",model=["unet",0],scheduler="simple",steps=25,denoise=1.0),
    "out":n("SamplerCustom",model=["unet",0],add_noise=True,noise_seed=seed,cfg=1.0,positive=["enc",0],negative=["enc",1],sampler=["samp",0],sigmas=["sig",0],latent_image=["lat",0]),"dec":n("VAEDecode",samples=["out",0],vae=["vae",0]),"save":n("SaveImage",images=["dec",0],filename_prefix="artemis_studio/af004/"+name)})
