extends Node
## Every number and name of the game that comes from Dale's board.
const AREAS:=["","The Briarwood","Greyfog Ridge","The Loomdeep","The Ghostwood","The Sunhold","The Starfall"]
const TOWNS:=["","Starbrook","Bellridge","Threadwell","Dimwick","Afterglow","Longshot"]
const TOWN_MAP:=["","starbrook","bellridge","threadwell","dimwick","afterglow","longshot"]
const CAPS:=[0,10,20,30,40,49,50]
const MAT:={"m":["","Copper","Damascus","Tungsten","Voidsteel","Aetherium","Starmetal"],"h":["","Rawhide","Bearpelt","Wyvernhide","Shadowhide","Sunscale","Starscale"],"c":["","Linen","Wool","Silk","Voidsilk","Emberweave","Starsilk"],"w":["","Pine","Mahogany","Ebony","Ghostwood","Glowbark","Starbark"]}
const MATI:={"m":0,"h":1,"c":2,"w":3}
const CLASS:=["melee","ranged","magic"]
const CNAME:={"melee":"Melee","ranged":"Ranged","magic":"Magic"}
# base defenses per tier: strong, medium, weak
const DEF:=[[70,50,30],[125,90,50],[225,160,90],[330,230,130],[405,285,160],[460,325,185],[500,350,200]]
const SHARE:={"helm":.20,"chest":.35,"legs":.25,"gloves":.10,"boots":.10}
const SLOTN:={"helm":"Helmet","chest":"Chestplate","legs":"Platelegs","gloves":"Gloves","boots":"Boots","shield":"Shield","cape":"Cape","neck":"Necklace","ring":"Ring","weapon":"Weapon"}
# weapon: class, main material, second, damage per tier, attacks per second, reach in steps, two handed
const WEAPON:={
"knucks":{"n":"Knucks","c":"melee","m":"m","s":"w","d":[90,165,295,430,525,600,650],"v":1.5,"r":1.25,"arc":70,"th":true,"sp":"One-Two","spd":"Two fast punches that shove the enemy back.","tr":"You keep your full walking speed while you punch.","sk":1},
"dagger":{"n":"Dagger","c":"melee","m":"m","s":"w","d":[95,175,315,460,565,645,700],"v":1.32,"r":1.45,"arc":90,"th":true,"sp":"Slip","spd":"Dash through the enemy and end up behind it. It counts as a dodge.","tr":"10% more damage from behind.","sk":2},
"sword":{"n":"Sword","c":"melee","m":"m","s":"w","d":[110,200,360,530,650,735,800],"v":1.1,"r":1.6,"arc":120,"th":false,"sp":"Big Circle","spd":"A spin that hits everything around you.","tr":"Every swing can hit two enemies.","sk":3},
"scythe":{"n":"Scythe","c":"melee","m":"m","s":"w","d":[0,0,0,0,0,830,900],"v":1.15,"r":2.3,"arc":140,"th":true,"sp":"Reap","spd":"Pulls close enemies in, then cuts them all.","tr":"Reaches twice as far as a sword.","sk":4},
"sling0":{"n":"Throwing Nugget","c":"ranged","m":"m","s":"h","d":[75,140,250,365,445,505,550],"v":1.65,"r":6.,"th":false,"sp":"Handful","spd":"Five nuggets at once in a wide spread.","tr":"You can throw while running.","sk":1},
"blowgun":{"n":"Blowgun","c":"ranged","m":"w","s":"h","d":[90,165,295,430,525,600,650],"v":1.3,"r":6.,"th":true,"sp":"Nap Time","spd":"Puts one normal enemy to sleep for 3 seconds.","tr":"Other enemies don't notice your darts.","sk":1},
"slingshot":{"n":"Slingshot","c":"ranged","m":"w","s":"h","d":[95,175,315,460,565,645,700],"v":1.15,"r":6.,"th":false,"sp":"Big Rock","spd":"Knocks an enemy over and stops its big move.","tr":"Every fourth hit staggers the enemy for a moment.","sk":2},
"bow":{"n":"Bow","c":"ranged","m":"w","s":"h","d":[110,200,360,530,650,735,800],"v":.95,"r":6.,"th":true,"sp":"Straight Through","spd":"An arrow that passes through a whole line of enemies.","tr":"10% more damage from 4 steps away or more.","sk":3},
"crossbow":{"n":"Crossbow","c":"ranged","m":"w","s":"h","d":[0,0,0,0,0,830,900],"v":1.,"r":6.,"th":true,"sp":"Three's a Crowd","spd":"Three bolts, one for each of the closest enemies.","tr":"The first shot after a dodge comes out at once.","sk":4},
"wand":{"n":"Wand","c":"magic","m":"w","s":"c","d":[95,175,315,460,565,645,700],"v":1.15,"r":6.,"th":false,"sp":"Swarm","spd":"Five small lights that each find an enemy.","tr":"Its shots follow the enemy.","sk":1},
"gloves":{"n":"Magic Gloves","c":"magic","m":"c","s":"m","d":[90,165,295,430,525,600,650],"v":1.3,"r":6.,"th":true,"sp":"Talk to the Hand","spd":"A glowing palm that shoves everything in front of you.","tr":"Every hit brings your dodge back a little sooner.","sk":2},
"tome":{"n":"Tome","c":"magic","m":"w","s":"c","d":[110,200,360,530,650,735,800],"v":.95,"r":6.,"th":false,"sp":"Plot Twist","spd":"The ground turns over and throws enemies up.","tr":"Every hit lands on a small area, not one enemy.","sk":3},
"staff":{"n":"Staff","c":"magic","m":"w","s":"c","d":[0,0,0,0,0,830,900],"v":1.,"r":6.,"th":true,"sp":"Stand Back","spd":"A wave that pushes every enemy away.","tr":"Shots pass through the first enemy and hit the next.","sk":4}}
static func wp(w:String)->Dictionary:return WEAPON[w] if w!="ak" else Ak.W   ## the dev weapon is in no list
const BOSSW:={"melee":["scythe","Good Night","Bedtime","A huge overhead swing that knocks small enemies flat."],"ranged":["crossbow","Long Shot","Against All Odds","A bolt that crosses the whole arena and can't miss."],"magic":["staff","Last Word","Full Stop","Every normal enemy near you freezes for 2 seconds."]}
const STARLESS_D:=[0,225,405,595,700,920,920]
const SETN:={"melee":["","Oh Deer","Ramshackle","Deadbolt","Void Warranty","High Noon","Starstruck"],"ranged":["","Leaf Me Alone","Bear With Me","Winging It","Night Owl","Sunburn","Shooting Star"],"magic":["","Late Bloomer","Wool I Never","Web Designer","Ghost of a Chance","Hot Couture","Space Case"]}
const CAPEN:=["","Leaf of Absence","Mist Opportunity","Thread Lightly","Null and Void","Hot Pursuit","Milky Wear"]
const NECKN:=["","Daisy Chain","Stick Your Neck Out","Hanging by a Thread","Collarbone","Hot Under the Collar","Lucky Star"]
const RINGN:=["","Ring a Rosie","Clear as a Bell","Wrapped Around Your Finger","Dead Ringer","Ring of Fire","Saturn Return"]
const SHIELDN:={"melee":"Shield","ranged":"Buckler","magic":"Ward"}
## sets: pieces of the same class and the same tier. Three of them help against the bosses of their area, five have a power of their own
const SET3:=["","What holds you lets go a quarter sooner, and poison wears off sooner too.","You see farther in the fog. Falling rocks and ice hurt you 30% less.","Silk threads snap twice as fast. Shockwaves hurt you 30% less.","Shadow copies look see-through. When an enemy hits back, it hurts you 30% less.","Beams of light and the closing circle hurt you 30% less.","The black star pulls you half as hard. Star shields break faster."]
const SET5:={"melee":["","After a block, your next hit does 10% more damage.","Your dash rams enemies and knocks them back.","After a block, your next swing sends a bolt through a whole line of enemies.","Your blocks store the damage they stop. Your next swing gives part of it back.","Every fifth swing leaves burning ground in front of you.","Your special move drops a star on the enemy."],
"ranged":["","After a dodge, you attack 5% faster for 4 seconds.","Stand still for a second, and your next shot hits hard and staggers the enemy.","Your first shot after a dodge splits in three.","A dodge leaves a shadow of you behind. Enemies attack it for 2 seconds.","Every fifth hit on the same enemy bursts and hits those close by.","Every tenth hit calls down a star."],
"magic":["","Every fifth hit does 20% more damage.","A shield of wool soaks up one hit every 15 seconds.","Every fifth hit leaves a web that slows enemies.","After a dodge, nothing can hurt you for a second. It needs 5 seconds to come back.","Enemies close to you burn.","Your special move leaves a small black star that pulls enemies in."]}
const RINGV:=[0.,1.,1.5,2.,2.5,3.,3.5]      ## percent more damage of one ring
const NECKV:=[0.,3.,4.,5.,6.,7.,8.]         ## percent more health of a necklace
## how much harder an enemy hits armor that was made for an earlier area: a new set takes about 30% off, in every area
const BEHIND:=[0.,.07,.05,.17,.27,.33,.37]
## the one-of-a-kind parts of the minibosses: name, where they fit, what they do
const RARE:={
"old-briarback":["Splintered Tusk","chest","Hits from normal enemies do 8% less damage."],
"thistle-queen":["Queen's Rose","gloves","Every tenth hit lashes out with thorns for half a hit more."],
"cragjaw":["Cragjaw's Tooth","weapon","8% more damage to enemies above half health."],
"mist-widow":["Widow's Veil","helm","When nothing has hit you for 6 seconds, the next hit does 40% less."],
"loom-mother":["Silver Spindle","gloves","You attack 5% faster."],
"tungsten-warden":["Warden's Heart","chest","Shockwaves and other big moves do 10% less damage."],
"captain-nullblade":["Captain's Crest","shield","Your block takes 10% more off."],
"pale-hunter":["Hunter's Eye","helm","Your first hit after a dodge does 20% more damage."],
"sunspear":["Sun Shard","weapon","Your special move hits again a moment later, for a quarter of its damage."],
"emberweaver":["Living Ember","legs","An enemy that hits you from close by catches fire."],
"star-eater":["Star Eater's Maw","boots","Your dodges are back 12% sooner."],
"fallen-titan":["Titan's Plate","legs","6% more health."]}
## enchantments: name, where it fits, what it does, how much on the three ranks, unit, kind. One is worth 2 to 4% of a fight, or a small help
const ENCH:={
"bite":["Bite","weapon","More damage with every hit",[1.,2.,3.],"%","Damage"],
"start":["Good Start","weapon","More damage to enemies above three quarters of their health",[4.,8.,12.],"%","Damage"],
"close":["Closing Time","weapon","More damage to enemies below a quarter of their health",[4.,8.,12.],"%","Damage"],
"charm":["Tenth Time's the Charm","weapon","Every tenth hit is stronger",[10.,20.,30.],"%","Damage"],
"showy":["Showstopper","weapon","Your special move does more damage",[5.,10.,15.],"%","Damage"],
"game":["Big Game","weapon","More damage to unique enemies, minibosses and bosses",[1.5,2.5,3.5],"%","Damage"],
"quick":["Bright Spark","weapon","Your element is stronger",[15.,30.,45.],"%","Damage"],
"treat":["Little Treat","weapon","Beating an enemy heals you",[1.,1.5,2.],"%","Safety"],
"chill":["Cold Shoulder","weapon","Every tenth hit slows the enemy for a moment",[1.,1.5,2.],"s","Safety"],
"long":["Long Story","weapon","Your attacks reach farther",[4.,7.,10.],"%","Help"],
"pad":["Padding","helm chest legs gloves boots","More defense on this piece",[4.,7.,10.],"%","Safety"],
"heart":["Big Heart","helm chest legs gloves boots neck","More health",[1.,1.5,2.],"%","Safety"],
"echo":["Echo","helm neck","Your special move is back sooner",[.2,.3,.4],"s","Damage"],
"clear":["Clear Head","helm","Hazes and curses pass you by, this often",[20.,35.,50.],"%","Safety"],
"study":["Quick Study","helm","More skill points",[2.,4.,6.],"%","Help"],
"thorny":["Hedgehog","chest","An enemy that hits you takes part of it back",[15.,25.,35.],"%","Damage"],
"coat":["Thick Coat","chest","Big moves hurt you less",[2.,3.,4.],"%","Safety"],
"rest":["Deep Breath","chest","Your health comes back faster outside of fights",[15.,30.,45.],"%","Help"],
"march":["Quick March","legs","You run faster outside of fights",[2.,4.,6.],"%","Help"],
"loose":["Loose Fit","legs","Being held or pulled ends sooner",[.2,.4,.6],"s","Safety"],
"firm":["Sure Footing","legs","Hits push you back less",[25.,45.,65.],"%","Help"],
"nimble":["Nimble Fingers","gloves","You attack faster",[.6,1.2,1.8],"%","Damage"],
"steady":["Steady Hands","gloves","You drink from your flask faster",[15.,30.,45.],"%","Safety"],
"neat":["Neat Work","gloves","Breaking gear down gives more back",[5.,10.,15.],"%","Help"],
"heel":["Spring Heel","boots","Your dodges are back sooner",[3.,6.,9.],"%","Safety"],
"soles":["Soft Soles","boots","Enemies notice you later",[7.,14.,20.],"%","Help"],
"away":["Get Going","boots","You run faster for 2 seconds after a dodge",[6.,10.,14.],"%","Safety"],
"brace":["Brace","shield","Your block takes more off every hit",[5.,10.,15.],"%","Safety"],
"walls":["Thick Walls","shield","Your block lets less through",[5.,10.,15.],"%","Safety"],
"shove":["Excuse Me","shield","A block shoves the enemy away and slows it",[1.,1.5,2.],"s","Safety"],
"catch":["Good Catch","shield","A block heals you",[.5,1.,1.5],"%","Safety"],
"slip":["Slip Away","cape","Your dodge goes farther",[10.,15.,20.],"%","Safety"],
"cover":["Under Cover","cape","You take less damage for 2 seconds after a dodge",[3.,5.,7.],"%","Safety"],
"cloak":["Cloak and Dagger","cape","The first hit after a dodge does more damage",[5.,9.,13.],"%","Damage"],
"wind_":["Tailwind","cape","You move faster in a fight",[2.,3.,4.],"%","Safety"],
"find":["Finders Keepers","ring","More from trees, rocks and enemies",[5.,10.,15.],"%","Help"],
"kind":["Kind Hands","ring","Your flask heals more",[5.,10.,15.],"%","Safety"],
"pinky":["Pinky Promise","ring","You take less damage below half of your health",[2.,3.,4.],"%","Safety"],
"grit":["Second Helping","ring","More damage for 5 seconds after you drink",[3.,5.,7.],"%","Damage"],
"spare":["Spare Change","ring","Now and then you find one more spark",[15.,25.,35.],"%","Help"],
"wind":["Second Wind","neck","Once per fight, a KO leaves you with some health",[5.,10.,15.],"%","Safety"],
"brave":["Brave Heart","neck","More damage below half of your health",[2.,4.,6.],"%","Damage"],
"back":["Comeback","neck","Once per fight, you heal when you drop below a quarter of your health",[4.,7.,10.],"%","Safety"]}
const PART:={"goldhorn-ram":["horn","Bent Horn","Your first hit on every enemy does 20% more damage."],"mossback-toad":["moss","Lucky Moss","You heal 2% of your health for every enemy you beat."],"bloodmane-wolf":["fang","Loose Fang","10% more damage while you are below half health."],"quillback":["quill","Quill","Sends back 5% of the damage you take."],"boulderback":["plate","Stone Plate","3% more armor defense."],"twinfang-serpent":["tooth","Twin Tooth","Every 25th hit lands twice."],"blinkshade":["blink","Bottled Blink","Every 25th hit on you misses."],"soul-leech":["leech","Leech Fang","You heal 2% of the damage you do."],"glowbark-titan":["bark","Bark Chip","You start every fight with a shield worth 5% of your health."],"dawn-phoenix":["feather","Warm Feather","Once per fight, you heal 10% when you drop below a quarter of your health."],"supernova-hawk":["fuse","Short Fuse","An enemy you beat hurts the ones next to it for 20% of a normal hit."],"starscale-wyrm":["scale","Rising Scale","Each hit in a row on the same enemy does 1% more, up to 5%."]}
const ELEM:={"poison":["Poison","Every hit leaves poison that ignores defense, for a tenth more damage. Poisoned enemies cannot heal.","7ad05a"],"ice":["Ice","Every hit slows the enemy by 20% for a moment, and the cold bites a little.","9fe0ff"],"fire":["Fire","Every hit burns, for a tenth more damage, and shields take a quarter more.","ff9a4a"],"lightning":["Lightning","Every hit jumps on to all enemies close by, up to five. It stops a big move that is charging, once in five seconds.","fff08a"]}
const PERK:=[
[5,["first","First Strike","Your first hit on an enemy at full health does 20% more damage"],["skin","Thick Skin","4% more health"],["fingers","Light Fingers","Trees and rocks give 1 more"],["hands","Quick Hands","You attack 3% faster"]],
[10,["show","Show-off","Your special is back a second sooner"],["love","Tough Love","Your flask heals a tenth more"],["soft","Soft Shoes","Enemies see you from 5 steps, not 7"],["spring","Spring in Your Step","Your dodges are back 10% sooner"]],
[15,["last","Last Push","10% more damage to enemies below a quarter of their health"],["grip","Firm Grip","Your block takes 5% more off every hit"],["pockets","Deep Pockets","Enemies drop 1 more hide or cloth"],["arms","Long Arms","Your attacks reach 15% farther"]],
[20,["wire","Live Wire","Your element is 25% stronger"],["breath","Second Breath","Heal 8% when you beat a unique enemy"],["legs","Long Legs","Run 10% faster out of combat"],["prickly","Prickly","An enemy that hits you from close by takes a quarter of one of your hits"]],
[25,["crowd","Crowd Pleaser","5% more damage with two or more enemies near you"],["slippery","Slippery","Being held, pinned or pulled ends 1 second sooner"],["waste","Waste Not","Breaking gear down gives back 70%, not half"],["rolling","Rolling Start","Your first hit after a dodge does 12% more damage"]],
[30,["grudge","Grudge","5% more damage for 5 seconds after you get hit"],["yourself","Brace Yourself","Minibosses do 8% less damage"],["eye","Good Eye","Unique enemies drop their part twice as often"],["catch","Catch Your Breath","Your health comes back twice as fast out of fights"]],
[35,["follow","Follow-up","The first hit after a special does 30% more damage"],["sip","Big Sip","Your flask has 1 more use, but each one heals a bit less"],["hammer","Lucky Hammer","A failed temper adds 10%, not 5%"],["gift","Parting Gift","An enemy you beat bursts, and close ones take 30% of one of your hits"]],
[40,["timing","Thief's Timing","A last-moment dodge gives 8% more damage for 5 seconds"],["shrug","Shrug It Off","The first big move in a fight does 25% less"],["qsip","Quick Sip","Drink while you walk"],["slow","Slow Down","Your specials slow enemies for 3 seconds"]],
[45,["encore","Encore","About 1 in 7 specials is back at once"],["feet","Back on Your Feet","Once between rests, a KO leaves you with 15% health"],["regular","Regular Customer","Notice boards pay 5 more"],["booze","Liquid Courage","8% more damage for 6 seconds after you drink"]],
[50,["finale","Grand Finale","5% more damage to bosses"],["stand","Last Stand","8% less damage below half health"],["star","Star Pockets","Starfall enemies drop 2 more"],["after","Afterglow","A special that hits heals 1% of your health"]]]
const LV:=[1,3,5,10,11,13,15,20,21,25,30,31,35,40,41,45,49,50]
const NH:=[350,420,500,650,650,780,900,1150,1150,1350,1600,1600,1750,2000,2000,2150,2350,2400]
const ND:=[115,140,170,200,205,245,280,315,320,390,415,420,470,485,490,525,540,560]
const UH:=[525,630,750,975,975,1170,1350,1725,1725,2025,2400,2400,2625,3000,3000,3225,3525,3600]
const UD:=[170,205,235,290,300,345,390,445,455,530,575,580,635,665,670,715,740,765]
const D0:=[85,105,125,125,150,190,225,225,280,330,330,370,405,405,440,460,460,500]
const D1:=[60,75,90,90,105,130,160,160,195,230,230,260,285,285,310,325,325,350]
const D2:=[35,40,50,50,60,75,90,90,110,130,130,150,160,160,175,185,185,200]
const MBH:=[0,3900,6900,9600,12000,14100,14400]
const BH:=[0,7800,13800,19200,24000,28200,30000]
const BHIT:=[0,255,395,510,590,655,680]
const BDEF:=[0,90,160,230,285,325,350]
const MISS:=[0.,.12,.15,.18,.22,.26,.30]
const SMISS:=[0.,.40,.45,.50,.60,.70,.85]
var foe:={}
var text:={}
func _enter_tree()->void:
	foe=load("res://scripts/foes.gd").new().table()
func at(a:Array,lv:float)->float:
	lv=clampf(lv,1,50)
	for i in LV.size()-1:
		if lv<=LV[i+1]:return lerpf(a[i],a[i+1],(lv-LV[i])/(LV[i+1]-LV[i]))
	return a[-1]
func tier(lv:int)->int:return 1 if lv<=10 else 2 if lv<=20 else 3 if lv<=30 else 4 if lv<=40 else 5 if lv<=49 else 6
func health(lv:int)->int:return 900+100*mini(lv,1)+80*clampi(lv-1,0,20)+60*clampi(lv-21,0,10)+40*clampi(lv-31,0,18)+(80 if lv>=50 else 0)
func r5(v:float)->int:return int(round(v/5.))*5
## damage of a hit against a defense number
func dmg(d:float,def:float)->float:return d*d/(d+2.*maxf(def,0.))
## which of strong(0), medium(1), weak(2) counts when class a is hit by class b
func tri(a:String,b:String)->int:
	if a==b:return 1
	return 0 if {"melee":"ranged","ranged":"magic","magic":"melee"}[a]==b else 2
func better(it:Dictionary)->float:return 1.15 if it.get("uq","")!="" else 1.   ## a piece with a one-of-a-kind part in it
## what a piece costs when it is made out of the one before it: half of the new materials and a few of the old ones
func can_raise(it)->bool:return it is Dictionary and it.k!="cape" and int(it.t)>=1 and int(it.t)<6 and not it.has("boss") and (it.k!="weapon" or it.w!="ak" and int(WEAPON[it.w].d[int(it.t)+1])>0)
func raised(it:Dictionary)->Dictionary:var n:=it.duplicate(true);n.t=int(it.t)+1;return n
func raise_cost(it:Dictionary)->Dictionary:
	var o:={};var a:=cost(raised(it));var b:=cost(it)
	for k in a:o[k]=ceili(a[k]*.5)
	for k in b:o[k]=ceili(b[k]*.3)
	return o
func piece_def(it:Dictionary)->Array:   ## strong, medium, weak of one armor piece with tempering and padding
	var k:String="gloves" if it.k=="weapon" else it.k;var t:int=it.t;var o:=[]
	for i in 3:
		var v:=float(r5(DEF[t][i]*SHARE[k]))*(1.+.01*int(it.get("tm",0) if it.k!="weapon" else 0))
		if it.has("en") and it.en[0]=="pad":v*=1.+en_val("pad",int(it.en[1]))
		o.append(v*better(it))
	return o
func item(k:String,c:String,t:int,w:="")->Dictionary:
	var i:={"k":k,"c":c,"t":t,"tm":0,"id":randi()}
	if w!="":i.w=w
	return i
func boss_weapon(c:String,d:int,t:=6)->Dictionary:var i:=item("weapon",c,t,BOSSW[c][0]);i.boss=d;return i
func iname(it:Dictionary)->String:
	var t:int=it.t
	match it.k:
		"weapon":
			if it.w=="ak":return Ak.nm()
			var W:Dictionary=WEAPON[it.w]
			if it.has("boss"):return "Starless "+W.n if it.boss<1000 or it.get("sl",false) else BOSSW[it.c][1]
			if t==0:return "Worn "+W.n
			return MAT[W.m][t]+" "+W.n
		"cape":return CAPEN[t]
		"neck":return NECKN[t]
		"ring":return RINGN[t]
		"shield":return MAT["m" if it.c=="melee" else "w"][t]+" "+SHIELDN[it.c]
	return MAT[{"melee":"m","ranged":"h","magic":"c"}[it.c]][t]+" "+SLOTN[it.k]
func idmg(it:Dictionary)->float:
	var d:float=it.boss if it.has("boss") else wp(it.w).d[it.t]
	return d*(1.+int(it.get("tm",0))*(.05 if it.has("boss") else .02))*(1.05 if it.get("uq","")!="" else 1.)
func cost(it:Dictionary)->Dictionary:
	var t:=str(int(it.t));var m:={"melee":"m","ranged":"h","magic":"c"}.get(it.c,"m") as String;var s:={"melee":"h","ranged":"c","magic":"m"}.get(it.c,"h") as String
	match it.k:
		"helm":return {m+t:15,s+t:5}
		"chest":return {m+t:30,s+t:5}
		"legs":return {m+t:20,s+t:5}
		"gloves":return {m+t:10}
		"boots":return {m+t:5,s+t:5}
		"cape":return {"c"+t:20,"h"+t:5}
		"neck":return {"m"+t:10,"c"+t:5}
		"ring":return {"m"+t:10,"w"+t:5}
		"shield":
			if it.c=="melee":return {"m"+t:20,"w"+t:5}
			return {"w"+t:20,("h" if it.c=="ranged" else "c")+t:5}
		"weapon":var W:Dictionary=WEAPON[it.w];return {W.m+t:40,W.s+t:10}
	return {}
func main_mat(it:Dictionary)->String:
	var b:=0;var r:="m1"
	var c:=cost(it)
	for k in c:if c[k]>b:b=c[k];r=k
	return r
func mname(k:String)->String:
	if k=="sparks":return "Sparks"
	return MAT[k[0]][int(k[1])]
## how the weavers of the Loomdeep look, from the settings: 0 spiders, 1 cats, 2 blobs
const WEAVERS:=["silkweaver","loom-mother"]
static func spiders()->int:return clampi(int(G.S.opt.get("spiders",0)),0,2) if G.S is Dictionary and G.S.has("opt") else 0
static func spider_tail()->String:return ["","-cat","-blob"][spiders()]   ## stands behind the names of models and pictures
static func spider_word(plural:=false)->String:return ["spider","cat","blob"][spiders()]+("s" if plural else "")   ## for texts
## what sort of thing a piece is
func kind_name(it:Dictionary)->String:return "Weapon" if it.k=="weapon" else "Jewelry" if str(it.k) in["neck","ring","ring1","ring2"] else "Armor"
func short_name(it:Dictionary)->String:return WEAPON[it.w].n if it.k=="weapon" else SHIELDN.get(it.c,"Shield") if it.k=="shield" else SLOTN[it.k]
func icon(it:Dictionary)->String:
	match it.k:
		"weapon":
			if it.w=="ak":return Ak.icon()
			if it.w=="sling0":return "res://art/ui/icons/mat-0-%d.png"%maxi(it.t,1)
			if it.w in["scythe","crossbow","staff"]:return "res://art/ui/icons/%s-%s.png"%["boss" if it.has("boss") else "big",it.w]
			if it.w=="ak":return "res://art/ui/icons/ak.png"
			return "res://art/ui/icons/%s-%d.png"%[it.w,maxi(it.t,1)]
		"cape":return "res://art/ui/cape/cape-%d-small.png"%it.t
		"neck":return "res://art/ui/icons/neck-%d.png"%maxi(it.t,1)
		"ring":return "res://art/ui/icons/ring-%d.png"%maxi(it.t,1)
	return "res://art/ui/icons/%s-%d-%s%s.png"%[it.c,maxi(it.t,1),it.k,spider_tail() if it.c=="magic" and it.t==3 and it.k in["helm","shield"] else ""]
func micon(k:String)->String:
	if k=="sparks":return "res://art/ui/icons/spark.png"
	return "res://art/ui/icons/mat-%d-%s.png"%[MATI[k[0]],k[1]]
func sockets(it:Dictionary)->int:
	if it.k=="chest":return 1
	if it.k=="helm":return 1 if it.t>=3 else 0
	if it.k=="legs":return 1 if it.t>=5 else 0
	return 0
func en_fits(e:String,it:Dictionary)->bool:return str(it.k) in str(ENCH[e][1]).split(" ")
func en_val(e:String,r:int)->float:return float(ENCH[e][3][clampi(r,1,3)-1])*(.01 if ENCH[e][4]=="%" else 1.)
func en_txt(e:String,r:int)->String:return String.num(float(ENCH[e][3][clampi(r,1,3)-1]),1).trim_suffix(".0")+("%" if ENCH[e][4]=="%" else " s")
func en_rank(it:Dictionary)->int:return 1 if it.t<=2 else 2 if it.t<=4 else 3
