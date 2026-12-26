import os,sys,time
sys.path.insert(0,os.path.join(os.environ["TEMP"],"af")); from gen import W,jobs,config,graphs
from r4 import F
P=("Close-up head-and-shoulders portrait photograph from 2001, 85mm lens, soft window light, plain grey wall, restrained colour. {f} "
"A brilliant, aristocratic Irish boy of twelve going on thirteen, lean thin cheeks, chalk-white pale skin that never sees the sun, both eyes deep sapphire blue, faint tired creases beneath the eyes, broad high bare forehead, long thin black eyebrows. "
"Short raven-black hair combed straight back off the forehead, one thin loose strand. {x} Fitted charcoal suit, crisp white shirt, plain dark tie. Natural unretouched skin texture, no text")
def refine(src,k,seed,den,name,prompt=None,w=832,h=1024):
    out=W/"jobs"/name
    if (out/"job.json").exists(): return
    s=config.load(); f,x=F[k]; g=graphs.krea2(prompt or P.format(f=f,x=x),seed,w,h,1,prefix="artemis_studio/af001/"+name)
    g["src"]={"class_type":"LoadImage","inputs":{"image":jobs.stage_image(W/src,s["comfyui_root"])}}
    g["scale"]={"class_type":"ImageScale","inputs":{"image":["src",0],"upscale_method":"lanczos","width":w,"height":h,"crop":"center"}}
    g["latent"]={"class_type":"VAEEncode","inputs":{"pixels":["scale",0],"vae":["vae",0]}}; g["sigmas"]["inputs"].update(steps=max(8,round(8/den)),denoise=den)
    t=time.time(); r=jobs.run(g,out,s,"AF-001 "+name); print(name,r["status"],r["provenance_complete"],round(time.time()-t),"s",flush=True)
if __name__=="__main__":
    for a in sys.argv[1:]:
        k,d=a.split(":"); refine(f"jobs/r4-{k}1/01.png",k,75000+ord(k),float(d),f"r5-{k}-{d.replace('.','')}")
