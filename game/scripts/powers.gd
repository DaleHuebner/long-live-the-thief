extends RefCounted
## The powers of the 18 armor sets, and the parts of the minibosses. What they need to remember is in P.pw
static func on(P:Player,c:String,t:int)->bool:return G.S.cls==c and int(P.mods.get("set5",0))==t and not G.set_off
static func three(P:Player,t:int)->bool:return int(P.mods.get("set3",0))==t
static func rare(P:Player,k:String)->bool:return P.mods.get("rare",[]).has(k)
static func _pop(P:Player,s:String,gap:=2.5)->void:   ## a short word when a power goes off, not every time
	if float(P.pw.get("said_"+s,-9.))<G.now-gap:P.pw["said_"+s]=G.now;G.ui.pop(P,s)
static func _bossy(e:Enemy)->bool:return e.d.has("mech")
static func hit_value(e:Enemy)->float:   ## what one normal hit of yours does to it
	var P:=G.player;var wd:=DB.wp(G.weapon().w);var def:float=e.get_meta("def") if e.has_meta("def") else e.df[DB.tri(e.d.c,wd.c)];return DB.dmg(DB.idmg(G.weapon()),def)*(1.+float(P.mods.get("ring",0.)))
# ---- every frame
static func tick(P:Player,dt:float)->void:
	var w:Dictionary=P.pw
	for k in["wool","owl","ghost","bolt_cd","burn_t"]:if float(w.get(k,0.))>0.:w[k]=float(w[k])-dt
	if on(P,"melee",2) and P.dash_t>0.:
		for e in P.around(.75):
			if not w.get("ram",[]).has(e):w.ram=w.get("ram",[])+[e];P.strike(e,.55,{"extra":true,"push":1.7});G.fx.puff(e.position,8,Color("d8c8a8"));_pop(P,"Ramshackle!")
	if on(P,"ranged",2):
		if P.vel.length()<.4 and P.atk=="" and P.dash_t<=0. and P.drink<=0.:w.still=float(w.get("still",0.))+dt
		else:w.still=0.
		if w.still>=1. and not w.get("charged",false):w.charged=true;G.fx.rise(P.position,16,Color("ffd8a0"),.5,1.4);G.audio.play("tick",-6.)
	if on(P,"magic",5) and float(w.get("burn_t",0.))<=0.:
		w.burn_t=.5
		for e in P.around(3.):
			if e.st in["chase","act","rest","hold"]:e.burn_add("fire",hit_value(e)*.06,1.5)
	if on(P,"magic",5) and randf()<dt*9.:var a:=randf()*TAU;G.fx.rise(P.position+Vector3(cos(a),0,sin(a))*randf_range(1.6,2.9),1,Color("ff9a4a"),.1,.6)
	if on(P,"magic",2) and float(w.get("wool",0.))<=0. and P.fight_t<6. and randf()<dt*7.:var a:=G.now*2.+randf()*TAU;G.fx.spark(P.position+Vector3(cos(a)*.7,randf_range(.3,1.3),sin(a)*.7),1,Color("fff6e8"),.1,.5,Vector3.ZERO,3.,0.)
	var L:Array=w.get("grounds",[])
	for i in range(L.size()-1,-1,-1):
		var q:Dictionary=L[i];q.t-=dt;q.n-=dt
		if q.t<=0.:L.remove_at(i);continue
		for e in G.enemies:
			if not e.alive() or e is Boss and e.fake_of:continue
			var v:Vector3=q.p-e.position;v.y=0;if v.length()>q.r+e.rad*.6:continue
			if q.k=="hole" and not _bossy(e) and v.length()>.4:e.position=G.world.slide(e.position,Vector2(v.x,v.z).normalized()*(1.4 if e.d.u else 2.4)*dt,e.rad*.8)
			if q.n<=0.:
				if q.k=="web":e.slow=maxf(e.slow,1.)
				elif q.k=="fire":e.burn_add("fire",hit_value(e)*.10,1.5)
				else:e.loose(hit_value(e)*.12);G.ui.num(e,str(maxi(1,int(hit_value(e)*.12))),Color("c8a0ff"),true)
		if q.n<=0.:q.n=.5
	w.grounds=L
static func ground(P:Player,k:String,p:Vector3,r:float,t:float,col:String)->void:   ## a patch that works on enemies for a while
	P.pw["grounds"]=P.pw.get("grounds",[]);if P.pw.grounds.size()>4:P.pw.grounds.pop_front()
	P.pw.grounds.append({"k":k,"p":Vector3(p.x,0,p.z),"r":r,"t":t,"n":.05});Haz.new({"k":"circ","w":.02,"rad":r,"pos":Vector3(p.x,0,p.z),"info":{"none":true},"stay":t,"dps":0.,"col":col,"look":{"fire":["fire","ff8a3c"],"web":["silk","e8f4ff"],"hole":["void","9a6cff"]}[k]})
# ---- a dodge begins
static func dash(P:Player)->void:
	var w:Dictionary=P.pw;w.ram=[];w.eye=true
	if on(P,"ranged",3):w.split=true
	if on(P,"ranged",4) and float(w.get("owl",0.))<=0.:w.owl=6.;Decoy.new().setup(P);_pop(P,"Night Owl")
	if on(P,"magic",4) and float(w.get("ghost",0.))<=0.:w.ghost=5.;P.ghost=maxf(P.ghost,P.dash_len+1.);_pop(P,"Ghost of a Chance");G.fx.rise(P.position,18,Color("c8b8ff"),.5,1.6)
# ---- a block has stopped something
static func block(P:Player,stopped:float)->void:
	var w:Dictionary=P.pw
	if on(P,"melee",1):P.hitback=true
	if on(P,"melee",3) and float(w.get("bolt_cd",0.))<=0.:w.bolt=true
	if on(P,"melee",4):w.store=minf(float(w.get("store",0.))+stopped*.6,DB.idmg(G.weapon())*1.1)
# ---- one swing or shot, before it lands. returns how hard it is
static func swing(P:Player,W:Dictionary,wd:Dictionary,dir:Vector3)->float:
	var w:Dictionary=P.pw;var m:=1.
	if wd.c=="melee":
		w.swings=int(w.get("swings",0))+1
		if on(P,"melee",3) and w.get("bolt",false):
			w.bolt=false;w.bolt_cd=2.5;_pop(P,"Deadbolt!");G.audio.play("shot",-4.)
			G.fx.shoot({"pos":P.position+Vector3(0,.95,0)+dir*.6,"dir":dir,"spd":22.,"sz":.4,"col":"9fe0ff","life":11.,"pierce":9,"shape":int(Fx.MINE.get("bow",0)),"spec":true,"done":func(e,_q):P.strike(e,.7,{"extra":true,"from":P.position})})
		if on(P,"melee",5) and int(w.swings)%5==0:ground(P,"fire",P.position+dir*1.9,1.6,3.5,"ff8a3c");_pop(P,"High Noon")
	else:
		if on(P,"ranged",2):
			if w.get("charged",false):m=1.7;w.heavy=G.now;_pop(P,"Bear With Me!");G.fx.slash(P.position,atan2(dir.x,dir.z),1.6,120.,Color("ffd8a0"),Color.WHITE,.25)
			w.charged=false;w.still=0.
		if on(P,"ranged",3) and w.get("split",false):
			w.split=false;_pop(P,"Winging It")
			for s in[-1,1]:P._shoot(W,wd,dir.rotated(Vector3.UP,s*.22),.5,{"extra":true})
	return m
# ---- a hit lands. returns how much stronger it is
static func strike(P:Player,e:Enemy,o:Dictionary)->float:
	var w:Dictionary=P.pw;var x:=1.+float(P.mods.get("ring",0.))
	if e.shield>0. and three(P,6):x*=1.3
	if rare(P,"cragjaw") and e.hp>e.maxhp*.5:x*=1.08
	if o.get("extra",false):return x
	var n:int=P.nhit
	if on(P,"melee",1) and P.hitback:P.hitback=false;x*=1.10;G.fx.spark(e.position+Vector3(0,1,0),6,Color("ffd070"),3.)
	if on(P,"magic",1) and n%5==0:x*=1.20;G.fx.rise(e.position,8,Color("ffb8e0"),e.rad,1.2)
	if rare(P,"thistle-queen") and n%10==0:x*=1.5;G.fx.slash(e.position,0.,1.5,360.,Color("9ccc62"),Color("e8ffb0"),.3)
	if rare(P,"pale-hunter") and w.get("eye",false):x*=1.20
	w.eye=false
	return x
static func after(P:Player,e:Enemy,m:float,o:Dictionary)->void:   ## and what follows from it
	var w:Dictionary=P.pw
	if o.get("extra",false) or not is_instance_valid(e):return
	var n:int=P.nhit;var at:=e.position
	if on(P,"melee",4) and float(w.get("store",0.))>1. and e.alive():var v:float=minf(w.store,hit_value(e)*1.1);w.store=0.;e.loose(v);G.ui.num(e,"%d"%int(v),Color("c0a0ff"),false,true);G.fx.spark(e.position+Vector3(0,1,0),16,Color("b88cff"),4.);_pop(P,"Void Warranty")
	if float(w.get("heavy",-9.))>G.now-1.2 and on(P,"ranged",2) and e.alive() and not _bossy(e):w.heavy=-9.;e.interrupt(true);e.stun=maxf(e.stun,.7)
	if on(P,"ranged",5):
		if w.get("sun_e")!=e:w.sun_e=e;w.sun=0
		w.sun=int(w.get("sun",0))+1
		if int(w.sun)>=5:
			w.sun=0;_pop(P,"Sunburn!");G.fx.slash(at,0.,2.6,360.,Color("ffb040"),Color("fff0c0"),.35);G.fx.spark(at+Vector3(0,.8,0),22,Color("ffb040"),5.);G.audio.play("element",-8.)
			for q in G.enemies.duplicate():if q.alive() and q.position.distance_to(at)<2.6+q.rad:P.strike(q,.4,{"extra":true,"from":at})
	if on(P,"ranged",6) and n%10==0:star(P,e,.9)
	if on(P,"magic",3) and n%5==0:ground(P,"web",at,2.2,4.,"e8f4ff");_pop(P,"Web Designer");if e.alive():P.strike(e,.2,{"extra":true,"from":P.position})
	if rare(P,"sunspear") and o.get("spec",false):
		P.get_tree().create_timer(.5,false).timeout.connect(func():if is_instance_valid(e) and e.alive():P.strike(e,m*.25,{"extra":true,"from":P.position});G.fx.slash(e.position,0.,1.2,360.,Color("ffe08a"),Color.WHITE,.3))
static func star(P:Player,e:Enemy,m:float)->void:
	var p:=e.position;_pop(P,"Shooting Star" if G.S.cls=="ranged" else "Starstruck!")
	Haz.new({"k":"circ","w":.55,"rad":1.8,"pos":p,"info":{"none":true},"col":"ffe9a0","fall":"fallstar","sound":"boom","land":func():
		G.fx.spark(p+Vector3(0,.5,0),26,Color("fff0a8"),5.)
		for q in G.enemies.duplicate():if q.alive() and Vector2(q.position.x-p.x,q.position.z-p.z).length()<1.8+q.rad:P.strike(q,m,{"extra":true,"from":p})})
static func special(P:Player,dir:Vector3)->void:
	if on(P,"melee",6):var L:=P.around(4.6);if L.size()>0:star(P,L[0],1.)
	if on(P,"magic",6):var e:=G.nearest(P.position+dir*3.5,6.);ground(P,"hole",e.position if e else P.position+dir*3.,2.8,3.,"9a6cff");_pop(P,"Space Case")
# ---- something hits you. returns the share that gets through, below 0 when nothing does
static func guard(P:Player,i:Dictionary,big:bool)->float:
	var x:=1.;var k:String=i.get("kind","");if i.get("wave",false):k="wave"
	for q in[["rock",2],["ice",2],["wave",3],["counter",4],["beam",5],["close",5]]:if k==q[0] and three(P,q[1]):x*=.7
	if rare(P,"old-briarback") and not i.get("boss",false) and not i.get("mini",false):x*=.92
	if rare(P,"tungsten-warden") and (big or i.get("wave",false)):x*=.90
	if rare(P,"mist-widow") and G.now-float(P.pw.get("hurt_at",-99.))>6.:x*=.6
	P.pw["hurt_at"]=G.now
	if on(P,"magic",2) and float(P.pw.get("wool",0.))<=0.:
		P.pw["wool"]=15.;G.ui.pop(P,"Wool I Never!");G.audio.play("block",-4.);G.fx.puff(P.position+Vector3(0,.8,0),18,Color("fff8ee"));return .5*x if i.get("miss",false) else -1.
	if rare(P,"emberweaver") and is_instance_valid(i.get("src")) and i.src is Enemy and i.src.alive() and i.src.position.distance_to(P.position)<i.src.rad+2.4:i.src.burn_add("fire",hit_value(i.src)*.35,3.)
	return x
## the shadow of the Night Owl: enemies take it for you
class Decoy extends Node3D:
	var t:=2.;var rad:=.38;var vel:=Vector3.ZERO;var ko:=false;var rig:HeroRig
	func setup(P:Player)->Decoy:
		position=P.position;G.stage.vp.add_child(self);rig=HeroRig.new();add_child(rig);rig.dress(P.rig.look);rig.trail.visible=false;rig.yaw=P.yaw;rig.shown_yaw=P.yaw;rig.param("ghost",1.);rig.tick(.02);G.wards.append(self);G.fx.puff(position,10,Color("7a68a8"))
		for e in G.enemies:if e.alive() and e.st in["chase","act","rest"] and e.tgt==null and not e.has_meta("no_owl"):e.tgt=self
		return self
	func alive()->bool:return t>0.
	func take(_i:Dictionary,_from:Vector3)->String:G.fx.puff(position,6,Color("9a88c8"));return "hit"
	func drain(_v:float)->void:pass
	func hold(_t:float)->void:pass
	func tick(dt:float)->void:
		t-=dt;rig.tick(dt)
		if t<=0.:
			for e in G.enemies:if is_instance_valid(e) and e.tgt==self:e.tgt=null
			G.wards.erase(self);G.fx.puff(position,14,Color("7a68a8"));queue_free()
