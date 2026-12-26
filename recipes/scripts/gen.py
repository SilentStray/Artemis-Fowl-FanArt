import sys,time
sys.path.insert(0,"."); from studio import core,graphs,jobs,config
W=core.workspace("AF-001","debut","concepts-1"); core.check_gate(W,core.load_identity(W,"AF-001","debut","concepts-1"),"concept")
BASE=("A twelve-year-old Irish boy, a child about 146 cm tall, slim and slightly gaunt with natural child proportions. Very pale skin that rarely sees the sun. "
"Deep blue eyes, both the same colour, with faint tired creases beside them. Broad forehead, slightly long narrow face with soft cheekbones, long thin dark eyebrows. "
"Short black hair neatly swept back from the forehead, one loose strand. {f} Composed, faintly mocking closed-mouth half-smile, intelligent watchful gaze. "
"Well-cut charcoal suit, white shirt, dark tie, polished black shoes")
FACES={
"A":"Straight narrow nose, thin even lips, small neat ears, softly pointed chin.",
"B":"Slightly aquiline nose with a faint bump, thin upper lip and fuller lower lip, narrow squared chin.",
"C":"Small slightly upturned nose, wide thin mouth, ears that stick out a little, pointed chin.",
"D":"Long straight nose with a rounded tip, small bow-shaped mouth, close-set ears, tapered oval jaw, heavy-lidded eyes.",
"E":"Fine nose with a high bridge, wide-set almond eyes, thin asymmetric mouth, sharp V-shaped jaw, widow's peak hairline.",
"F":"Short straight nose, deep-set eyes, medium lips with a flat upper line, slightly protruding ears, narrow rounded chin.",
"G":"Narrow nose slightly crooked to one side, large round deep-set eyes, thin lips turned up at one corner, faint freckles, small chin.",
"H":"Strong straight nose large for his age, narrow eyes with straight lids, long upper lip, thin mouth, long narrow chin."}
def go(name,prompt,seed,w,h,batch,refs=(),**k):
    out=W/"jobs"/name
    if (out/"job.json").exists(): return
    g=graphs.krea2(prompt,seed,w,h,batch,references=refs,prefix="artemis_studio/af001/"+name,**k)
    t=time.time(); r=jobs.run(g,out,config.load(),"AF-001 "+name); print(name,r["status"],r["provenance_complete"],round(time.time()-t),"s",flush=True)
if __name__=="__main__":
    for i,(k,f) in enumerate(FACES.items()): go("face-"+k,graphs.view_prompt(BASE.format(f=f),"face"),71000+i*10,896,1152,2)
