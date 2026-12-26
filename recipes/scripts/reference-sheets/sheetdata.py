A="characters/AF-001-artemis-fowl-ii/references/age-12/artemis-age12-v2-"; U="characters/AF-003-domovoi-butler/references/debut/butler-debut-v1-"; F="characters/AF-004-foaly/references/debut/foaly-debut-v1-"
top=lambda f,k:(f,(61+550*k,231,530,652)); low=lambda f,k:(f,(61+471*k,993,451,555))
T=lambda l,t:(l,t[0],t[1])
def H6(f,q=(0,2,3,4,5,1),n=("Front","3/4 right","Left","Right","Back","3/4 left")): return [T(l,top(f,k)) for l,k in zip(n,q)]
DATA={}
ac="local-assets/AF-001/debut/concepts-1/"; af=ac+"trial/front-v5-black.png"; b="local-assets/reference-sheets/build/artemis-strip.png"; ah=lambda n:(ac+f"jobs/{n}/01.png",(86,0,660,812))
DATA["artemis"]=dict(v="v2",world="human",name="Artemis Fowl II",sub="book 1, age 12",height="146 cm / 57.5 inches at twelve (our estimate)",meta=[("Species","Human"),("Family","Fowl"),("Role","Criminal mastermind"),("Home","Fowl Manor, Ireland")],
 portrait=(af,None),body=(b,None),ruler=(0,0,2770,17.808,146,20,120),labels=[("Front",14.4),("3/4 front",34.9),("Left",53.4),("Right",69.9),("Back",88.6)],
 heads=[("Front",af,(92,0,660,812)),T("3/4 left",ah("a5-tq-l-1")),("Left",ac+"jobs/a6-side-left-1/01.png",(130,55,510,628)),("Right",ac+"jobs/a6-side-right-1/01.png",(150,55,510,628)),T("Back",ah("a5-back-1")),T("3/4 right",ah("a5-tq-r-1"))],
 expr=[(l,ac+f"jobs/a5-{k}/01.png",(x-310,0,620,1000)) for l,k,x in(("Sly smirk","sly",418),("Raised brow","brow",418),("Annoyed","annoyed",418),("Thinking","thinking",418),("Surprised","surprised",428),("Worried","worried",428),("Cold stare","cold",436))],
 canon=[("Skin","white as a vampire","Book 1, chapter 1"),("Build","gaunt","Book 1, chapter 1"),("Eyes","deep blue eyes","Book 1, chapter 4"),("Hair","raven-haired","Book 2, chapter 11"),("Eyebrows","long thin eyebrow","Book 4, chapter 9"),("Hands","slim finger","Book 1, chapter 6"),("Clothes","dark two-piece suit","Book 4, chapter 2")],
 quotes=[("smoothing his dark hair back from a wide, pale brow","Book 2, chapter 1"),("customary sardonic grin","Book 1, chapter 6"),("sharp cheekbones and triangular length of his face","Book 7, chapter 1")],
 itemtitle="Close studies",items=[("Eyes",af,(250,270,330,325)),("Hair, front",af,(190,20,460,270)),("Hair, side",ac+"jobs/a5-tq-l-1/01.png",(170,20,480,480)),("Hair, back",ac+"jobs/a5-back-1/01.png",(236,90,380,380))],
 details=[("Jacket and tie",b,(560,560,520,690)),("Hand, cuff",b,(960,1380,240,330)),("Shoe",b,(838,2505,214,291))],
 palette=[("Suit","black",b,(620,900,50,80)),("Tie","deep dark blue",af,(400,860,30,60)),("Hair","black",af,(330,130,60,30)),("Skin","very pale",af,(420,270,60,40))],
 choices=["Height at twelve: the books only give it on his fifteenth birthday","Black suit, deep blue tie and loafers: no colours in book 1","Nose, mouth and ears are not described","Face softened: he is still a child"])
a=U+"face-sheet.png"; b=U+"body-sheet.png"; w=U+"weapons.png"
DATA["butler"]=dict(world="human",name="Domovoi Butler",sub="book 1, about forty",height="208 cm / 82 inches (our choice; books: almost seven feet)",meta=[("Species","Human"),("Family","Butler"),("Role","Bodyguard"),("Serves","Artemis Fowl II")],
 portrait=(U+"face.png",None),body=(b,(40,250,3830,1650)),ruler=(168,0,1600,7.4,208,20,230),labels=[("Front",14.5),("3/4 front",34),("Left",53.5),("Right",73),("Back",92)],heads=H6(a),
 expr=[T(l,low(a,k)) for k,l in enumerate(("Stern","Faint smile","Suspicious","Surprised","Worried","Cold anger","On watch"))],
 canon=[("Ancestry","large Eurasian man","Book 1, chapter 1"),("Height","almost seven feet tall","Book 2, chapter 6"),("Eyes","a deep blue, almost black","Book 1, chapter 1"),("Nose, mouth","narrow nose and full lips","Book 3, chapter 8"),("Hair","shaven head","Book 1, chapter 8"),("Build","burly frame","Book 1, chapter 8"),("Clothes","Black suit","Book 3, chapter 1")],
 quotes=[("could have been etched in stone","His face. Book 1, chapter 9"),("muscles like a Michelangelo statue","Book 2, chapter 6"),("the size and approximate shape of spades","His hands. Book 1, chapter 5")],
 itemtitle="Weapons, not to scale",itemct=True,items=[("Sig Sauer",w,(110,345,1180,600)),("Throwing knives",w,(1650,260,480,720)),("Two-shot pistol",w,(2760,320,680,560)),("Garrotte watch",w,(420,1190,560,760)),("Stun grenades",w,(1300,1280,1000,560)),("Cosh",w,(2500,1330,1000,420)),("Dart rifle",w,(1110,2260,1680,520))],
 details=[("Shirt and tie",b,(480,508,240,332)),("Watch",b,(1960,950,220,270)),("Boots",b,(1860,1420,330,455))],
 palette=[("Suit","plain black",b,(480,900,60,100)),("Shirt","white",a,(270,760,20,40)),("Leather","holster brown",w,(740,600,60,100)),("Skin","warm tan",a,(280,330,80,40))],
 choices=["Exact height","Slavic and Central Asian family mix: the books only say Eurasian","Look of the weapons: named, hardly described","White shirt, black tie, boots and watch design"])
a=F+"face-sheet.png"; b=F+"body-sheet.png"
DATA["foaly"]=dict(world="fairy",name="Foaly",sub="book 1",height="about 130 cm / 51 inches to top of head (our choice)",meta=[("Species","Centaur"),("Works for","LEP"),("Role","Technical genius"),("Base","Operations booth")],
 portrait=("characters/AF-004-foaly/references/debut/foaly-debut-v3-face.png",None),body=(b,(20,220,5270,1760)),ruler=(75,230,1610,11.53,130,20,200),labels=[("Front",12.8),("3/4 front",30),("Side",52.6),("3/4 back",75.1),("Back",91.9)],heads=H6(a,(0,1,3,4,5,2)),
 expr=[T(l,low(a,k)) for k,l in enumerate(("Smug","Suspicious","Sulking","Surprised","Worried","Annoyed","Thinking"))],
 canon=[("Horns","curled horns","Book 1, chapter 6"),("Hat","tinfoil hat","Book 1, chapter 3"),("Eyes","golden eyes","Book 1, chapter 6"),("Brow","wide brow","Book 1, chapter 8"),("Chin","long chin","Book 7, chapter 8"),("Nose","broad nostrils","Book 6, chapter 14"),("Neck","broad neck","Book 7, chapter 9")],
 quotes=[("tombstone teeth","Book 1, chapter 6"),("long face","Book 6, epilogue"),("light blue shirt","Borrowed from book 7, chapter 7")],
 itemtitle="Close studies",items=[("Tinfoil hat",a,(204,240,240,240)),("Horn and ear",a,(1830,235,330,300)),("Eyes",a,(219,385,210,190)),("Teeth",a,(195,1215,210,210)),("Mane, back",a,(2890,330,380,360))],
 details=[("Shirt",b,(300,520,330,400)),("Tail",b,(2990,1200,400,560)),("Hooves",b,(2050,1500,420,330))],
 palette=[("Coat","dark bay",b,(2600,1050,200,80)),("Mane and tail","very dark brown",b,(4830,520,60,60)),("Shirt","light blue",b,(400,780,100,50)),("Horns","ridged grey-brown",F.replace("v1-","v3-")+"face.png",(300,110,50,50))],
 choices=["Height, coat, skin and mane colour","Horse ears, no human ones: the books do not describe them","How horse-like his face is","Size and shape of the horns: only said to be curled"])

h="characters/AF-002-holly-short/references/debut/holly-debut-"; b="local-assets/reference-sheets/build/holly-strip.png"
hc="local-assets/AF-002/debut/concepts-1/"; hf=hc+"references/locked-face-v5.png"; hv=lambda n:(hc+f"jobs/{n}/01.png",(185,0,660,812))
DATA["holly"]=dict(v="v3",world="fairy",name="Holly Short",sub="book 1",height="91.44 cm / 36 inches, exactly three feet",meta=[("Species","Elf"),("Rank","Captain"),("Role","LEPrecon officer"),("Reports to","Commander Root")],
 portrait=(hf,(110,0,815,1024)),pos="50% 50%",body=(b,None),ruler=(0,0,2770,28.434,91.44,10,60),labels=[("Front",14.6),("3/4 front",35.4),("Left",53.4),("Right",69.5),("Back",88.4)],heads=[T(l,hv("hv5-"+k)) for l,k in(("Front","front-2"),("3/4 left","tql-1"),("Left","left-1"),("Right","right-1"),("Back","back-1"),("3/4 back","tqb-1"))],
 expr=[(l,hc+f"jobs/hx5-{k}/01.png",(x-310,0,620,1000)) for l,k,x in(("Determined","determined",523),("Wry smile","wry",557),("Annoyed","annoyed",519),("Surprised","surprised",515),("Worried","worried",526),("Angry","angry",521),("Thinking","thinking",534))],
 canon=[("Height","exactly three","Book 1, chapter 3"),("Skin","nut-brown skin","Book 1, chapter 3"),("Hair","cropped auburn hair","Book 1, chapter 3"),("Eyes","round hazel eyes","Book 3, chapter 2"),("Nose","Her nose had a hook","Book 1, chapter 3"),("Chin","pointed chin","Book 2, chapter 9"),("Build","slim frame","Book 1, chapter 3")],
 quotes=[("dull-green jumpsuit up to her chin","Book 1, chapter 3"),("long tapered fingers","Book 1, chapter 3"),("platinum handgun","Book 1, chapter 3")],
 itemtitle="Helmet and equipment, not to scale",itemw=[1.05,1.75,1.75,1.25,1],itemct=True,items=[("Helmet",h+"v3-helmet-front.png",(140,60,1050,1170)),("Dragonfly wings",h+"v4-dragonfly.png",None),("Hummingbird wings",h+"v4-hummingbird.png",None),("Neutrino 2000",h+"v2-neutrino-three-quarter.png",(20,40,984,944)),("Locator",h+"v2-locator.png",(500,420,920,1080))],
 details=[("Arm badge",b,(3785,600,215,240)),("Tag and gun",b,(795,640,290,400)),("Knee pad",b,(530,1770,260,360))],
 palette=[("Uniform","dull green",b,(705,1590,40,60)),("Panels","black",b,(640,1880,30,60)),("Skin","nut brown",hf,(430,590,60,40)),("Hair","auburn",hf,(684,99,8,8))],
 choices=["Cut of the uniform, its copper coils and net pattern","Triple acorn for captain, and the arm badge","Freckles, short curls and shaved sides","Design of helmet, wings, gun and locator"])

r="local-assets/AF-006/debut/concepts-1/"; s=r+"sheet/rs-head-"; c=r+"trial/root-command-v1.png"; f="characters/AF-006-julius-root/references/debut/root-debut-v1-field-uniform.png"; b="local-assets/reference-sheets/build/root-strip.png"; j=r+"jobs/rs-head-"
DATA["root"]=dict(world="fairy",ink="#f1ead8",name="Julius Root",sub="book 1",height="about 97 cm / 38 inches (our choice)",meta=[("Species","Elf"),("Rank","Commander"),("Role","Head of LEPrecon"),("Nickname","Beetroot")],
 portrait=(c,(580,70,660,830)),pos="50% 50%",body=(b,None),ruler=(0,0,2770,26.804,97,10,240),labels=[("Front",13.7),("3/4 front",34.5),("Left",53.9),("Right",71.1),("Back",90.8)],
 heads=[("Front",s+"front-4.png",(400,80,1240,1330)),("3/4 left",c,(620,90,440,472)),("Left",s+"left-4.png",(300,80,1240,1330)),("Right",r+"sheet/rs-body-right-4.png",(710,90,430,461)),("Back",s+"back-3.png",(430,120,1240,1330)),("3/4 back",s+"tqback-3.png",(330,130,1240,1330))],
 expr=[("Beetroot",s+"angry-3.png",(400,60,1250,1540)),("Shouting",j+"shout-2/01.png",(235,44,580,715)),("Half smile",s+"smile-3.png",(400,60,1250,1540)),("Suspicious",j+"suspicious-3/01.png",(190,20,610,725)),("Surprised",j+"surprised-3/01.png",(200,30,625,770)),("Worried",j+"worried-3/01.png",(200,30,625,770)),("Weary",j+"tired-3/01.png",(200,30,625,770))],
 canon=[("Height","just topping three feet","Book 1, chapter 5"),("Hair","Buzz-cut gray hair","Book 2, chapter 2"),("Skin","ruddy hue","Book 1, chapter 3"),("Jaw","square jaw","Book 2, chapter 4"),("Hands","huge hand","Book 4, chapter 3"),("Voice","gravelly tones","Book 1, chapter 5"),("On his wrist","moonometer","Book 1, chapter 3")],
 quotes=[("noxious fungus cigar","Book 1, chapter 5"),("belly wobbling ever so slightly","Book 1, chapter 5"),("huge cloud of green smoke","Book 1, chapter 6")],
 itemtitle="Two uniforms and close studies",itemw=[.8,.8,1.7,.95,1.05],items=[("Command",c,(500,60,820,1500)),("Field",f,(480,60,820,1500)),("Eyes",s+"front-4.png",(650,530,640,400)),("Ear",s+"left-4.png",(1040,480,440,500)),("Fungus cigar",s+"smile-3.png",(440,1080,500,460))],
 details=[("Gold acorns",s+"front-4.png",(1300,1450,480,560)),("Moonometer",c,(980,1200,200,240)),("Arm badge",b,(4090,500,270,310))],
 palette=[("Uniform","dull green",s+"front-4.png",(1360,1950,60,80)),("Panels","black",c,(1220,640,40,40)),("Skin","ruddy tan",s+"front-4.png",(860,480,120,60)),("Badges","gold",s+"front-4.png",(1480,1630,30,20))],
 choices=["Exact height: the books say just over three feet","Cut of the coat, its trim and stripes","Face and skin tone, apart from the ruddiness","Gold triple acorn for commander","Design of moonometer and arm badge"])
j="local-assets/AF-007/debut/concepts-1/jobs/"; J=lambda n:j+n+"/01.png"; b="local-assets/reference-sheets/build/juliet-strip.png"; fr=(120,20,820,875); ex=(130,20,760,935)
DATA["juliet"]=dict(world="human",ink="#f1ead8",name="Juliet Butler",sub="book 1, teenager",height="168 cm / 66 inches (our choice)",meta=[("Species","Human"),("Family","Butler"),("Brother","Domovoi Butler"),("Home","Fowl Manor")],
 portrait=(J("j3-1"),(60,0,964,1213)),pos="50% 20%",body=(b,None),ruler=(0,0,2770,15.476,168,20,240),labels=[("Front",13.2),("3/4 back",33.0),("Left",52.1),("Right",70.1),("Back",89.1)],
 heads=[("Front",J("js-face-front-1"),fr),("3/4 right",J("js-face-right-1"),(150,20,820,875)),("Left",J("js-head-left-2"),(140,20,820,875)),("Right",J("js-body-right-1"),(300,20,330,352)),("Back",J("js-body-back-2"),(290,20,330,352)),("3/4 back",J("js-head-tqback-1"),(80,10,820,875))],
 expr=[("Friendly",J("js-head-front-2"),ex)]+[(l,J("js-expr-"+k),ex) for l,k in(("Grin","grin"),("Laughing","laugh"),("Bored","bored"),("Determined","determined"),("Surprised","surprised"),("Worried","worried"))],
 canon=[("Hair","blond tresses","Book 1, chapter 7"),("Eyes","enormous blue eyes","Book 1, chapter 6"),("Nose, mouth","narrow nose and full lips","Book 3, chapter 8"),("Ancestry","Asian and European gene mix","Book 3, chapter 4"),("Make-up","glitter mascara","Book 1, chapter 2"),("Nails","long and painted","Book 1, chapter 5"),("Build","gangly kid","Book 3, chapter 9")],
 quotes=[("Lashes like clock springs","Her own words. Book 1, chapter 5"),("spangled nails","Book 1, chapter 6"),("An unusual obsession for a teenage girl","Wrestling. Book 1, chapter 2")],
 itemtitle="Close studies",items=[("Glitter mascara",J("j3-1"),(290,300,340,300)),("Nose and mouth",J("j3-1"),(370,440,250,215)),("Spangled nails",J("j4-suit-2"),(375,705,150,128)),("Hair",J("j3-1"),(130,620,360,310))],
 details=[("Collar and lapel",J("j3-1"),(400,680,480,620)),("Suit",J("js-body-front-2"),(240,330,420,543)),("Shoes",J("js-body-front-2"),(262,1345,165,180))],
 palette=[("Suit","black",J("j3-1"),(800,1000,60,80)),("Shirt","white",J("j3-1"),(500,1080,60,60)),("Hair","dark blond",J("j3-1"),(270,700,80,80)),("Eyes","blue",J("j3-1"),(533,384,5,5))],
 choices=["Exact height","Black suit and white shirt: book 1 does not describe her clothes","Straight hair and its length","Colours of the nails"])
