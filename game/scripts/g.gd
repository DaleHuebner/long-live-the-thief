extends Node
## The running game: your save, the place you are in, and the rules that connect everything.
signal beaten(e)          ## an enemy was beaten
signal bump(e,at)         ## a charging enemy ran into something
var S:={}
var stage:Stage;var world:World;var player:Player;var fx:Fx;var ui;var quest;var audio;var game
var input:=Pad.new()
var enemies:=[];var npcs:=[];var things:=[];var hitables:=[];var wards:=[]
var busy:=false            ## talking, scene, menu
var no_heal:=false;var no_exit:=false;var set_off:=false;var god:=false;var in_game:=false
var now:=0.;var last_big:=-99.;var last_big_by:Node
var set_warn:=1.;var boost:=1.   ## how much harder you hit in this fight
var map_id:="";var changing:=false;var picked:={}      ## materials picked up since the last safe place
var cam_to:=Vector3.INF;var cam_soft:=5.;var arena:=Vector3.INF
var respawn:={"map":"in_heal","spot":"in"}
var boss:Enemy
const VER:=4
func _ready()->void:Pad.setup();process_mode=Node.PROCESS_MODE_ALWAYS
func _input(e:InputEvent)->void:input.note(e)
# ---- save data
func fresh(name:String,cls:String,look:Dictionary)->Dictionary:
	var mats:={}
	for t in range(1,7):for k in"mhcw":mats[k+str(t)]=0
	return {"ver":VER,"name":name,"cls":cls,"look":look,"lv":{"melee":0,"ranged":0,"magic":0},"pts":{"melee":0,"ranged":0,"magic":0},"kills":{"melee":0,"ranged":0,"magic":0},"gear":{"melee":{},"ranged":{},"magic":{}},"wear":{},"weapons":[null,null],"cur":0,"inv":[],"mats":mats,"sparks":0,"parts":[],"perks":{"melee":{},"ranged":{},"magic":{}},"elem":"","elems":[],"towns":{},"beaten":{},"keys":{},"flags":{},"q":0,"step":0,"side_q":{},"done":[],"flask":3,"map":"in_heal","pos":[0,2],"chests":[],"cut":{},"time":0.,"side":"","house":{},"starless":false,"elem2":"","night":false,"sl_keys":{},"sl_beaten":{},"sl_parts":{},"opt":{},"jobs":[],"credits":0,"stats":{},"wakes":{},"day":0,"garden":0,"found":[],"safe":{},"graves":[],"tools":{"hatchet":0,"pickaxe":0},"told":{},"rare":[],"pfrac":0.}
func start_gear(c:String)->void:
	var w0:Dictionary=DB.item("weapon",c,0,{"melee":"sword","ranged":"bow","magic":"wand"}[c]);S.weapons=[w0,null];S.wear={};S.cur=0
func lv(c:="")->int:return int(S.lv[c if c!="" else S.cls])
func tier()->int:return DB.tier(maxi(1,lv()))
func skill(c:String)->int:
	var k:int=S.kills[c];return 5 if k>=100 else 4 if k>=60 else 3 if k>=30 else 2 if k>=10 else 1
func weapon()->Dictionary:
	return Ak.item() if Ak.on() else own_weapon()
func own_weapon()->Dictionary:   ## the one that is really yours, also while you hold the dev weapon
	var w=S.weapons[int(S.cur)];if w==null:w=S.weapons[1-int(S.cur)]
	if w==null:w={"k":"weapon","c":S.cls,"t":0,"tm":0,"id":0,"w":{"melee":"sword","ranged":"bow","magic":"wand"}[S.cls]}
	return w
func has_shield()->bool:return S.wear.get("shield")!=null and S.wear.shield.c==S.cls
## the set you wear: pieces of one class and one tier. n is how many there are, the magic gloves count as well
func set_now()->Dictionary:
	var L:={};var W:=weapon();var b:={"c":"","t":0,"n":0}
	for s in["helm","chest","legs","gloves","boots"]:
		var i=S.wear.get(s);if s=="gloves" and i==null and W.w=="gloves":i=W
		if i==null or int(i.t)<1:continue
		var k:=str(i.c)+str(int(i.t));L[k]=L.get(k,0)+1
		if L[k]>b.n or L[k]==b.n and int(i.t)>b.t:b={"c":i.c,"t":int(i.t),"n":L[k]}
	return b
func rare_on()->Array:   ## the one-of-a-kind parts in what you wear and hold
	var o:=[];for i in S.wear.values()+[weapon()]:if i and i.get("uq","")!="":o.append(i.uq)
	return o
## how much harder enemies of an area hit you when your armor was made for an earlier one
func behind(a:int)->float:
	if a<1 or a>6:return 1.
	var W:=weapon();var f:=0.
	for s in DB.SHARE:
		var i=S.wear.get(s);if s=="gloves" and i==null and W.w=="gloves":i=W
		f+=DB.SHARE[s]*clampi(a-(int(i.t) if i else 0),0,2)
	return 1.+DB.BEHIND[a]*f
## the next better piece for your class, and what is still missing for it
func next_piece()->String:
	if not S.flags.has("table") or dev() or lv()<1 or S.flags.has("dream") or S.flags.has("stash"):return ""
	var tr:=tier();var w:=own_weapon();var best:={};var bm:=1e9;var bn:={}
	for k in["weapon","chest","legs","helm","gloves","boots","shield","neck","ring1","ring2"]:
		var o=w if k=="weapon" else S.wear.get(k)
		if k=="weapon" and (w.has("boss") or int(w.t)>=tr):continue
		if k=="shield" and (DB.wp(w.w).th or w.has("boss")):continue
		if k=="gloves" and w.w=="gloves":continue
		if o!=null and int(o.t)>=tr:continue
		var it:Dictionary;var c:Dictionary
		if o!=null and int(o.t)==tr-1 and DB.can_raise(o):it=DB.raised(o);c=DB.raise_cost(o)
		elif k=="weapon":
			var wk:String=w.w if DB.WEAPON[w.w].d[tr]>0 else "sword";it=DB.item("weapon",S.cls,tr,wk);c=DB.cost(it)
		else:it=DB.item("ring" if k.begins_with("ring") else k,S.cls,tr);c=DB.cost(it)
		var miss:=0;for m in c:miss+=maxi(0,int(c[m])-int(S.mats[m]))
		var v:=miss+(0. if k=="weapon" else 6. if k in["chest","legs","helm"] else 12.)
		if v<bm:bm=v;best=it;bn=c
	if best.is_empty():return ""
	var L:=[];for m in bn:var n:=int(bn[m])-int(S.mats[m]);if n>0:L.append("%d %s"%[n,DB.mname(m)])
	return "You can make: "+DB.iname(best) if L.is_empty() else "%s: %s to go"%[DB.iname(best)," and ".join(L.slice(0,2))]
func full_set()->String:
	var c:="";var W:=weapon()
	for s in["helm","chest","legs","gloves","boots"]:
		var i=S.wear.get(s)
		if s=="gloves" and i==null and W.w=="gloves":i=W
		if i==null or (c!="" and i.c!=c):return ""
		c=i.c
	return c
func defense()->Dictionary:
	var o:={"melee":0.,"ranged":0.,"magic":0.,"medium":0.};var W:=weapon();var th:bool=DB.wp(W.w).th or W.has("boss")
	for s in DB.SHARE:
		var i=S.wear.get(s);if s=="gloves" and i==null and W.w=="gloves" and int(W.t)>0:i=W
		var a:Array
		var c:="melee"
		if i==null:a=[DB.DEF[0][0]*DB.SHARE[s],DB.DEF[0][1]*DB.SHARE[s],DB.DEF[0][2]*DB.SHARE[s]];c=S.cls
		else:a=DB.piece_def(i);c=i.c
		for k in DB.CLASS:o[k]+=a[DB.tri(c,k)]
		o.medium+=a[1]
	var m:=1.
	if has_shield() and not th:m+=.02*int(S.wear.shield.t)*(1.5 if full_set()==S.cls and not set_off else 1.)
	if parts_on().has("plate"):m+=.03
	var acc:=0
	for s in["cape","neck","ring1","ring2"]:if S.wear.get(s):acc+=5
	for k in o:o[k]=o[k]*m+acc
	return o
func parts_on()->Array:
	var o:=[]
	for s in["helm","chest","legs"]:var i=S.wear.get(s);if i and i.get("so","")!="" and not o.has(i.so):o.append(i.so)
	return o
func mods()->Dictionary:
	var sn:=set_now();var m:={"set3":int(sn.t) if sn.n>=3 else 0,"set5":int(sn.t) if sn.n>=5 and sn.c==S.cls else 0,"rare":rare_on(),"ring":0.,"health":0.,"en":{},"run":0.,"reach":.15 if has_perk("arms") else 0.,"legs":1. if has_perk("legs") else 0.,"parts":parts_on()}
	var L:=[weapon()];for s in S.wear:if S.wear[s]:L.append(S.wear[s])
	for i in L:if i.has("en") and DB.ENCH.has(i.en[0]):m.en[i.en[0]]=m.en.get(i.en[0],0.)+DB.en_val(i.en[0],int(i.en[1]))
	m.health+=DB.health(lv())*m.en.get("heart",0.);m.reach+=m.en.get("long",0.)
	if has_perk("skin"):m.health+=DB.health(lv())*.04
	if S.wear.get("neck"):m.health+=DB.health(lv())*DB.NECKV[int(S.wear.neck.t)]*.01
	if m.rare.has("fallen-titan"):m.health+=DB.health(lv())*.06
	for s in["ring1","ring2"]:if S.wear.get(s):m.ring+=DB.RINGV[int(S.wear[s].t)]*.01
	if has_perk("wire"):m.en["quick"]=m.en.get("quick",0.)+.25
	return m
func has_perk(k:String)->bool:return S.has("perks") and S.perks[S.cls].values().has(k)
func sip()->float:return (.33 if has_perk("love") else .30)*(.85 if has_perk("sip") else 1.)   ## how much of your health one drink gives back
## how many dodges you have in a row: two, and one more after the bosses of area 1, 3 and 5
func max_dash()->int:
	if dev():return 5
	var n:=2
	for i in[1,3,5]:if S.get("beaten",{}).has("b%d"%i):n+=1
	return n
func dash_word()->String:return ["","One","Two","Three","Four","Five"][clampi(max_dash(),1,5)]
## a boss gave you one more: said as soon as the screen has room for it
func dash_won()->void:
	var n:=max_dash();var me:=S.name as String
	while in_game and S.get("name","")==me:
		await get_tree().create_timer(.5).timeout
		if ui.ban[2]<=0. and not busy and not changing and ui.screen=="" and ui.talk.is_empty():break
	if not in_game or S.get("name","")!=me or player==null:return
	dash_card()
## the card that shows it. It comes back after loading until you have seen it
func dash_card()->void:
	var n:=max_dash();if dev() or n<=int(S.flags.get("dash_seen",2)):return
	player.dash_n=n;fx.rise(player.position,40,Color("9fe0ff"),.6,2.)
	await ui.show_card({"title":"One more dodge","icon":"res://art/ui/icons/%s-%d-boots.png"%[S.cls,int(S.wear.boots.t) if S.wear.get("boots") else 1],"dots":[int(S.flags.get("dash_seen",2)),n],"text":"You can dodge %s times in a row now before you need a short rest. Press %s to dodge, and press it again right after."%[["","one","two","three","four","five"][clampi(n,1,5)],input.name("dash")]})
	S.flags["dash_seen"]=n;S.flags["dash_new"]=true;save()
func dash_back()->float:return (2.7 if has_perk("spring") else 3.)*(1.-player.en("heel"))*(.88 if player.mods.rare.has("star-eater") else 1.)-(.5 if S.side=="voidguard" and S.flags.has("side3") else 0.)
## what the story has shown you. Nothing in the menus talks about the rest
func open_to(k:String)->bool:
	if dev():return true
	match k:
		"temper":return quest.past("t2") or at_step("t2",2)
		"ench":return quest.past("q5") or at_step("q5",1)
		"elem":return not S.elems.is_empty()
		"socket":return quest.past("q5") or at_step("q5",1) and S.flags.has("socket")
	return true
func at_step(id:String,n:int)->bool:return S.q<quest.list.size() and quest.list[S.q].id==id and int(S.step)>=n
func flask_max()->int:return 3+int(towns_n()/2)+(1 if has_perk("sip") else 0)+(1 if S.side=="lamplighters" and S.flags.has("side3") else 0)
func towns_n()->int:return S.towns.size()
func glow_hex()->String:
	if S.get("elem","")!="":return DB.ELEM[S.elem][2]
	return ["ffd070","c8d8f0","70d8ff","b880ff","ffe08a","fff0b0"][maxi(0,int(weapon().t)-1)]
func glow_color()->Color:return Color.html(glow_hex())
const Pick:=preload("res://scripts/pick.gd")
const Powers:=preload("res://scripts/powers.gd")
var feats:=preload("res://scripts/feats.gd").new()   ## achievements
func stat(k:String,v:=1.)->void:S.stats[k]=S.stats.get(k,0.)+v
# ---- hatchet and pickaxe: each has a level of its own, and trees and rocks need the level of their land
const TOOLN:={"hatchet":"Hatchet","pickaxe":"Pickaxe"}
func tool_lv(k:String)->int:return int(S.get("tools",{}).get(k,0))
func tool_name(k:String)->String:var n:=tool_lv(k);return ("Rusty" if n<1 else DB.MAT.m[n])+" "+TOOLN[k]
func tool_cost(k:String)->Dictionary:var n:=tool_lv(k)+1;return {} if n>6 else {"m%d"%n:10,"w%d"%n:5}
func tool_most()->int:   ## as far as the towns you saved can bring a tool
	var n:=0;for a in S.towns:n=maxi(n,int(a))
	return n
func tool_due(k:String)->bool:
	var c:=tool_cost(k)
	if c.is_empty() or tool_lv(k)>=tool_most():return false
	for m in c:if int(S.mats[m])<int(c[m]):return false
	return true
func tool_up(k:String)->void:
	S.tools[k]=mini(6,tool_lv(k)+1);audio.play("temper");stat("tools");if player:player.refresh();fx.rise(player.position,16,Color("ffb060"),.5,1.4)
	quest.event("tool",k);save()
func tool_no(k:String,a:int)->String:   ## why a tool cannot do it, or nothing when it can
	var n:=tool_lv(k);if n>=a:return ""
	if n<1:return "Your %s is too rusty for this. Make it new at the forge in Starbrook."%k if S.flags.has("tools0") else "You need a %s for this. Somebody in Starbrook has one to spare."%k
	var s:="Your %s is too soft for %s. "%[tool_name(k),DB.MAT["w" if k=="hatchet" else "m"][a]]
	return s+("Make it stronger at a forge, under Tools." if tool_most()>n else "The people of %s can help you with that, once they are safe."%DB.TOWNS[a])
# ---- things in the world
var trails:={}
func trail(n:Node3D)->Array:   ## where somebody has walked, a point every half meter, for those who follow
	var k:=n.get_instance_id()
	if not trails.has(k):
		if trails.size()>12:trails.clear()
		trails[k]=[]
	var T:Array=trails[k]
	if T.is_empty() or T[-1].distance_to(n.position)>.5:
		if not T.is_empty() and T[-1].distance_to(n.position)>4.:T.clear()   # carried off to somewhere else
		T.append(n.position);if T.size()>70:T.pop_front()
	return T
func targets()->Array:
	var o:=[player] if player and not player.ko else []
	for w in wards:if is_instance_valid(w) and w.alive():o.append(w)
	return o
func nearest(p:Vector3,far:float)->Enemy:
	var b:Enemy=null
	for e in enemies:
		if e.alive():
			var d:float=Vector2(e.position.x-p.x,e.position.z-p.z).length()-e.rad
			if d<far:far=d;b=e
	return b
func fighting()->bool:
	if player.fight_t<4.:return true
	for e in enemies:if e.alive() and e.st in["chase","act","rest"]:return true
	return false
func big_free(e:Enemy)->bool:return now-last_big>5. or last_big_by==e or not is_instance_valid(last_big_by)
func hit_things(p:Vector3,dir:Vector3,rng:float,ang:float)->void:
	for w in hitables:
		if is_instance_valid(w.node):
			var q:Vector3=w.node.position-p;q.y=0
			if q.length()<rng+w.r and (q.length()<w.r+.5 or absf(dir.angle_to(q))<deg_to_rad(ang)*.6):w.hit.call()
func flash(n:Node3D,t:float)->void:
	if n.rig.get_meta("fl",false):return
	n.rig.set_meta("fl",true);n.rig.param("flash",.8);get_tree().create_timer(t*.6,false).timeout.connect(_flash_off.bind(n.get_instance_id()))
func _flash_off(id:int)->void:
	var n=instance_from_id(id)
	if is_instance_valid(n) and not n.is_queued_for_deletion():n.rig.param("flash",0.);n.rig.set_meta("fl",false)
func foe_level(a:int)->int:
	var lo:int=[0,1,11,21,31,41,50][a];var hi:int=[0,15,25,35,45,50,50][a];return clampi(maxi(1,lv()),lo,hi)
func spawn(slug:String,p:Vector3,o:={})->Enemy:
	var d:Dictionary=DB.foe[slug];var e:Enemy
	if d.has("mech"):e=Boss.new()
	else:e=Enemy.new()
	e.setup(slug,o.get("lv",foe_level(d.a)),world.slide(p,Vector2(.01,0),d.r));stage.vp.add_child(e);enemies.append(e)
	if o.has("group"):e.group=o.group;o.group.append(e)
	if o.get("awake",false):e.st="chase"
	if o.has("cb"):e.cb=o.cb
	if o.has("tgt"):e.tgt=o.tgt
	if o.has("home"):e.home=world.slide(o.home,Vector2(.01,0),d.r)
	e.rig.tick(.016);e.quest_tag=o.get("tag","");e.no_pts=o.get("no_pts",false);return e
func ring_at(p:Vector3,i:int,n:int,r:=1.6)->Vector3:return p if n==1 else p+Vector3(cos(i*TAU/n+.6),0,sin(i*TAU/n+.6))*r
func element(e:Enemy,v:float)->void:   ## a little of it with every hit
	_element(S.elem,e,v)
	if S.elem2!="" and S.elem2!=S.elem and int(weapon().get("boss",0))>=1000 and is_instance_valid(e) and e.alive():_element(S.elem2,e,v)
var el_snd:=-9.
func _element(k:String,e:Enemy,v:float)->void:
	var c:=Color.html(DB.ELEM[k][2]);if now-el_snd>.9:el_snd=now;audio.play("element",-13.)
	fx.rise(e.position,3,c,e.rad,1.3)
	match k:
		"poison":e.burn_add("poison",v,3.)
		"fire":e.burn_add("fire",v,2.)
		"ice":e.slow=maxf(e.slow,1.5);e.loose(v*.5);ui.num(e,str(maxi(1,int(v*.5))),c,true)
		"lightning":
			if now-e.zapped>5. and float(e.atk.get("p",0.))>0. and e.st=="act":e.zapped=now;e.interrupt(true)
			var L:=enemies.filter(func(x):return x!=e and x.alive() and x.position.distance_to(e.position)<5.);L.sort_custom(func(a,b):return a.position.distance_to(e.position)<b.position.distance_to(e.position))
			fx.wave_ring(e.position,c);e.loose(v*.7);ui.num(e,str(maxi(1,int(v*.7))),c,true)
			for x in L.slice(0,5):fx.bolt(e.position+Vector3(0,1.,0),x.position+Vector3(0,1.,0),c);x.loose(v*.6);ui.num(x,str(maxi(1,int(v*.6))),c,true)
func points(p:int,at:Node3D=null)->void:
	var ex_:=p*player.en("study");p+=int(ex_)+(1 if randf()<ex_-int(ex_) else 0)
	var c:String=S.cls;var best:=0
	for k in DB.CLASS:best=maxi(best,lv(k))
	if lv()<best:p*=3
	S.pts[c]+=p;if at:ui.pop(at,"+%d"%p)
	level_check()
func cap()->int:
	if dev():return 50
	var a:=1
	for i in range(1,6):if S.beaten.has("b%d"%i):a=i+1
	return DB.CAPS[a] if a<6 else 50
func level_check()->void:
	var c:String=S.cls;var up:=false
	while S.pts[c]>=100 and int(S.lv[c])<cap():S.pts[c]-=100;S.lv[c]+=1;up=true
	if up:
		player.refresh();player.hp=player.maxhp;audio.play("level");fx.rise(player.position,50,Color("fff0a0"),.8,2.);ui.banner("Level %d"%lv(),perk_note());save()
func perk_note()->String:
	for p in DB.PERK:if p[0]==lv():return "A new perk is open. Pick one on the Perks page."
	if lv() in[11,21,31,41,50]:return "%s gear can be made now."%DB.MAT["m" if S.cls=="melee" else "h" if S.cls=="ranged" else "c"][tier()]
	return "Your health is now %d."%int(player.maxhp)
func give(k:String,n:int,at=null,safe:=false)->void:
	if k=="sparks":S.sparks+=n
	else:
		if n>0 and not found(k):S.seen[k]=true;ui.toast("Something new: "+DB.mname(k))
		S.mats[k]=mini(99999,int(S.mats[k])+n)
	if not safe:picked[k]=picked.get(k,0)+n
	ui.gain(k,n)
	if at is Vector3:fx.rise(at,8,Color("ffe9b0"),.4)
## has this material ever been in your bag?
func found(k:String)->bool:
	if not S.has("seen"):   # a story from before this was kept
		S["seen"]={};var a:=1
		for i in range(1,6):if S.beaten.has("b%d"%i):a=i+1
		for m in S.mats:if int(S.mats[m])>0 or int(m.substr(1))<a:S.seen[m]=true
	return S.seen.has(k)
func row_open(tr:int)->bool:return found("m%d"%tr) or found("h%d"%tr) or found("c%d"%tr) or found("w%d"%tr)
func more(n:int)->int:
	var f:float=n*(1.+player.en("find"));var i:=int(f);return i+(1 if randf()<f-i else 0)
const CLOTH_FOES:=["thorn-slinger","candle-wisp","crag-spitter","fog-caller","tungsten-golem","silkweaver","voidsteel-knight","ghostwood-witch","aether-sentinel","ember-oracle","starmetal-colossus","nebula-seer"]   ## these leave cloth, all others hide
func foe_beaten(e:Enemy)->void:
	var d:Dictionary=e.d;var a:int=d.a
	if player.mods.parts.has("moss"):player.heal(player.maxhp*.02,false)
	if player.mods.parts.has("fuse"):
		for x in enemies:if x!=e and x.alive() and x.position.distance_to(e.position)<2.6:x.loose(DB.idmg(weapon())*.2*.5);fx.spark(e.position+Vector3(0,1,0),20,Color("ffd070"),5.)
	if has_perk("gift"):
		for x in enemies:if x!=e and x.alive() and x.position.distance_to(e.position)<2.8:x.loose(DB.idmg(weapon())*.3*.6)
		fx.spark(e.position+Vector3(0,1,0),18,glow_color(),5.);fx.slash(e.position,0.,2.8,360.,glow_color(),Color.WHITE,.3)
	if not d.has("mech") and not e.no_pts:
		if true:
			S.kills[S.cls]+=1;var k0:int=S.kills[S.cls]
			if k0 in[10,30,60,100]:ui.toast("%s skill %d! %s"%[DB.CNAME[S.cls],skill(S.cls),_sk_note()])
			if a==6 and lv()>=50:give(["m6","w6","h6","c6"][randi()%4],2,e.position)
			else:
				var p:=10. if d.u else 5.
				if lv()>=DB.CAPS[clampi(a,1,6)]:p=p*.25+float(S.get("pfrac",0.));S["pfrac"]=p-int(p)   # enough learned here: what is left over counts later
				if int(p)>0:points(int(p),e)
			stat("foes")
		var cl:bool=e.slug in CLOTH_FOES;var n:=randi_range(2,4)+(1 if has_perk("pockets") else 0)+(2 if a==6 and has_perk("star") else 0);give(("c" if cl else "h")+str(a),more(n),e.position)
		if d.c=="magic":give("sparks",1+(1 if randf()<player.en("spare") else 0),e.position)
		if player.en("treat")>0.:player.heal(player.maxhp*player.en("treat"),false)
		if d.u:
			if has_perk("breath"):player.heal(player.maxhp*.08)
			if (randf()<(.4 if has_perk("eye") else .2) or e.slug=="mossback-toad" and not S.flags.has("part1")) and DB.PART.has(e.slug):Pick.drop({"kind":"part","id":e.slug},e.position)
		job_kill(e.slug)
	beaten.emit(e)
func _sk_note()->String:
	for w in DB.WEAPON:if DB.WEAPON[w].c==S.cls and int(DB.WEAPON[w].sk)==skill(S.cls):return "%s now has its special move, %s."%[DB.WEAPON[w].n,DB.WEAPON[w].sp]
	return ""
# ---- travel
## home from anywhere, also out of a lair (the boss starts over), and back again to the same place
func can_home()->bool:return S is Dictionary and in_game and S.towns.has("1") and home_open() and not S.flags.has("dream") and not S.flags.has("stash")
## the house is yours once Carol has given you the key
func home_open()->bool:return dev() or S.flags.has("house_gift") or quest.past("t3")
func go_home()->void:
	if changing or busy or player.ko or quest.scene or player.locked or not can_home():ui.toast("Not in the middle of this. Try again in a moment.");return
	if map_id=="in_home":
		var b:Dictionary=S.get("back",{})
		if b.is_empty():return
		S.erase("back");go(b.map,"",Vector3(b.x,0,b.z) if b.has("x") else Vector3.INF,true);return
	var at_:=player.position;var from:=map_id
	if arena!=Vector3.INF or no_exit:   # a fight that is locked in starts over: back to the way in
		S["back"]={"map":from}
	else:S["back"]={"map":from,"x":at_.x,"z":at_.z}
	go("in_home","in",Vector3.INF,true)
## leaving the house by the door or from the map closes the light you came through: that is said first
func portal_ok()->bool:
	if map_id!="in_home" or S.get("back",{}).is_empty() or quest.scene:return true
	var n:int=await ui.say([["","Your portal back to %s will close if you leave the house."%quest.graph.get(S.back.map,{}).get("name","where you were")],{"ask":["Stay","Leave anyway"]}])
	return n==1
func travel(map:String,spot:="",at:=Vector3.INF,light:=false)->void:
	if changing:return
	if await portal_ok():go(map,spot,at,light)
func go(map:String,spot:="",at:=Vector3.INF,light:=false)->void:
	if changing:return
	changing=true;busy=true;await _spiders(map)
	if light:await _beam(false)
	await ui.fade(1.,.25);var said:=_cross(map);enter(map,spot,at)
	if light:player.rig.param("gone",1.)
	await get_tree().process_frame;await get_tree().process_frame
	if said>0.:
		while now_cross>0.:now_cross-=get_process_delta_time();await get_tree().process_frame
		ui.crossing={}
	if light:_beam(true)
	await open_eyes(.3)
	while beaming:await get_tree().process_frame
	busy=false;changing=false;quest.arrived()
## between two places: their name on the dark screen, larger when it is a new land. Returns how long it stays
var now_cross:=0.
func _cross(map:String)->float:
	now_cross=0.;var g_:Dictionary=quest.graph.get(map,{});var from:Dictionary=quest.graph.get(map_id,{})
	if g_.is_empty() or from.is_empty() or in_test or quest.scene or map==map_id or g_.kind=="inside" or from.kind=="inside" or map=="in_home":return 0.
	var a:=int(g_.area);var new_land:bool=a!=int(from.area) and a>0;var seen_:bool=S.wakes.has(map);var big=new_land and not S.flags.has("land%d"%a)
	if new_land:S.flags["land%d"%a]=true
	now_cross=1.7 if big else .9 if new_land else .75 if not seen_ else .35
	ui.crossing={"name":DB.AREAS[a] if big or new_land else g_.name,"sub":("Levels %s"%["","1 to 10","11 to 20","21 to 30","31 to 40","41 to 49","50"][a] if big else g_.name) if new_land else "","pic":a if big else 0,"t":0.,"of":now_cross};return now_cross
## travel by light: you melt into sparks that wind upward, and come down again at the other end
var beaming:=false
func _beam(arrive:bool)->void:
	beaming=true;player.ghost=3.;player.vel=Vector3.ZERO;var t:=0.;var T:=.85 if arrive else .8;var c:=glow_color().lerp(Color("ffe9a0"),.6);audio.play("blink");player.rig.play("free_reach",T);fx.wave_ring(player.position,c,2.2)
	while t<T:
		t+=get_process_delta_time();var u:=clampf(t/T,0.,1.);var k:=1.-u if arrive else u;player.rig.param("gone",clampf(k*1.15-.08,0.,1.))
		for i in 3:
			var a:=t*11.+i*TAU/3.;var r:=.75*(1.-k*.55);fx.spark(player.position+Vector3(cos(a)*r,.15+k*2.1,sin(a)*r),1,c,.35,.55,Vector3(0,.6 if not arrive else -.2,0),2.2,-.6)
		await get_tree().process_frame
	player.rig.param("gone",0. if arrive else 1.);if arrive:fx.rise(player.position,24,c,.6,1.6);fx.wave_ring(player.position,c,1.6);player.ghost=.6
	beaming=false
## why you cannot travel to a town right now, or nothing when you can
func _spiders(map:String,sure:=false)->void:   ## asked once, on the way down to where they live
	if (in_test and not sure) or game.opt.has("spiders") or int(quest.graph.get(map,{}).get("area",0))!=3:return
	var n:int=await ui.say([["","Many big spiders live down in the Loomdeep. Some people do not like spiders at all, and that is fine. How should they look?"],{"ask":["Like spiders","Like cats","Like round blobs"]}])
	game.opt["spiders"]=n;game.apply();busy=true;ui.toast("You can change this in the settings at any time.")
func travel_no()->String:
	if dev():return "" if not busy else "Wait a moment."
	if busy or changing or quest.scene or player.locked or player.ko:return "Wait until this moment is over."
	if no_exit:return "Not while a boss is keeping the doors shut."
	if fighting():return "Not in a fight. Get away, or beat them first."
	if quest.running and not quest.step().get("open",false):return "Finish this part of your quest first."
	if world.j.kind=="dungeon" and not S.beaten.has("b%d"%int(world.j.area)):return "Not in here before the boss is beaten."
	if quest.cur().get("first",false):return "First finish \"%s\"."%quest.cur().title
	return ""
func open_eyes(t:float)->void:   ## some scenes open on a dark screen by themselves
	if not quest.map_opts(map_id).get("dark",false):await ui.fade(0.,t)
func clear_map()->void:
	Pick.collect()   # nothing you beat out of somebody stays behind
	for e in enemies:e.queue_free()
	for n in npcs:n.queue_free()
	for w in wards:if is_instance_valid(w):w.queue_free()
	enemies.clear();npcs.clear();things.clear();hitables.clear();wards.clear();boss=null;fx.reset();quest.leave_map()
	if world:world.queue_free();world=null
func enter(map:String,spot:="",at:=Vector3.INF)->void:
	var from:=map_id;clear_map();map_id=map;world=World.new();world.setup(map,stage);stage.vp.add_child(world);if player.get_parent()!=stage.vp:stage.vp.add_child(player)
	var p:=at;no_exit=false;no_heal=false;set_off=false;boost=1.;arena=Vector3.INF
	if p==Vector3.INF:
		if spot!="" and world.spots.has(spot):p=world.spot(spot)
		else:
			p=world.spot("plaza") if world.spots.has("plaza") else world.spot("in") if world.spots.has("in") else world.spot("A") if world.spots.has("A") else world.spot("start") if world.spots.has("start") else Vector3.ZERO
			for e in world.j.exits:if e.to==from:p=Vector3(e.x-e.dx*3.2,0,e.z-e.dz*3.2);player.yaw=atan2(-e.dx,-e.dz)
	player.warp(world.slide(p,Vector2(.01,0),.4));player.aim=Vector3(sin(player.yaw),0,cos(player.yaw));player.carry=null;cam_to=Vector3.INF;stage.focus=player.position
	if map!="in_home":S.erase("back")
	S.map=map;S.pos=[player.position.x,player.position.z]
	if map=="in_home":world.j.name="%s's House"%S.name;quest.graph["in_home"].name=world.j.name
	Fill.map(map)
	if int(world.j.area)>0:S.wakes[map]=true
	if world.j.kind=="town" and S.towns.has(str(int(world.j.area))):safe_here(false)
	audio.song(map);ui.map_name(world.j.name);save()
func safe_here(rest:=true)->void:   ## towns and safe fires
	S.flags.erase("feet_used")
	player.flask=flask_max();picked={};respawn={"map":map_id,"spot":"fire" if world.spots.has("fire") else "in"};S.safe=respawn
	if rest:player.hp=player.maxhp
func player_down()->void:
	stat("ko")
	if is_instance_valid(boss):stat("fell_"+boss.slug)
	await get_tree().create_timer(1.5).timeout
	busy=true;await ui.fade(1.,.5)
	var lost:=_bury();picked={};player.revive();player.flask=flask_max()
	if quest.night2.arena_now():pass
	elif quest.restart():pass
	else:
		var r:Dictionary=S.safe if not S.safe.is_empty() else respawn;enter(r.map,r.spot);quest.arrived()
	await get_tree().process_frame;await open_eyes(.5);busy=false
	if lost:ui.toast("The things you gathered are at your gravestone. Follow the light blue arrow.")
## what you gathered since the last safe place stays behind under a stone, until you come for it
func _bury()->bool:
	if dev() or S.opt.get("keep",false) or S.flags.has("dream"):return false
	var L:={}
	for k in picked:
		var n:int=mini(int(picked[k]),int(S.sparks if k=="sparks" else S.mats[k]))
		if n>0:L[k]=n
	if L.is_empty():return false
	for k in L:
		if k=="sparks":S.sparks-=L[k]
		else:S.mats[k]-=L[k]
	var m:=map_id;var p:=player.position;var a:=int(world.j.area)
	if world.j.kind=="dungeon" and m.length()==2:   # not in a lair, but in front of its door
		m={1:"north_road",2:"shrine_snow",3:"warden_halls",4:"black_pond",5:"light_wall",6:"arena_island"}[a]
		var sp:Array=JSON.parse_string(FileAccess.get_file_as_string("res://data/maps/%s.json"%m)).spots.door;p=Vector3(sp[0]+2.2,0,sp[1]+3.)
	elif arena!=Vector3.INF:p=player.position+(player.position-arena).normalized()*.5
	elif not quest.graph.has(m) or a<1:
		m=DB.TOWN_MAP[maxi(1,a)];p=Vector3(3,0,3)
	S.graves.append({"map":m,"x":snappedf(p.x,.1),"z":snappedf(p.z,.1),"things":L});return true
# ---- time
func tick(dt:float)->void:
	now+=dt;S.time+=dt
	quest.tick(dt)
	player.tick(dt)
	for e in enemies.duplicate():
		if not is_instance_valid(e):continue
		if busy and e.st!="down":   # they breathe while people talk
			e.rig.vel=Vector3.ZERO
			if e.st in["idle","wait","chase","rest"]:e.rig.tick(dt)
		else:e.tick(dt)
	for n in npcs:n.tick(dt)
	for w in wards:if is_instance_valid(w) and w.has_method("tick"):w.tick(dt)
	fx.tick(dt);camera(dt);feats.tick(dt)
	RenderingServer.global_shader_parameter_set("hero_pos",player.position);world.look_for(player.position,dt)
	if not busy and not changing:_exits();_use()
var _say_exit:=0.
var _leave:=0.
func _exits()->void:
	_say_exit-=dt_();var at_exit:=false
	for e in world.j.exits:
		var q:=Vector2(player.position.x-e.x,player.position.z-e.z);var a:float=q.x*e.dx+q.y*e.dz;var b:=absf(q.x*e.dz-q.y*e.dx)
		if a>-1.1 and b<3.2:
			if no_exit:
				if _say_exit<=0. and not player.locked:ui.toast("Not now.");_say_exit=3.
				return
			var why:String=quest.blocked(e.to)
			if why!="":
				if _say_exit<=0.:ui.toast(why);_say_exit=4.
				return
			at_exit=true
			if _pressed_hard():   # stepping back in a fight should not carry you off the map
				_leave+=dt_()
				if _leave<1.1:break
			_leave=0.
			if map_id=="in_home" and not S.get("back",{}).is_empty() and not quest.scene:
				var in_:=Vector3(e.x-e.dx*2.6,0,e.z-e.dz*2.6)
				if await portal_ok():go(e.to,e.get("spawn",""))
				else:player.warp(world.slide(in_,Vector2(.01,0),.4))
				return
			go(e.to,e.get("spawn",""));return
	if not at_exit:_leave=0.
func _pressed_hard()->bool:
	for e in enemies:if e.alive() and not e.passive and e.st in["chase","act","rest"] and e.position.distance_to(player.position)<9.:return true
	return false
func dt_()->float:return get_process_delta_time()
var near:Dictionary={}
func _use()->void:
	near={};var b:=1e9
	for t in things:
		if t.has("on") and not t.on.call():continue
		var p:Vector3=t.node.position if t.has("node") and is_instance_valid(t.node) else t.get("pos",Vector3.INF);var d:=Vector2(p.x-player.position.x,p.z-player.position.z).length()
		if t.has("box"):   # x, z, half width, half depth: a thing you can use from every side
			var x:Array=t.box;d=Vector2(maxf(0.,absf(player.position.x-x[0])-x[2]),maxf(0.,absf(player.position.z-x[1])-x[3])).length();if d>=1.35:continue
			d+=.45
		elif d>=float(t.get("r",1.6)):continue
		if t.has("late"):d+=4.
		if quest.things_.has(t):d-=5.   # what the story asks for comes first
		if d<b:b=d;near=t
	if not near.is_empty() and input.hit("use") and not player.ko and player.atk=="":
		if player.dash_t<=0.:var t:=near;t.cb.call()
func camera(dt:float)->void:
	var f:=player.position+player.aim*.0;var o:=Vector3.ZERO
	if cam_to!=Vector3.INF:f=cam_to
	elif arena!=Vector3.INF:f=player.position.lerp(arena,.38)
	elif world.j.kind=="inside":f=player.position.lerp(Vector3(0,0,-.4),.72)
	if cam_to==Vector3.INF and arena==Vector3.INF and world.has_meta("gate"):var gd:Vector3=world.get_meta("gate");f.z-=2.6*(1.-smoothstep(4.,11.,f.distance_to(gd)))   # a boss door is tall: look up at it
	stage.focus=stage.focus.lerp(f+o,1.-exp(-dt*(cam_soft if cam_to!=Vector3.INF else 7.*walk_x())))
	if stage.focus.distance_to(f)>40.:stage.focus=f
## the walk speed from the settings: 1 to 3 times. Scenes keep their own pace
const WALK:=[1.,1.5,2.,3.]
func walk_x()->float:return WALK[clampi(int(game.opt.get("walk",0)),0,3)]
# ---- dev mode: everything at its best and every place open. The real story waits inside the save until it is turned off
func dev()->bool:return S is Dictionary and S.has("dev")
func dev_on()->void:
	if dev():return
	game.opt["akopen"]=true;game.keep_t=.1;save();var real:Dictionary=S.duplicate(true);real.erase("opt");S.dev=real
	for c in DB.CLASS:
		S.lv[c]=50;S.pts[c]=0;S.kills[c]=maxi(100,int(S.kills[c]))
		for row in DB.PERK:
			if not S.perks[c].has(str(row[0])):S.perks[c][str(row[0])]=row[1][0]
		var g:=dev_gear(c)
		if c==S.cls:S.wear=g.wear;S.weapons=g.weapons;S.cur=0
		else:S.gear[c]=g
	S.inv=[]
	for c in DB.CLASS:
		for w in DB.WEAPON:
			if DB.WEAPON[w].c==c and w!=dev_second(c):S.inv.append(dev_item("weapon",c,6,w))
	for k in S.mats:S.mats[k]=maxi(1000,int(S.mats[k]))
	S.rare=DB.RARE.keys();S.sparks=maxi(1000,int(S.sparks));S.tools={"hatchet":6,"pickaxe":6};S.elems=["poison","fire","ice","lightning"];S.flags.table=true;S.flags.erase("stash")
	if S.get("elem","")=="":S.elem="lightning"
	for i in DB.PART:
		if not S.parts.has(DB.PART[i][0]):S.parts.append(DB.PART[i][0])
	player.refresh(true);player.flask=flask_max();fx.rise(player.position,60,glow_color(),.7,2.4);audio.play("level");save()
func dev_second(c:String)->String:return {"melee":"sword","ranged":"slingshot","magic":"tome"}[c]   # for one hand, so that a shield can be tried as well
func dev_item(k:String,c:String,t:int,w:="")->Dictionary:
	var i:=DB.item(k,c,t,w);i.tm=5
	var e:String={"weapon":"bite","shield":"brace"}.get(k,"pad" if k in["helm","chest","legs","gloves","boots"] else "")
	if e!="":i.en=[e,3]
	return i
func dev_gear(c:String)->Dictionary:
	var w:={}
	for k in["helm","chest","legs","gloves","boots","shield","cape"]:w[k]=dev_item(k,c,6)
	w.neck=DB.item("neck",c,6);w.ring1=DB.item("ring",c,6);w.ring2=DB.item("ring",c,6)
	var b:=DB.boss_weapon(c,1000);b.tm=5;b.en=["bite",3]
	return {"wear":w,"weapons":[b,dev_item("weapon",c,6,dev_second(c))],"cur":0}
func dev_off()->void:
	if not dev():return
	var o=S.get("opt",{});var real:Dictionary=S.dev;real.opt=o;S=real;save();quest.stop();ui.toasts.clear();await game._enter_game(false);ui.toast("Dev mode is off. You are back in your real game.")
# ---- saving
var slot:=0
func path(i:int)->String:return "user://save%d.json"%i
func save()->void:
	if not S.has("name") or in_test:return
	S.stamp=Time.get_unix_time_from_system();var f:=FileAccess.open(path(slot)+".new",FileAccess.WRITE)
	if f:f.store_string(JSON.stringify(S));f.close();DirAccess.rename_absolute(ProjectSettings.globalize_path(path(slot)+".new"),ProjectSettings.globalize_path(path(slot)))
var in_test:=false
func now_real()->float:return Time.get_unix_time_from_system()
func load_slot(i:int)->Dictionary:
	if not FileAccess.file_exists(path(i)):return {}
	var j=JSON.parse_string(FileAccess.get_file_as_string(path(i)));if not j is Dictionary or not j.has("name"):return {}
	if j.get("dev") is Dictionary:j.dev=fix(j.dev)
	return fix(j)
const Lessons:=preload("res://scripts/lessons.gd")
func fix(j:Dictionary)->Dictionary:   ## numbers come back from the file as floats, and older saves may miss parts
	if j.get("ak",false) and game:game.opt["akopen"]=true
	if not j.has("sl_parts"):   # up to 2.2 every Starless boss gave a whole weapon: what you beat then counts as its piece
		j.sl_parts={};for a in j.get("sl_beaten",{}):if int(a)<6:j.sl_parts[str(a)]=true
	if not j.has("tools"):   # up to 2.1 the tools grew with you: they are as good as the towns you saved
		var n:=0;for a in j.get("towns",{}):n=maxi(n,int(a))
		j.tools={"hatchet":n,"pickaxe":n}
	var b:=fresh(j.name,j.cls,j.look);for k in b:if not j.has(k):j[k]=b[k]
	for k in j.mats.keys():if str(k).contains("."):var k0:=str(k).get_slice(".",0);j.mats[k0]=int(j.mats.get(k0,0))+int(j.mats[k]);j.mats.erase(k)   # what broken gear gave under such a name comes back
	for k in["lv","kills","pts","mats","tools"]:for c in j[k]:j[k][c]=int(j[k][c])
	for k in["q","step","cur","sparks","flask","credits","day","garden"]:j[k]=int(j[k])
	if int(j.get("ver",1))<2:Lessons.move_save(j,quest.list);j.ver=2
	if int(j.ver)<3:   # 2.1 built the towns and the house anew: whoever slept there wakes up on the square
		if j.map in DB.TOWN_MAP or j.map=="in_home":j.pos=[]
		j.ver=3
	if int(j.ver)<4:   # 2.5: the minibosses leave a part, also those you beat before
		var R=quest.MINI_OF;for k in R:if j.beaten.has(k) or j.keys.has(R[k][1]):if not j.rare.has(R[k][0]):j.rare.append(R[k][0])
		j.ver=4
	var once:=[]   # up to 2.0.3 an element could be in the list twice
	for e in j.elems:if not once.has(e):once.append(e)
	j.elems=once;_tm(j);return j
func _tm(v:Variant)->void:   ## dev mode once gave out gear that was tempered 25 times: five is the most there is
	if v is Dictionary:
		if v.has("tm"):v.tm=clampi(int(v.tm),0,5)
		if v.has("k"):for k in["t","id","a","n"]:if v.get(k) is float and v[k]==floorf(v[k]):v[k]=int(v[k])   # a piece of gear of tier 1. asked for the material "m1.0", which nobody has
		for k in v:_tm(v[k])
	elif v is Array:for x in v:_tm(x)
const CART:=500   ## a cart holds this much of each kind
func town_gather()->void:   ## what the towns bring in, also while the game is closed: n is the wood and the metal, s the hide and the cloth, which take twice as long
	var t:=Time.get_unix_time_from_system()
	for a in S.towns:
		var T:Dictionary=S.towns[a];var rate:=10./450.
		if a=="1" and S.flags.has("drained") and not S.flags.has("remy_back"):rate*=.5
		var d:=clampf(t-float(T.t),0.,1e7);T.n=maxf(float(T.n),minf(CART,float(T.n)+d*rate));T.s=maxf(float(T.get("s",0.)),minf(CART,float(T.get("s",0.))+d*rate*.5));T.t=t   # an older cart that is fuller than that stays as it is
func cart_of(k:String)->int:var T=S.towns.get(k.substr(1));return 0 if T==null else int(T.n if k[0] in["w","m"] else T.get("s",0.))
func cart_most(a:String)->int:return maxi(int(S.towns[a].n),int(S.towns[a].get("s",0.)))
func job_kill(s:String)->void:
	for j in S.jobs:if j.k=="hunt" and j.foe==s and int(j.n)<5:j.n=int(j.n)+1;ui.toast("%s: %d of 5"%[DB.foe[s].n,j.n])
