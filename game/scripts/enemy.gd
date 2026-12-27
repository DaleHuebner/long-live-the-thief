class_name Enemy extends Node3D
var slug:String;var d:Dictionary;var rig:MobRig
var lv:=1;var hp:=100.;var maxhp:=100.;var dmgv:=100.;var df:=[0.,0.,0.]
var rad:=.6;var yaw:=0.
var st:="idle"            ## idle, chase, act, rest, home, sleep, down, wait, stun
var t:=0.;var cd:=1.;var home:=Vector3.ZERO;var grp:=0;var ai:=0
var group:Array=[]
var atk:Dictionary={};var cur_h:=[]
var first:=true;var wander:=0.;var wdir:=Vector2.ZERO
var slow:=0.;var stun:=0.;var asleep:=0.;var burn:=[];var zapped:=-9.
var guard:=0.;var shield:=0.;var shield0:=0.;var reborn:=false;var rise_:=0.
var hits_on:=0;var last_hurt:=-9.;var clock:=0.;var big_cd:=4.;var pace:=1.   ## some fights are slower than others
var bar:=0.;var passive:=false;var no_pts:=false;var quest_tag:="";var tgt:Node3D
var vel:=Vector3.ZERO;var alpha:=0.;var hidden_:=0.
var cb:=Callable()       ## called when beaten
var atk_n:=0
var wedge:=0.;var detour:=0.;var see_t:=randf()*.2;var see_:=false
func setup(s:String,level:int,p:Vector3)->Enemy:
	slug=s;d=DB.foe[s];lv=level;rig=MobRig.new();rig.setup(s);add_child(rig);position=p;home=p;rad=d.r;yaw=randf()*TAU;rig.yaw=yaw;rig.shown_yaw=yaw
	var a:int=d.a
	if d.u:maxhp=DB.at(DB.UH,lv);dmgv=DB.at(DB.UD,lv)
	else:maxhp=DB.at(DB.NH,lv);dmgv=DB.at(DB.ND,lv)
	df=[DB.at(DB.D0,lv),DB.at(DB.D1,lv),DB.at(DB.D2,lv)]
	if d.has("skin"):for i in 3:df[i]*=1.+d.skin
	if d.has("barrier"):shield=maxhp*.25;shield0=shield
	hp=maxhp;ai=randi()%100;cd=randf_range(.3,1.2);big_cd=randf_range(3.,6.);return self
func alive()->bool:return st!="down" and hp>0.
func info(a:Dictionary)->Dictionary:
	var m:float=a.get("m",1.)
	if first and d.has("first") and m>0.:m*=d.first
	if d.has("rush") and hp<maxhp*.5:m*=1.+d.rush
	if rise_>0.:m*=1.+rise_
	if a.has("marked") and G.player.marked>0.:m*=a.marked;G.player.marked=0.
	return {"d":dmgv,"c":d.c,"m":m,"p":a.get("p",0.),"big":a.get("p",0.)>0. or m>=1.9,"src":self,"fx":a.get("fx",""),"holdt":a.get("holdt",0.),"pin":a.get("pin",0.),"boss":d.get("boss",false),"mini":d.get("mini",false),"kind":"beam" if a.get("k","") in["beam","line"] else a.get("kind",""),"ill":a.get("ill",[])}
func target()->Node3D:
	if is_instance_valid(tgt) and tgt.has_method("take"):return tgt
	return G.player
func notice()->void:
	for e in (group if not group.is_empty() else [self]):
		if is_instance_valid(e) and e.st in["idle","home"]:e.st="chase";e.t=0.;e.first=true;G.ui.pop(e,"!");G.audio.play("notice",-8.)
func tick(dt:float)->void:
	clock+=dt;t+=dt
	if st=="down":_fade(dt);return
	alpha=minf(1.,alpha+dt*2.)
	if burn.size()>0:_burn(dt)
	var k:=1.
	if slow>0.:slow-=dt;k=.8
	var p:=target();var to:=p.position-position;to.y=0;var dist:=to.length();var want:=Vector3.ZERO
	if stun>0. or asleep>0.:
		stun-=dt;asleep-=dt;_drop();rig.want_down=asleep>0.;rig.vel=Vector3.ZERO;vel=Vector3.ZERO
		if asleep>0. and randf()<dt*3.:G.fx.rise(position+Vector3(0,d.h*.8,0),1,Color("c9d8ff"),.2,.2)
		if stun<=0. and asleep<=0.:rig.want_down=false;st="chase";cd=.6
		rig.tick(dt*.4);return
	match st:
		"wait":pass
		"idle":
			wander-=dt
			if wander<0.:wander=randf_range(1.5,4.);wdir=Vector2.from_angle(randf()*TAU)*(1. if randf()<.5 else 0.);if position.distance_to(home)>2.5:wdir=Vector2(home.x-position.x,home.z-position.z).normalized()
			want=Vector3(wdir.x,0,wdir.y)*1.1
			if not passive and p==G.player and G.player.can_be_seen():
				var see:float=(5. if G.has_perk("soft") else 7.)*1.4*(1.-G.player.en("soles"))
				if dist<see and G.world.sees(position,p.position):notice()
			elif not passive and p!=G.player:st="chase"
		"chase":
			cd-=dt*k;big_cd-=dt*k
			if p==G.player:
				if (position.distance_to(home)>21. and G.boss!=self) or not G.player.alive():_go_home();return
			var near:float=d.near;see_t-=dt
			if see_t<=0.:see_t=.18 if dist<12. else .4;see_=dist<rad+p.rad+.5 or G.world.roomy(position,p.position,minf(rad*.7,.8))
			var sees:=see_
			if cd<=0. and sees:
				var a:=choose(dist)
				if not a.is_empty():start(a);return
			var dir:=to/maxf(dist,.01);var goal=near+p.rad*.5+rad*.6
			if dist>goal+.2 or not sees:want=(dir if sees and detour<=0. else G.world.path_dir(position,p.position,true,self,rad*.8 if detour<=0. else .4))*float(d.spd)
			elif dist<goal*.55 and d.c!="melee":want=-dir*float(d.spd)*.6
			else:want=dir.cross(Vector3.UP)*(1. if ai%2==0 else -1.)*.8
			var go_:=dir if sees or want.length()<.3 else want.normalized();yaw=atan2(go_.x,go_.z)
		"act":_act(dt*k,p,to,dist);want=vel
		"rest":
			if t>float(atk.get("r",.5))/k:st="chase"
		"home":
			var h:=home-position;h.y=0
			if t>9.:home=position;h=Vector3.ZERO   # no way back: this will do
			if h.length()<.5:st="idle";hp=maxhp;first=true
			else:want=G.world.path_dir(position,home,false,self,rad*.7)*float(d.spd)*1.2;hp=minf(maxhp,hp+maxhp*dt*.4)
	if st!="act":
		for e in G.enemies:   # keep a little room between them
			if e!=self and e.alive():
				var q:Vector3=position-e.position;q.y=0;var l:=q.length();var m:float=rad+e.rad+.25
				if l<m and l>.01:want+=q/l*(m-l)*5.
		vel=vel.lerp(want*k*pace,minf(1.,dt*8.));if want.length()>.3 and st!="chase":yaw=atan2(want.x,want.z)
	var was:=position
	if vel.length_squared()>.0004:position=G.world.slide(position,Vector2(vel.x,vel.z)*dt,rad*.8 if detour<=0. else minf(rad*.8,.38))
	detour-=dt;wedge=wedge+dt if st=="chase" and want.length()>.5 and was.distance_to(position)<want.length()*k*dt*.2 else 0.   # held up by a corner that is too narrow for it: walk around
	if wedge>.6:wedge=0.;detour=1.2
	rig.yaw=yaw;rig.vel=vel if st!="act" or atk.get("k","") not in["charge","leap"] else Vector3.ZERO if atk.k=="leap" else vel;rig.tick(dt*(1. if slow<=0. else .8))
	guard=maxf(0.,guard-dt);bar=maxf(0.,bar-dt)
	if hidden_>0.:hidden_-=dt;rig.param("gone",clampf(minf(hidden_*3.,1.),0.,.94))
	if hidden_<=0. and hidden_>-9.:rig.param("gone",0.);hidden_=-10.
func _go_home()->void:_drop();st="home";t=0.;vel=Vector3.ZERO
func choose(dist:float)->Dictionary:
	var b:Dictionary=d.get("big",{})
	if not b.is_empty() and big_cd<=0. and dist<float(b.get("rng",8.)) and G.big_free(self):
		big_cd=10. if hp>maxhp*.5 else 5.;return b
	var L:Array=d.atk;var a:Dictionary=L[atk_n%L.size()]
	var rg:float=a.get("rng",float(a.get("rad",2.))+.35)
	if dist-target().rad>rg:
		if a.get("s","")=="melee" and L.size()>1 and dist>4.:atk_n+=1
		return {}
	if dist<float(a.get("min",0.)):
		if L.size()>1:atk_n+=1
		elif d.c!="melee" and dist>1.6:return a
		return {} if dist<1.2 and L.size()>1 else a
	atk_n+=1;return a
func aim(p:Node3D,lead:=0.)->Vector3:
	var q=p.position+(p.vel*lead if "vel" in p else Vector3.ZERO)-position;q.y=0;return q.normalized() if q.length()>.05 else Vector3(sin(yaw),0,cos(yaw))
func start(a:Dictionary)->void:
	atk=a;st="act";t=0.;vel=Vector3.ZERO;cur_h=[];var p:=target();var dir:=aim(p);yaw=atan2(dir.x,dir.z);atk.dir=dir;atk.done=0;atk.from=position
	var w:float=a.w*float(G.set_warn)
	if d.has("mech"):w=(a.w*1.2+.12)*float(G.set_warn)   # a boss gives you time to see it, to think and to step aside
	atk.ww=w;var snd:="windup";var big:bool=float(a.get("p",0.))>0. or a.get("m",1.)>1.6
	if big:snd="bigwarn";G.last_big=G.now;G.last_big_by=self
	G.audio.play(snd,-7. if not big else -3.,randf_range(.94,1.06))
	if a.get("s","")!="":rig.strike(a.s,w,float(a.get("h",.15)),float(a.get("r",.5)))
	var I:=info(a);var R:float=a.get("rad",2.)
	match a.k:
		"arc":
			atk.sd=1. if atk_n%2==0 else -1.
			for i in int(a.get("n",1)):
				var o:={"k":"cone","w":w+i*float(a.get("gap",.3)),"rad":R,"ang":a.ang,"pos":position,"dir":dir,"src":self,"stick":true,"info":I,"sound":"swing"}
				if a.has("claws"):o.claws=float(atk.sd)*(1. if i%2==0 else -1.);o.dir=dir.rotated(Vector3.UP,-o.claws*deg_to_rad(float(a.claws)))
				cur_h.append(Haz.new(o))
			if a.has("claws"):rig.strike("swipeR" if atk.sd>0. else "swipeL",w,float(a.h),float(a.gap)*.6)
		"circ":
			var pos:=position
			match a.get("at","you"):
				"you","track":pos=p.position
				"front":pos=position+dir*(R*.75)
			for i in int(a.n):
				var o:={"k":"circ","w":w+i*float(a.gap),"rad":R,"pos":pos,"src":self,"info":I,"sound":"boom","shake":.05 if not big else .12}
				if a.at=="self":o.stick=true
				if a.at=="track":o.track=p
				if a.get("star",false):o.fall="fallstar"
				if i>0 and a.at!="track":o.pos=pos+Vector3(randf_range(-2.4,2.4),0,randf_range(-2.4,2.4))
				if a.has("jump"):_zap(o,true)
				cur_h.append(Haz.new(o))
			if a.has("pull"):G.player.pull(self,w,float(a.pull))
			if a.has("pull"):cur_h.append(Haz.new({"k":"circ","w":w,"rad":R,"pos":pos,"src":self,"stick":true,"info":{},"drag":true}))
		"bolt":if a.get("gaps",false):
			var n:int=a.n;var c_:=range(1,n-1).filter(func(i):return i not in gap_);c_.shuffle();gap_=c_.slice(0,1 if randf()<.5 else 2);fan_=[]
			for i in n:if i not in gap_:var h:=Haz.new({"k":"line","w":w,"len":7.5,"wid":.34,"pos":position,"dir":fan(dir,i),"src":self,"stick":true,"info":{"none":true},"look":["none",""],"quiet":true});fan_.append([h,i]);cur_h.append(h)
		"line":cur_h.append(Haz.new({"k":"line","w":w,"len":a.len,"wid":a.wid,"pos":position,"dir":dir,"src":self,"info":I,"sound":"beam"}))
		"charge":cur_h.append(Haz.new({"k":"line","w":w,"len":a.len,"wid":a.wid,"pos":position,"dir":dir,"src":self,"info":I.merged({"m":0.,"p":0.,"none":true},true),"go":true}))
		"leap":
			var q:=p.position;var v:=q-position;v.y=0
			if v.length()>9.:q=position+v.normalized()*9.
			q=G.world.slide(position,Vector2(q.x-position.x,q.z-position.z),rad*.8);atk.to=q;cur_h.append(Haz.new({"k":"circ","w":w+float(a.h),"rad":R,"pos":q,"src":self,"info":I,"sound":"boom","shake":.06,"from":position}))
		"beam":
			var b:=atan2(dir.x,dir.z);var s:=deg_to_rad(a.sweep)*.5*(1. if randf()<.5 else -1.);cur_h.append(Haz.new({"k":"beam","w":w,"dur":a.h,"len":a.len,"wid":a.wid,"pos":position,"dir":Vector3(sin(b-s),0,cos(b-s)),"a0":b-s,"a1":b+s,"src":self,"info":I,"stick":true,"sound":"beam","col":"ffb030"}))
		"rings":for i in int(a.n):cur_h.append(Haz.new({"k":"wave","w":w+i*float(a.gap),"spd":6.5,"rad":a.rad,"pos":position,"src":self,"info":I,"col":"ff8a3c"}))
		"safe":
			var q:=p.position+Vector3.RIGHT.rotated(Vector3.UP,randf()*TAU)*randf_range(2.5,4.);q=G.world.slide(p.position,Vector2(q.x-p.position.x,q.z-p.position.z),.5);cur_h.append(Haz.new({"k":"out","w":w,"rad":R,"pos":q,"src":self,"info":I,"sound":"boom","shake":.15}));G.fx.rise(q,20,Color("fff0b0"),R*.7,1.)
		"guard":guard=float(a.h)+w;rig.hold=true
		"vanish":hidden_=w;G.fx.puff(position,16,Color("6a5a90"))
		"collapse":atk.hits=0;G.ui.pop(self,"Hit it 3 times!");cur_h.append(Haz.new({"k":"circ","w":w,"rad":16.,"pos":position,"src":self,"stick":true,"info":I,"grow":true,"sound":"boom","shake":.15,"col":"b45aff"}))
		"siphon":pass
var gap_:=[];var fan_:=[]
func fan(dir:Vector3,i:int)->Vector3:return dir.rotated(Vector3.UP,0. if int(atk.n)==1 else deg_to_rad(lerpf(-atk.spread*.5,atk.spread*.5,i/float(int(atk.n)-1))))
func _act(dt:float,p:Node3D,to:Vector3,dist:float)->void:
	var w:float=atk.ww;var h:float=atk.get("h",.15);vel=Vector3.ZERO
	match atk.k:
		"bolt":
			if t<w*(.8 if dist>5.5 else .45):var q:=aim(p,.12 if dist>5.5 else 0.);yaw=atan2(q.x,q.z);atk.dir=q;for f in fan_:f[0].o.dir=fan(q,f[1])
			if t>=w and atk.done==0:
				atk.done=1;G.audio.play("shot",-7.,randf_range(.9,1.1));var n:int=atk.n;var I:=info(atk);var vol:=[]
				if n>1 and d.has("mech"):I.m=1.
				for i in n:
					if atk.get("gaps",false) and i in gap_:continue
					var dir:=fan(atk.dir,i);var o:={"pos":position+Vector3(0,.9,0)+dir*rad,"dir":dir,"spd":atk.spd*(.85 if d.has("mech") else 1.),"sz":atk.sz,"col":atk.col,"prop":atk.get("prop",""),"life":12.,"foe":true,"info":I,"src":self,"vol":vol}
					if atk.has("bend"):o.merge({"home":true,"tgt":p,"bend":deg_to_rad(float(atk.bend)),"trail":true})
					if atk.has("patch") and self is Boss:   # it comes down a little behind you, and the ground there stays bad for a while
						var me:=self;var k:String=atk.patch;o.life=clampf(position.distance_to(p.position)-rad+randf_range(.6,2.4),3.,12.);o.lands=true;o.end=func(s):if is_instance_valid(me) and me.alive():me.patch(s.p,k)
					G.fx.shoot(o)
				if atk.has("twice"):get_tree().create_timer(.22,false).timeout.connect(func():if alive():var q:=aim(p);G.fx.shoot({"pos":position+Vector3(0,.9,0),"dir":q,"spd":atk.get("spd",8.),"sz":.3,"col":atk.get("col","b8f070"),"life":12.,"foe":true,"info":I,"src":self}))
		"charge":
			if t>=w and t<w+h:
				var v:Vector3=Vector3(atk.dir)*float(atk.len)/h;if atk.get("back",false) and t>w+h*.5:v=-v
				if atk.get("back",false):v*=2.
				vel=v;var tt:=G.targets();
				for x in tt:if x not in cur_h and Vector2(x.position.x-position.x,x.position.z-position.z).length()<rad+x.rad+.15:
					cur_h.append(x);x.take(info(atk),position)
				if randf()<dt*30.:G.fx.puff(position,2,Color("c8b890"))
				var ns:Array=G.world.near_solid(position.x+atk.dir.x*rad,position.z+atk.dir.z*rad,0.)
				if ns[0]<.12 or G.world.raw(position.x+atk.dir.x*(rad+.3),position.z+atk.dir.z*(rad+.3))>0.:
					G.audio.play("thud",-3.);G.stage.shake=.06;G.fx.spark(position+Vector3(atk.dir)*rad+Vector3(0,.6,0),10,Color("ffe0a0"),3.);G.bump.emit(self,position+Vector3(atk.dir)*(rad+.4));t=w+h+.01
			elif t<w*.75:pass
		"leap":
			if t>=w and t<w+h:var u:=(t-w)/h;var q:Vector3=Vector3(atk.from).lerp(atk.to,u);position=Vector3(q.x,position.y,q.z)
			elif t>=w+h and atk.done==0:
				atk.done=1;position=Vector3(atk.to.x,position.y,atk.to.z)
				if atk.has("after") and self is Boss:_landed(atk.after)
		"vanish":
			if t>=w-.55 and atk.done==0:
				atk.done=1;var b:Vector3=p.position-Vector3(sin(G.player.yaw),0,cos(G.player.yaw))*1.7;position=G.world.slide(p.position,Vector2(b.x-p.position.x,b.z-p.position.z),rad*.7);hidden_=.3;var q:=aim(p);yaw=atan2(q.x,q.z);atk.dir=q;G.audio.play("bigwarn",-4.);cur_h.append(Haz.new({"k":"cone","w":.5,"rad":atk.rad,"ang":atk.ang,"pos":position,"dir":q,"src":self,"stick":true,"info":info(atk),"sound":"swing"}));rig.strike("melee",.5,.14,.6)
		"guard":
			if t>w+h:rig.hold=false;rig.calm();guard=0.
		"siphon":
			if t>=w:
				rig.hold=true;var k:=int((t-w)/(h/float(atk.ticks)));G.fx.spark(position.lerp(p.position,randf())+Vector3(0,.8,0),1,Color("9ff0e0"),.4,.3,Vector3.ZERO,2.,0.);yaw=atan2(to.x,to.z)
				if dist>float(atk.brk):t=w+h
				elif k>atk.done:atk.done=k;var hit_:=str(p.take(info(atk),position));if hit_=="hit" and p==G.player:G.ui.sc.more.first("leeched")
		"arc":
			if atk.get("n",1)>1 and t>w+.1 and atk.done==0:atk.done=1;rig.strike(atk.s if not atk.has("claws") else "swipeL" if atk.sd>0. else "swipeR",float(atk.gap)*.7,.12,.4)
	if t>=w+h+(float(atk.get("n",1))-1.)*float(atk.get("gap",0.)):
		rig.hold=false;st="rest";t=0.;first=false;var rate:float=2.5 if d.has("mech") else 1.6 if d.u else 2.;cd=maxf(.15 if not d.has("mech") else .55,rate-w-h-float(atk.get("r",.5)))
		if d.has("mech") and atk.k in["charge","leap"]:atk.r=1.3;cd=.45   # out of breath: your turn
		if d.has("regrow") and hp>0.:heal(maxhp*d.regrow)
		if d.has("rising"):rise_=minf(.3,rise_+d.rising)
func _zap(o:Dictionary,again:bool)->void:   ## lightning strikes the spot, and then it jumps to a second one
	var me:=self;o.col="b8a0ff";o.look=["zap","c8b0ff"];o.sound="element"
	if again:o.land=func():
		if not is_instance_valid(me) or not me.alive():return
		var at:Vector3=o.pos;var P:=G.player;var v:=P.position+P.vel*.35-at;v.y=0;var q=G.world.slide(at,Vector2(v.x,v.z).limit_length(5.),.4);var o2:={"k":"circ","w":.8*float(me.kw if me is Boss else 1.),"rad":float(o.rad)*.8,"pos":Vector3(q.x,0,q.z),"src":me,"info":o.info.merged({"m":float(o.info.m)*.6},true),"shake":.05,"from":at};me._zap(o2,false);o2.land=func():G.fx.bolt(at+Vector3(0,.4,0),o2.pos+Vector3(0,.4,0),Color("c8b0ff"));Haz.new(o2)
func _landed(k:String)->void:   ## what stays where a boss comes down
	var me:=self as Boss;var at:=Vector3(position.x,0,position.z);var o:=1. if k=="ice" else 0.
	if k=="fire":Haz.new({"k":"ring","r0":2.9,"w":.55*me.kw,"rad":4.7,"pos":at,"src":self,"info":info(atk).merged({"m":.6,"ill":["fire",2.5,.04]},true),"sound":"whoosh","col":"ff7a28","look":["flame","ff7a28"]})
	for i in 3+int(o):var a:=TAU*(i+randf()*.4)/(3.+o);me.patch(at+Vector3(cos(a),0,sin(a))*2.1,k,1.25,3.5 if k=="fire" else 5.)
func heal(v:float)->void:
	if burn.any(func(b):return b.k=="poison"):return
	if hp<maxhp:hp=minf(maxhp,hp+v);G.ui.num(self,"+%d"%int(v),Color("8fe08a"));G.fx.rise(position,5,Color("a0f0a0"),rad)
func _drop()->void:   ## stop the running move
	for h in cur_h:if h is Haz and not h.landed:h.cancel()
	cur_h=[];rig.hold=false;guard=0.
	if st=="act":rig.calm()
	if hidden_>0.:hidden_=.01
func interrupt(stop_big:=false)->void:
	if st=="act" and (atk.get("p",0.)<=0. or stop_big):_drop();st="rest";t=0.;atk={"r":.8};cd=1.
func burn_add(k:String,total:float,time:float)->void:   ## each hit adds its share, and the time starts again
	for b in burn:if b.k==k:b.dps=(b.dps*b.t+total)/time;b.t=time;return
	burn.append({"k":k,"dps":total/time,"t":time,"n":0.})
func _burn(dt:float)->void:
	for b in burn.duplicate():
		b.t-=dt;b.n+=dt
		if b.n>=.5:
			b.n-=.5;var v:float=b.dps*.5;loose(v);G.ui.num(self,str(maxi(1,int(v))),Color("9ade6a") if b.k=="poison" else Color("ffa050"),true);G.fx.rise(position,2,Color("9ade6a") if b.k=="poison" else Color("ffa050"),rad)
			if hp<=0.:return
		if b.t<=0.:burn.erase(b)
func loose(v:float)->void:   ## health lost without a hit
	hp-=v;bar=6.
	if hp<=0.:beaten()
## a hit from the player, damage already worked out. returns what really landed
func take(v:float,from:Vector3,o:={})->float:
	if not alive():return 0.
	if st in["idle","home"]:
		if not o.get("quiet",false):notice()
		else:st="chase";t=0.
	hits_on+=1;bar=6.;last_hurt=clock
	if d.has("phase") and hits_on%int(d.phase)==0 and not o.get("sure",false):G.ui.num(self,"miss",Color("d8c8ff"));rig.param("flash",0.);hidden_=.25;G.audio.play("dodge",-8.);return 0.
	if guard>0. and not o.get("sure",false):
		G.ui.pop(self,"Guard!");G.audio.play("clang",-2.);G.fx.spark(position+Vector3(0,1,0),12,Color("d0c0ff"),4.);guard=0.;rig.hold=false;rig.calm();G.player.take({"d":dmgv,"c":d.c,"m":2.,"p":0.,"big":true,"src":self,"fx":""},position);cd=.8;st="rest";t=0.;atk={"r":.4};return 0.
	if shield>0.:
		var s:=minf(shield,v*(1.25 if o.get("fire",false) else 1.));shield-=s;v-=s/(1.25 if o.get("fire",false) else 1.);G.ui.num(self,str(int(s)),Color("bfe8ff"));if shield<=0.:G.audio.play("break");G.fx.spark(position+Vector3(0,1,0),20,Color("fff0b0"),4.)
	if atk.get("k","")=="collapse" and st=="act":
		atk.hits+=1;G.ui.pop(self,str(maxi(0,int(atk.hits_need if atk.has("hits_need") else 3)-atk.hits)))
		if atk.hits>=3:_drop();st="rest";t=0.;atk={"r":1.2};cd=1.2;G.audio.play("break")
	if v>0.:
		hp-=v;G.ui.num(self,str(int(round(v))),o.get("col",Color.WHITE),false,o.get("strong",false))
		var dir:=position-from;dir.y=0;dir=dir.normalized();rig.hurt(dir,1.);G.flash(self,.10)
		if o.has("push") and not d.has("mech"):position=G.world.slide(position,Vector2(dir.x,dir.z)*float(o.push),rad*.8)
		if d.has("thorns"):G.player.direct(v*d.thorns,self)
	if d.has("barrier") and not reborn and hp<maxhp*.5 and hp>0.:reborn=true;shield=maxhp*.10;shield0=maxhp*.25;G.fx.rise(position,20,Color("ffe08a"),rad)
	if hp<=0.:beaten()
	return v
func beaten()->void:
	if st=="down":return
	if d.has("rebirth") and not reborn:
		reborn=true;hp=maxhp*d.rebirth;_drop();stun=1.2;G.fx.rise(position,40,Color("ffb040"),1.);G.audio.play("heal");return
	_drop();hp=0.;st="down";t=0.;rig.want_down=true;rig.vel=Vector3.ZERO;vel=Vector3.ZERO;G.audio.play("down",-4.,randf_range(.9,1.1))
	G.foe_beaten(self)
	if DB.RARE.has(slug) and not G.S.rare.has(slug) and not has_meta("copy") and not G.quest.night2.arena_now() and not G.S.night:
		var own:=false;for i in G.ui.sc.all_gear()+G.S.gear.values().reduce(func(a,g):return a+g.get("wear",{}).values()+g.get("weapons",[]),[])+G.S.get("closet",[]):if i and i.get("uq","")==slug:own=true
		if not own:G.Pick.drop({"kind":"rare","id":slug},position)
	if cb.is_valid():cb.call(self)
func _fade(dt:float)->void:
	rig.tick(dt)
	if t>.55:
		var u:=clampf((t-.55)/.9,0.,1.);rig.param("gone",u)
		if randf()<dt*40.:G.fx.rise(position,2,Color("fff0b8"),rad,d.h)
		if u>=1.:G.enemies.erase(self);queue_free()
