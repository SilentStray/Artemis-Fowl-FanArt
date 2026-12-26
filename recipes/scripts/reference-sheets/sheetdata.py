A="characters/AF-001-artemis-fowl-ii/references/age-12/artemis-age12-v2-"; U="characters/AF-003-domovoi-butler/references/debut/butler-debut-v1-"; F="characters/AF-004-foaly/references/debut/foaly-debut-v1-"
top=lambda f,k:(f,(61+550*k,231,530,652)); low=lambda f,k:(f,(61+471*k,993,451,555))
T=lambda l,t:(l,t[0],t[1])
def H6(f,q=(0,2,3,4,5,1),n=("Front","3/4 right","Left","Right","Back","3/4 left")): return [T(l,top(f,k)) for l,k in zip(n,q)]
DATA={}
a=A+"face-sheet.png"; b=A+"body-sheet.png"
DATA["artemis"]=dict(world="human",name="Artemis Fowl II",sub="book 1, age 12",height="146 cm / 57.5 inches at twelve (our estimate)",meta=[("Species","Human"),("Family","Fowl"),("Role","Criminal mastermind"),("Home","Fowl Manor, Ireland")],
 portrait=(A+"face.png",None),body=(b,(60,250,3300,1640)),ruler=(168,0,1590,10.36,146,20,190),labels=[("Front",16),("3/4 front",34.5),("Left",53.5),("Right",72.5),("Back",91)],heads=H6(a),
 expr=[T(l,low(a,k)) for k,l in enumerate(("Sly smirk","Raised brow","Annoyed","Thinking","Surprised","Worried","Cold stare"))],
 canon=[("Skin","white as a vampire","Book 1, chapter 1"),("Build","gaunt","Book 1, chapter 1"),("Eyes","deep blue eyes","Book 1, chapter 4"),("Hair","raven-haired","Book 2, chapter 11"),("Eyebrows","long thin eyebrow","Book 4, chapter 9"),("Hands","slim finger","Book 1, chapter 6"),("Clothes","designer jacket","Book 1, chapter 6")],
 quotes=[("smoothing his dark hair back from a wide, pale brow","Book 2, chapter 1"),("customary sardonic grin","Book 1, chapter 6"),("sharp cheekbones and triangular length of his face","Book 7, chapter 1")],
 itemtitle="Close studies",items=[("Eyes",a,(219,385,210,190)),("Hair, front",a,(170,240,320,190)),("Hair, side",a,(1850,250,300,300)),("Hair, back",a,(2930,250,300,300))],
 details=[("Jacket and tie",b,(480,560,240,300)),("Hand, cuff",b,(1640,1010,200,250)),("Shoes",b,(1650,1470,300,400))],
 palette=[("Suit","charcoal",b,(450,800,60,100)),("Tie","dark navy",a,(315,790,18,60)),("Hair","black",a,(300,262,60,20)),("Skin","very pale",a,(300,440,50,20))],
 choices=["Height at twelve: the books only give it on his fifteenth birthday","Charcoal suit, waistcoat and navy tie: no colours in book 1","Nose, mouth and ears are not described","Face softened: he is still a child"])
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

h="characters/AF-002-holly-short/references/debut/holly-debut-"; a=h+"v3-face-sheet.png"; b="local-assets/reference-sheets/build/holly-body.png"
up=lambda k:(a,(61+471*k,231,451,555)); lo=lambda k:(a,(61+471*k,896,451,555))
DATA["holly"]=dict(world="fairy",name="Holly Short",sub="book 1",height="91.44 cm / 36 inches, exactly three feet",meta=[("Species","Elf"),("Rank","Captain"),("Role","LEPrecon officer"),("Reports to","Commander Root")],
 portrait=(h+"v4-face-front.png",None),pos="50% 50%",body=(b,None),ruler=(0,0,2770,28.434,91.44,10,60),labels=[("Front",14.5),("3/4 front",35.4),("Left",53.4),("Right",69.5),("Back",88.5)],heads=[T(l,up(k)) for l,k in(("Front",0),("3/4 left",1),("Left",3),("Right",4),("Back",6),("3/4 back",5))],
 expr=[T(l,lo(k)) for k,l in enumerate(("Determined","Wry smile","Annoyed","Surprised","Worried","Angry","Thinking"))],
 canon=[("Height","exactly three","Book 1, chapter 3"),("Skin","nut-brown skin","Book 1, chapter 3"),("Hair","cropped auburn hair","Book 1, chapter 3"),("Eyes","round hazel eyes","Book 3, chapter 2"),("Nose","Her nose had a hook","Book 1, chapter 3"),("Chin","pointed chin","Book 2, chapter 9"),("Build","slim frame","Book 1, chapter 3")],
 quotes=[("dull-green jumpsuit up to her chin","Book 1, chapter 3"),("long tapered fingers","Book 1, chapter 3"),("platinum handgun","Book 1, chapter 3")],
 itemtitle="Helmet and equipment, not to scale",itemw=[1.05,1.75,1.75,1.25,1],itemct=True,items=[("Helmet",h+"v3-helmet-front.png",(140,60,1050,1170)),("Dragonfly wings",h+"v4-dragonfly.png",None),("Hummingbird wings",h+"v4-hummingbird.png",None),("Neutrino 2000",h+"v2-neutrino-three-quarter.png",(20,40,984,944)),("Locator",h+"v2-locator.png",(500,420,920,1080))],
 details=[("Arm badge",b,(3775,570,215,290)),("Tag and gun",b,(785,640,290,400)),("Knee pad",b,(525,1740,260,360))],
 palette=[("Uniform","dull green",b,(705,1590,40,60)),("Panels","black",b,(640,1880,30,60)),("Skin","nut brown",a,(228,545,30,25)),("Hair","auburn",a,(265,335,50,30))],
 choices=["Cut of the uniform, its copper coils and net pattern","Triple acorn for captain, and the arm badge","Freckles and short curls","Design of helmet, wings, gun and locator"])
