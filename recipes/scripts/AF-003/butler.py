import sys,time; sys.path.insert(0,"."); from studio import core,jobs,config
W=core.workspace("AF-003","debut","concepts-1"); core.check_gate(W,core.load_identity(W,"AF-003","debut","concepts-1"),"concept"); s=config.load()
def n(k,**i): return {"class_type":k,"inputs":i}
SHOT=("Photographic head-and-shoulders portrait of one very large, powerfully built Eurasian man aged forty, a professional bodyguard. His head is turned about 30 degrees to his right, his eyes look into the camera, eye-level camera, 85mm lens, head and both very broad shoulders in frame with space above the head. ")
FACE=("Mixed European and Asian ancestry: {mix}. {skin} Completely shaved head, smooth scalp with only the faintest shadow of a hairline, clean-shaven face. Eyes of a very deep dark blue, almost black. {eyes} A narrow, straight nose and full lips. {bone} {ears} A thick, strong neck and heavy shoulders that fill the frame, a massive head in proportion to his size. ")
END=("Calm, watchful, unreadable expression, quietly dangerous, mouth closed, no scowl. Natural skin with visible pores, fine lines at the eyes and forehead of a fit man of forty, small imperfections, no scars, no tattoos. He wears a plain, well-cut black suit jacket, white shirt and plain dark tie. No earpiece, no sunglasses, no weapon, no text. Plain mid-grey studio background, soft even daylight from the front left, the same light on the whole face. Grounded cinematic realism, documentary portrait photograph, sharp focus.")
C={
"1":dict(mix="a Russian father and a Japanese mother",skin="Light, neutral skin.",eyes="Almond-shaped eyes with a slight inner fold under straight, low dark brows.",bone="High, broad cheekbones and a square jaw.",ears="Ears close to the head."),
"2":dict(mix="an Irish father and a Chinese mother",skin="Fair skin, a little weathered.",eyes="Slightly hooded eyes under heavy, straight dark brows.",bone="A long, strong face, a wide jaw and a flat chin.",ears="Medium ears that stand out slightly."),
"3":dict(mix="an English father and a Korean mother",skin="Light skin with a warm undertone.",eyes="Narrow, level eyes with single lids under thin dark brows.",bone="Smooth, broad cheekbones and a heavy rounded jaw.",ears="Small ears close to the head."),
"4":dict(mix="a Mongolian father and a Ukrainian mother",skin="Light tan, wind-weathered skin.",eyes="Deep-set, narrow eyes under a strong, straight brow.",bone="Very wide, high cheekbones and a massive square jaw.",ears="Sturdy ears."),
"5":dict(mix="a French father and a Vietnamese mother",skin="Light olive skin.",eyes="Almond-shaped eyes with soft folds under curved dark brows.",bone="Defined cheekbones, a leaner face and a firm squared chin.",ears="Neat ears close to the head."),
"6":dict(mix="a Kazakh father and a German mother",skin="Medium golden-tan skin.",eyes="Slightly slanted, deep-set eyes under thick, straight dark brows.",bone="A blocky face, strong brow ridge and broad jaw.",ears="Slightly thickened ears."),
"7":dict(mix="a Serbian father and a Filipino mother",skin="Medium brown-tan skin.",eyes="Dark-lashed almond-shaped eyes under level dark brows.",bone="Full, strong cheeks, a wide jaw and a cleft-free square chin.",ears="Medium ears."),
"8":dict(mix="a Scottish father and a Japanese mother",skin="Fair skin with a cool undertone.",eyes="Long, narrow, heavy-lidded eyes under flat dark brows.",bone="Hard, angular cheekbones, slightly hollow cheeks and a long square jaw.",ears="Long ears close to the head.")}
def prompt(k): return SHOT+FACE.format(**C[k])+END
def qwen(name,p,seed,b=1,steps=25,w=1024,h=1312):
    out=W/"jobs"/name
    if (out/"job.json").exists(): print(name,"exists"); return
    g={"unet":n("UNETLoader",unet_name="qwen_image_2.1_int8_convrot.safetensors",weight_dtype="default"),"clip":n("CLIPLoader",clip_name="qwen3vl_8b_int8_convrot.safetensors",type="qwen_image",device="default"),"vae":n("VAELoader",vae_name="qwen_image_2.1_vae_bf16.safetensors"),
    "enc":n("TextEncodeQwenImage21",clip=["clip",0],vae=["vae",0],prompt=p,negative_prompt="",resolution=1024),"lat":n("EmptySD3LatentImage",width=w,height=h,batch_size=b),"samp":n("KSamplerSelect",sampler_name="euler"),"sig":n("BasicScheduler",model=["unet",0],scheduler="simple",steps=steps,denoise=1.0),
    "out":n("SamplerCustom",model=["unet",0],add_noise=True,noise_seed=seed,cfg=1.0,positive=["enc",0],negative=["enc",1],sampler=["samp",0],sigmas=["sig",0],latent_image=["lat",0]),"dec":n("VAEDecode",samples=["out",0],vae=["vae",0]),"save":n("SaveImage",images=["dec",0],filename_prefix="artemis_studio/af003/"+name)}
    t=time.time()
    try: r=jobs.run(g,out,s,"AF-003 "+name); print(name,r["status"],r["provenance_complete"],round(time.time()-t),"s",flush=True)
    except Exception as e: print(name,"ERROR",repr(e)[:400],flush=True)
if __name__=="__main__":
    for k in sys.argv[2].split(","): qwen(f"{sys.argv[1]}-{k}",prompt(k),83000+int(sys.argv[3])+int(k)*10,2)
