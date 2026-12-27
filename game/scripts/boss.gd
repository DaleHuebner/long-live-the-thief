class_name Boss extends Enemy
## Minibosses and bosses. Each has one or two big moves that come every 10 seconds, or every 5 below half health.
signal tock
var mt:=7.;var in_mech:=false;var star:=false;var center:=Vector3.ZERO;var arena_r:=12.
var riposte:=false;var fakes:=[];var fake_of:Boss;var mine:=[];var fogv:=0.;var third:=8.;var lamps:=[]
var pillars_used:=[]
var immune:=false
var dts:=.0166   ## the time of the last step, for loops that wait for tock
var kw:=1.25   ## every warning and every pause of a big move is this much longer than it was first written
const BEAM:=4.8  ## seconds a swinging beam takes to go around: close to the boss you can walk along with it
func setup(s:String,level:int,p:Vector3)->Enemy:
	super.setup(s,level,p);var a:int=d.a;star=G.S.night and G.S.starless
	if star:a=DB.tier(maxi(1,lv))   # they grow with the class you play
	maxhp=(DB.BH if d.boss else DB.MBH)[a]*(1.5 if star else 1.)*float(d.get("tough",1.));dmgv=DB.BHIT[a]*(1.25 if star else 1.);hp=maxhp;center=p;set_meta("def",DB.BDEF[a]);set_meta("miss",(DB.SMISS if star else DB.MISS)[a]);st="wait";kw=(1.08 if star else 1.25)*float(G.set_warn);d=d.duplicate();return self
func begin()->void:
	st="chase";cd=1.2;mt=6.;G.boss=self;var again:=fell()
	if again>0:G.ui.toast("You know how this one fights now. It hurts you %d%% less."%(again*10))
	G.arena=center;G.no_exit=true;home=position;G.audio.boss(true);G.ui.boss_bar(self)
	if slug=="solmarch":_new_pillars.call_deferred()
func miss(o:={})->Dictionary:return {"d":dmgv,"c":d.c,"m":1.,"p":get_meta("miss"),"miss":true,"big":true,"src":self,"fx":"","mini":d.mini,"boss":d.boss}.merged(o,true)
func fell()->int:return 0 if star else mini(3,int(G.S.stats.get("fell_"+slug,0)))   ## each time it beats you, the next try is a little kinder
func wait(s:float)->void:
	var e:=clock+s*kw
	while clock<e:await tock
func tick(dt:float)->void:
	dts=minf(dt,.05)
	if fake_of:
		if not is_instance_valid(fake_of) or not fake_of.alive():_vanish();return
	super.tick(dt)
	if fake_of and G.Powers.three(G.player,4):rig.param("gone",.40);rig.param("ghost",1.)
	if st=="down":return
	if st!="wait" and not fake_of:
		if burn.is_empty()==false and slow>3.:slow=3.
		mt-=dt
		if star and d.boss:third-=dt;_third(dt)
		if mt<=0. and not in_mech and st in["chase","rest"] and stun<=0.:
			in_mech=true;mt=10. if hp>maxhp*.5 else 5. if star else 7.;G.last_big=G.now+3.;G.last_big_by=self;_run()
	_tick_extra(dt);tock.emit()
func _run()->void:
	_drop();st="hold";vel=Vector3.ZERO;G.audio.play("bigwarn",-1.);var q:=aim(target());yaw=atan2(q.x,q.z)
	for m in d.mech:await call("m_"+m)
	in_mech=false
	if st=="hold":st="chase";cd=.8 if star else 2.4   # a big move leaves it open for a moment
	if mt<3.:mt=3.
func pose(s:String,w:float,h:=.2,r:=.6)->void:rig.strike(s,w*kw,h,r)
func here()->Vector3:return Vector3(position.x,0,position.z)
func you()->Vector3:return Vector3(G.player.position.x,0,G.player.position.z)
func ring(at:Vector3,r:float,w:float,o:={})->Haz:return Haz.new({"k":"circ","w":w*kw,"rad":r,"pos":at,"src":self,"info":miss(),"sound":"boom","shake":.14,"col":"ff4a28"}.merged(o,true))
func lane(at:Vector3,dir:Vector3,w:float,o:={})->Haz:return Haz.new({"k":"line","w":w*kw,"len":22.,"wid":2.,"pos":at,"dir":dir,"src":self,"info":miss(),"sound":"beam","shake":.08,"col":"ff4a28"}.merged(o,true))
func face_you()->Vector3:var q:=aim(G.player);yaw=atan2(q.x,q.z);return q
# --- the Briarwood
func m_rootring()->void:
	pose("roar",1.9);ring(here(),5.2,1.9,{"grow":true,"stick":true,"spark":"9ccc62"});await wait(2.1)
	if star:Haz.new({"k":"out","w":1.1*kw,"rad":2.8,"pos":here(),"src":self,"info":miss(),"sound":"boom","shake":.14});await wait(1.3)
func m_thornline()->void:
	for i in (3 if hp<maxhp*.5 else 2):
		var q:=face_you();pose("cast",.95);lane(here(),q,1.,{"spark":"9ccc62"})
		if star:for a in[PI*.5,PI,-PI*.5]:lane(here(),q.rotated(Vector3.UP,a),1.)
		await wait(1.15)
func m_ringline()->void:
	pose("roar",1.7);ring(here(),5.6,1.7,{"grow":true,"stick":true,"spark":"9ff0b0"});await wait(1.85)
	for i in (2 if hp<maxhp*.5 else 1):
		var q:=face_you();pose("charge",.85,.3);lane(here(),q,.9,{"wid":2.4,"spark":"9ff0b0"});await wait(1.05)
# --- Greyfog Ridge
func rocks(n:int,gap:float,w:float,late:=false)->void:
	pose("slam",.7)
	for i in n:
		var p:=you()+G.player.vel*randf_range(0.,.6)
		if i%3!=0:p+=Vector3(randf_range(-4.5,4.5),0,randf_range(-4.,4.))
		if G.world.raw(p.x,p.z)<.3:
			var o:={"fall":"fallrock","spark":"c0c8d0","info":miss({"kind":"rock"})}
			if star:o.land=func():Haz.new({"k":"line","w":.5,"len":7.,"wid":1.6,"pos":p,"dir":Vector3(0,0,1),"src":self,"info":miss({"p":get_meta("miss")*.6}),"sound":"boom"})
			ring(p,1.9,w,o)
		await wait(gap)
func m_rocks()->void:await rocks(7 if hp>maxhp*.5 else 10,.36,1.4);await wait(1.1)
func fog(v:float)->void:fogv=v
func m_fog()->void:
	pose("cast",1.2);G.ui.pop(self,"Where did she go?");fogv=1.;if star:_lanterns()
	var out:=0.;var t0:=clock;var hop:=clock+3.;st="chase"
	while clock-t0<10. and alive():
		var l:=position.distance_to(G.player.position)
		var far_:=7.6 if G.Powers.three(G.player,2) else 6.2
		if l>far_:out+=dts*2.2
		else:out=maxf(0.,out-dts*3.6)
		G.ui.sight=clampf(out/5.,0.,1.)
		if out>=5.:out=0.;G.player.take(miss(),position);G.audio.play("boom")
		if star:
			if lamps.size()>0 and clock-t0>3.*(5-lamps.size()):_blow_out()
		if star and lamps.filter(func(n):return n[0].distance_to(you())<3.2).is_empty():G.player.drain(G.player.maxhp*.02*dts)
		if clock>hop:
			hop=clock+3.
			if out<2.:position=G.world.slide(position,Vector2(randf_range(-3,3),randf_range(-3,3)),rad)
		await tock
	fogv=0.;G.ui.sight=0.
	while lamps.size()>0:_blow_out()
func _lanterns()->void:   ## near a burning lantern the fog cannot bite
	for i in 4:
		var a:=i*TAU/4.+randf();var p=G.world.slide(center,Vector2(cos(a),sin(a))*5.4,.6);var n:MeshInstance3D=G.world.prop("lanternl",p.x,p.z,0.,1.3,false);var o:=G.fx.orb(Color("ffc060"),.34);o.position=p+Vector3(0,1.,0);lamps.append([p,n,o])
	G.ui.toast("The fog hurts. Stay near a burning lantern.")
func _blow_out()->void:var l:Array=lamps.pop_back();G.fx.puff(l[0]+Vector3(0,.6,0),12,Color("d8e8ff"));G.audio.play("whoosh",-6.);G.world.drop_prop(l[1]);l[2].queue_free()
func m_fogrocks()->void:pose("roar",.9);fogv=.5;await wait(.9);await rocks(9,.32,1.3);await spikes();await wait(.9);fogv=0.
func spikes()->void:   ## a line of ice that breaks out of the ground
	if not alive():return
	var n:=1 if hp>maxhp*.5 else 3;pose("slam",.95);var q:=face_you()
	for i in n:lane(here(),q.rotated(Vector3.UP,(i-(n-1)*.5)*.62),1.05,{"len":12.,"wid":1.7,"look":["shard","bfeaff"],"col":"8fd8ff","spark":"dff4ff","sound":"boom","info":miss({"p":float(get_meta("miss"))*.8,"kind":"ice","ill":["ice",3.,0.]})})
	await wait(1.15)
# --- the Loomdeep
## a net of silk thrown along a lane. It holds only who does not step or dodge out of the way
var caught:=false;var reel:=0.
func net(turn_:=0.,quiet:=false)->bool:
	var q:=face_you().rotated(Vector3.UP,turn_);pose("shoot",.95,.2,.5);var got:=[false];var me:=self;var at:=here();G.player.held_safe=0.
	if not quiet:G.ui.pop(self,"She throws a net!" if slug=="loom-mother" else "A net!")
	lane(at,q,.95,{"len":15.,"wid":2.6,"info":{"none":true},"look":["silk","ffb070" if slug=="skyrend" and hp<maxhp*.5 else "e8f4ff"],"sound":"web","spark":"e8f4ff","land":func():
		var P:=G.player;var v=you()-at;var a=v.dot(q);var b:=absf(v.x*q.z-v.z*q.x)
		if me.slug=="skyrend" and me.hp<me.maxhp*.5:for i in 4:me.patch(at+q*(3.+i*3.2),"fire",1.,4.)   # below half the net burns, and so does the ground under it
		if a>-.4 and a<15.3 and b<1.6 and P.ghost<=0. and P.dash_t<=0. and not P.ko and not me.caught:got[0]=true;me.catch_()})
	await wait(1.);return got[0]
func catch_()->void:
	caught=true;reel=1.6 if star else 1.1;G.player.wrap(6 if star else 5);G.ui.pop(G.player,"Attack to tear free!");G.fx.spark(G.player.position+Vector3(0,.8,0),20,Color("e8f4ff"),4.)
func m_tether()->void:
	var got:=await net()
	if not got and slug=="loom-mother" and hp<maxhp*.5 and alive():   # and a second one from another side, for whoever only stepped a little
		await threads(1);got=await net(.0,true)
	if not got:await wait(.5);return
	var P:=G.player;var t:=(2.7 if hp>maxhp*.5 else 2.3)*kw;var e:=clock+t;pose("grab",t*.8/kw,.2,.5);reel=maxf(reel,(position.distance_to(P.position)-rad-1.2)/t)
	while clock<e and caught and alive() and not P.ko:
		var v:=aim(P);yaw=atan2(v.x,v.z);await tock
	if not caught:G.ui.pop(self,"It stumbles!");G.audio.play("break",-6.);stun=maxf(stun,.8 if slug=="loom-mother" else 1.6);st="hold";await wait(.5 if slug=="loom-mother" else 1.2);return
	caught=false;P.unwrap();P.take(miss({"p":float(get_meta("miss"))*(1.3 if slug=="loom-mother" else 1.)}),position);G.audio.play("hurtbig");G.stage.shake=.14;P.knock=(P.position-position).normalized()*7.;await wait(.6)
## she runs along her own silk from place to place, and leaves sticky webs behind
func threads(n:int)->void:
	for i in n:
		if not alive() or caught:return
		var best:=here();var bs:=-1e9
		for k in 14:
			var a:=randf()*TAU;var p=G.world.slide(center,Vector2(cos(a),sin(a))*randf_range(3.,arena_r*.62),rad);var l:float=p.distance_to(here());var y:float=p.distance_to(you());var s:=-absf(l-6.5)-absf(y-5.5)*.8
			if G.world.roomy(here(),p,rad*.6) and s>bs:bs=s;best=p
		if bs<-1e8:return
		var from:=here();var v:Vector3=best-from;v.y=0;yaw=atan2(v.x,v.z);G.audio.play("web",-6.);pose("cast",.45,.2,.2);var e:=clock+.55*kw
		while clock<e and alive():_strand(from+Vector3(0,1.1,0),best+Vector3(0,.5,0),clampf(1.-(e-clock)/(.4*kw),0.,1.));await tock
		if not alive():return
		G.audio.play("whoosh",-3.);var t0:=clock;var dur:=maxf(.28,v.length()/17.)
		while clock-t0<dur and alive():
			var u:=clampf((clock-t0)/dur,0.,1.);var q:Vector3=from.lerp(best,u);position=Vector3(q.x,position.y,q.z);rig.vel=v/dur*.4;_strand(from+Vector3(0,.8,0),here()+Vector3(0,.8,0),1.);await tock
		if not alive():return
		rig.vel=Vector3.ZERO;webs(from.lerp(best,.45),1.7);if hp<maxhp*.5:webs(you()+Vector3(randf_range(-2.4,2.4),0,randf_range(-2.,2.)),1.7)
		await wait(.3)
var web_n:=[]
func webs(p:Vector3,r:float)->void:   ## a web on the ground: it does not hurt, it only slows whoever walks through
	if G.world.raw(p.x,p.z)>-.2:return
	web_n=web_n.filter(func(h):return h in G.fx.haz)
	if web_n.size()>=6:web_n.pop_front().cancel()
	web_n.append(Haz.new({"k":"circ","w":.7*kw,"rad":r,"pos":Vector3(p.x,0,p.z),"src":self,"info":{},"stay":11.,"dps":0.,"slow":true,"col":"e8f4ff","web":true,"look":["silk","e8f4ff"]}))
func _strand(a:Vector3,b:Vector3,u:float)->void:   ## one bright thread, u of the way
	var n:=int(a.distance_to(b)*5.*u)
	for i in n:var k:=float(i)/maxi(1,n)*u;if G.fx.sp.size()<Fx.N:G.fx.sp.append([a.lerp(b,k)+Vector3(0,-.18*sin(k*PI),0),Vector3.ZERO,0.,.04,Color("e8f4ff") if i%3 else Color("a8d8ff"),2.4,0.])
func m_threads()->void:
	pose("roar",.3,.1,.2);await threads(1 if hp>maxhp*.5 else 2);_cocoons();await wait(.35)
var broods:=0;var brood:=[]
func _cocoons()->void:   ## twice in the fight two of her small helpers climb out
	var want:=1 if hp<maxhp*.72 else 0;if hp<maxhp*.36:want=2
	if broods>=want or not alive():return
	broods+=1;G.ui.pop(self,"Two cocoons!");G.audio.play("web")
	for s in[-1.,1.]:
		var p=G.world.slide(here(),Vector2(cos(yaw),-sin(yaw))*s*3.4,.6);var o:=G.fx.orb(Color("e8f4ff"),.55);o.position=p+Vector3(0,.6,0);mine.append(o);G.fx.rise(p,14,Color("e8f4ff"),.4,1.4);_hatch(p,o)
func _hatch(p:Vector3,o:MeshInstance3D)->void:
	await wait(1.3)
	if is_instance_valid(o):o.queue_free()
	if not alive():return
	G.audio.play("break",-8.);G.fx.puff(p,16,Color("e8f4ff"));var e:=G.spawn("silkweaver",p,{"lv":lv,"awake":true,"no_pts":true,"tag":"brood"});e.maxhp*=.45;e.hp=e.maxhp;e.dmgv*=.6;e.scale=Vector3.ONE*.72;e.set_meta("copy",true);e.home=center;brood.append(e)
func waves(n:int)->void:
	if star:n=mini(n,2) if hp<maxhp*.5 else 1
	for i in n:
		if star and i>0:await wait(2.4)   # two waves at once take both of your dashes, so they get time to come back
		pose("slam",.75,.15,.4);await wait(.8);G.stage.shake=.14;G.audio.play("boom");Haz.new({"k":"wave","w":0.,"spd":7. if star else 6.,"rad":15.,"pos":here(),"src":self,"info":miss(),"col":"ffb060"})
		if star:Haz.new({"k":"wave","w":.35,"spd":7.,"rad":17.,"pos":G.world.slide(here(),Vector2(center.x-position.x,center.z-position.z)*2.,1.),"src":self,"info":miss(),"col":"ffb060"})
		await wait(.75)
func m_wave()->void:await waves(2 if hp>maxhp*.5 else 3);await wait(.8)
func m_tetherwave()->void:
	pose("roar",.5,.2,.2);G.audio.play("whoosh");for i in 14:G.fx.puff(here()+Vector3(randf_range(-2,2),0,randf_range(-2,2)),1,Color("e8f4ff"))
	await net();await wait(1.3 if hp>maxhp*.5 else .9);await waves(1);await wait(1.);if caught:caught=false;G.player.unwrap()
# --- fire: what Skyrend breathes, and what burns after it
var turn_n:=0
func m_sky()->void:
	turn_n+=1
	if turn_n%2==1:await m_breath()
	else:await m_tetherwave()
func m_breath()->void:   ## a stream of fire that turns once, from one side to the other. Where it starts from and behind its back nothing burns
	var q:=face_you();var sg:=1. if randf()<.5 else -1.;var a:=atan2(q.x,q.z);var half:=deg_to_rad(82.);var dur:=2.5 if hp>maxhp*.5 else 2.2;var w:=1.25;G.ui.pop(self,"It breathes in!");pose("shoot",w,dur,.6);var from:=here();var a0:=a-sg*half;var a1:=a+sg*half*.72
	var h:=Haz.new({"k":"beam","w":w*kw,"dur":dur,"len":13.,"wid":2.1,"pos":from,"dir":Vector3(sin(a0),0,cos(a0)),"a0":a0,"a1":a1,"src":self,"info":miss({"p":float(get_meta("miss"))*.7,"ill":["fire",3.,.05]}),"sound":"beam","col":"ff7a28","look":["flame","ff7a28"]});var hot:=clock+w*kw+.5
	while h in G.fx.haz and alive():
		yaw=atan2(h.o.dir.x,h.o.dir.z);if clock<w*kw+hot-1.:pass
		if h.t>w*kw and clock>hot:hot=clock+.55;patch(from+Vector3(h.o.dir)*randf_range(4.5,8.5),"fire",1.1,3.)
		await tock
	await wait(.7)
const PATCH:={"fire":["ff7a28",["fire",2.5,.045]],"poison":["8ace4a",["poison",3.,.035]],"ice":["bfeaff",["ice",1.2,0.]]}
var spots_:=[]
func patch(p:Vector3,k:String,r:=1.15,time:=4.)->void:   ## a burning, poisoned or frozen piece of ground
	if G.world.raw(p.x,p.z)>-.1:return
	spots_=spots_.filter(func(h):return h in G.fx.haz)
	if spots_.size()>=8:spots_.pop_front().cancel()
	spots_.append(Haz.new({"k":"circ","w":.45,"rad":r,"pos":Vector3(p.x,0,p.z),"src":self,"info":{},"stay":time,"dps":0.,"ill":PATCH[k][1],"col":PATCH[k][0],"look":{"fire":["flame","ff7a28"],"poison":["pool","8ace4a"],"ice":["shard","bfeaff"]}[k]}))
# --- the Ghostwood
func m_riposte()->void:
	pose("guard",.4,3.,.4);riposte=true;G.ui.pop(self,"It glows. Hold back!");var e:=clock+(3.4 if not star else 5.);var on:=true;var sw:=clock+1.;var g0:=clock;set_meta("blinking",star)
	while clock<e and alive():
		if star and clock>sw:sw+=1.;on=not on;riposte=on;g0=clock;if on:G.audio.play("tick",-2.)
		glow_new=clock-g0<.8   # a blow that was already on its way is forgiven
		rig.param("flash",(.28+.18*sin(clock*14.)) if riposte else 0.);rig.param("flash_col",Color("b48aff"));if riposte and randf()<dts*18.:G.fx.rise(position,1,Color("c8a0ff"),rad,d.h)
		await tock
	riposte=false;glow_new=false;remove_meta("blinking");rig.param("flash",0.);rig.param("flash_col",Color.WHITE)
var glow_new:=false
func split(n:int,rip:bool)->void:
	G.fx.puff(position,20,Color("d8d0f0"));var a0:=randf()*TAU;var k:=randi()%(n+1);var c:=you();var j:=0
	for i in n+1:
		var a:=a0+i*TAU/(n+1);var p=G.world.slide(c,Vector2(cos(a),sin(a))*5.2,rad)
		if i==k:position=p;continue
		var f:Boss=Boss.new();f.setup(slug,lv,p);f.fake_of=self;f.st="hold";f.alpha=1.;f.riposte=rip;G.stage.vp.add_child(f);G.enemies.append(f);fakes.append(f);j+=1
	for f in fakes+[self]:var q:Vector3=c-f.position;f.yaw=atan2(q.x,q.z);G.fx.puff(f.position,14,Color("d8d0f0"))
func _vanish()->void:
	G.fx.puff(position,16,Color("c8b8f0"));G.enemies.erase(self);queue_free()
func unsplit()->void:
	for f in fakes:if is_instance_valid(f):f._vanish()
	fakes.clear()
func m_copies()->void:
	hits_on=0;split(4 if star else 2,false);G.audio.play("blink");G.ui.pop(self,"");var h0:=hits_on;var L:=[]
	for f in fakes+[self]:
		var q:Vector3=you()-f.position;q.y=0;f.rig.strike("shoot",2.2*kw,.2,.4);L.append(Haz.new({"k":"line","w":2.2*kw,"len":16.,"wid":1.5,"pos":Vector3(f.position.x,0,f.position.z),"dir":q.normalized(),"src":self,"info":miss() if f==self else {},"sound":"beam","col":"ff4a28" if f==self else "b08aff"}))
	var e:=clock+2.2*kw+.1
	while clock<e and alive():
		if randf()<dts*21.:G.fx.rise(position,1,Color("fff0a0"),.4,1.8)
		if hits_on>h0:
			for h in L:h.cancel()
			G.ui.pop(self,"Found!");stun=1.2;st="hold";break
		await tock
	unsplit()
func m_falsecopies()->void:
	hits_on=0;split(2,true);G.audio.play("blink");var e:=clock+6.*kw;var h0:=hits_on;var last:=fakes.duplicate()
	for f in fakes:f.rig.param("flash_col",Color("b48aff"))
	var shot:=clock+1.6*kw
	while clock<e and alive() and hits_on-h0<3:
		for f in fakes:if is_instance_valid(f):f.rig.param("flash",.20+.14*sin(clock*12.))
		if clock>shot:
			shot+=1.7*kw
			for f in fakes+[self]:
				if is_instance_valid(f):var q:Vector3=you()-f.position;q.y=0;f.yaw=atan2(q.x,q.z);f.rig.strike("cast",.5,.15,.4);G.fx.shoot({"pos":f.position+Vector3(0,1.,0),"dir":q.normalized(),"spd":6.,"sz":.32,"col":"b880ff","life":12.,"foe":true,"info":{"d":dmgv,"c":d.c,"m":.7,"boss":true,"src":self},"src":self})
		await tock
	if hits_on-h0<3 and alive():
		for f in fakes+[self]:
			if is_instance_valid(f):var q:Vector3=you()-f.position;q.y=0;lane(Vector3(f.position.x,0,f.position.z),q.normalized(),1.)
		await wait(1.2)
	unsplit()
# --- the Sunhold
func pillars()->Array:return G.world.props.filter(func(p):return is_instance_valid(p) and str(p.get_meta("n")).begins_with("pillar") and str(p.get_meta("n"))!="pillarb" and p.position.distance_to(center)<arena_r+8. and not pillars_used.has(p))
func covered(p:Vector3,from:Vector3)->MeshInstance3D:
	var v:=p-from;v.y=0;var l:=v.length();v/=maxf(l,.01)
	for q in pillars():
		var w:Vector3=q.position-from;w.y=0;var a:=w.dot(v)
		if a>0. and a<l and absf(w.x*v.z-w.z*v.x)<.75:return q
	return null
func sweep(w:float,dur:float,o:={})->Haz:
	var q:=face_you();var a:=atan2(q.x,q.z)+PI*.75;var from:=here();pose("cast",w,dur,.4);var me:=self;return Haz.new({"k":"beam","w":w*kw,"dur":dur,"len":17.,"wid":1.5,"pos":from,"dir":Vector3(sin(a),0,cos(a)),"a0":a,"a1":a-TAU*1.05,"src":self,"info":miss({"kind":"beam"}),"sound":"beam","col":"ffb030","cover":func(p):return me.covered(p,from)!=null}.merged(o,true))
func m_beam()->void:
	G.ui.pop(self,"Hide behind a pillar!");var ww:=1.9 if star else 1.4;var bt:=3.4 if star else BEAM;sweep(ww,bt)
	if star:var h:=sweep(ww,bt);h.o.a0+=PI;h.o.a1=h.o.a0+TAU*1.05
	await wait((bt+.2)/kw+ww)
func close(r1:float,w:float)->void:
	w*=kw;var c:=center;var h:=Haz.new({"k":"out","w":w,"rad":9.5,"pos":c,"src":self,"info":miss({"kind":"close"}),"sound":"boom","shake":.14,"col":"ff6a20"});var t0:=clock
	while clock-t0<w and alive():
		var u:=(clock-t0)/w;h.o.rad=lerpf(9.5,r1,u)
		if star and slug=="emberweaver":h.o.pos=c+Vector3(sin(clock*.9)*3.5,0,cos(clock*.7)*3.)*u
		for m in h.meshes:Fx.setp(m,"a",Vector4(h.o.rad,0,0,0))
		await tock
	await wait(.3)
func m_closing()->void:pose("cast",1.4,3.);G.ui.pop(self,"The circle closes!");await close(2.6,4.6)
func m_beamclose()->void:
	G.ui.pop(self,"Hide, and stay inside!");pose("leap",.5,.2,.3);var p0:=position;var j0:=clock
	while clock-j0<.55 and alive():position=p0.lerp(center,smoothstep(0.,1.,(clock-j0)/.55));await tock
	position=center;if near_pillars().size()<2:_new_pillars()
	var from:=here();var me:=self;var bt:=3.4 if star else BEAM;sweep(1.4,bt);var used:=[];var t0:=clock
	close(7.4,(1.4*kw+bt-.2)/kw)
	while clock-t0<1.4*kw+bt+.15 and alive():
		if clock-t0>1.4*kw:var q:=covered(you(),from);if q and not used.has(q):used.append(q)
		await tock
	for q in used:
		pillars_used.append(q);G.fx.puff(q.position,20,Color("fff0d0"));G.audio.play("break");var p:Vector3=q.position;G.world.drop_prop(q);G.world.prop("pillarb",p.x,p.z)
func near_pillars()->Array:return pillars().filter(func(p):return p.position.distance_to(center)<7.)
func _new_pillars()->void:   ## four close to the middle, so that their shade lies inside the circle
	var n:="pillar%d"%int(G.world.j.area);pillars_used.clear()
	for q in G.world.props.duplicate():if is_instance_valid(q) and str(q.get_meta("n")) in["pillarb",n] and q.position.distance_to(center)<7.:G.world.drop_prop(q)
	for i in 4:
		var a:=i*PI/2.+PI/4.;var p:=center+Vector3(cos(a),0,sin(a))*4.9;if G.world.raw(p.x,p.z)<-.8:G.world.prop(n,p.x,p.z);G.fx.rise(p,16,Color("ffe9b0"),.6,2.4)
# --- the Starfall
func pull_()->float:return .5 if G.Powers.three(G.player,6) else 1.
func hole(at:Vector3,w:float)->void:
	var o:=G.fx.orb(Color("e080ff"),.9,true);mine.append(o);o.position=at+Vector3(0,1.,0);ring(at,4.4,w,{"grow":true,"col":"b45aff","spark":"e080ff","drag":true});G.audio.play("pull");var e:=clock+w*kw
	while clock<e and alive():
		var v:=at-you();var l:=v.length()
		if l<9. and l>.4 and G.player.dash_t<=0.:G.player.position=G.world.slide(G.player.position,Vector2(v.x,v.z)/l*lerpf(3.4,2.,l/9.)*pull_()*dts,.38)
		if randf()<dts*36.:var a:=randf()*TAU;G.fx.sp.append([at+Vector3(cos(a)*4.4,.8,sin(a)*4.4),Vector3(-cos(a),0,-sin(a))*6.,0.,.6,Color("e080ff"),2.,0.])
		await tock
	o.queue_free()
	if star:Haz.new({"k":"circ","w":.3,"rad":1.8,"pos":at,"src":self,"info":{},"stay":14.,"dps":G.player.maxhp*.05,"col":"5a2a9a"})
func m_blackstar()->void:
	pose("cast",1.);await wait(.4);await hole(you()+Vector3(randf_range(-1,1),0,randf_range(-1,1)),3.1 if star else 2.6)
	if hp<maxhp*.5:await hole(you(),2.9 if star else 2.4)
func m_shield()->void:
	pose("guard",.6,5.,.4);shield=maxhp*(.045 if slug=="himothy" else .07);shield0=shield;_bubble();G.ui.pop(self,"Break the shield!");G.audio.play("shield");var w:=6.;var tk:=clock+2.;var h:=ring(here(),30.,w,{"grow":true,"stick":true,"col":"ffd23e"});var e:=clock+w*kw
	while clock<e and alive():
		rig.param("flash",.2+.1*sin(clock*10.));rig.param("flash_col",Color("fff0a0"))
		if clock>tk:tk=clock+lerpf(.16,.6,clampf((e-clock)/4.,0.,1.));G.audio.play("tick",-6.)
		if shield<=0.:h.cancel();G.ui.pop(self,"Broken!");G.audio.play("break");G.fx.spark(position+Vector3(0,d.h*.5,0),40,Color("fff0a0"),6.,.8);stun=3.;st="hold";break
		await tock
	shield=0.;rig.param("flash",0.);rig.param("flash_col",Color.WHITE);await wait(.2)
func m_starhole()->void:
	m_shield();G.ui.toast("He pulls you in, and the blast will reach everywhere. Break the shield!");await wait(.6);var t0:=clock;var e:=clock+5.2*kw;var ar:=Haz.new({"k":"circ","w":5.2*kw,"rad":5.,"pos":here(),"src":self,"stick":true,"info":{},"col":"e080ff","drag":true})
	while clock<e and shield>0. and alive():
		var v:=here()-you();var l:=v.length()
		if l>rad+1.:   # far away nobody outruns it. Close by it is weaker, so a blade can stand its ground
			var full:float=G.player.walk_speed()*G.walk_x()*(1.25 if star else 1.1);var v_:=lerpf(1.4,full,smoothstep(4.5,7.,l))*pull_()*minf(1.,.25+(clock-t0)/1.5)*(.5 if G.player.dash_t>0. or G.player.has_meta("held") else 1.)
			G.player.position=G.world.slide(G.player.position,Vector2(v.x,v.z)/l*v_*dts,.38)
		if randf()<dts*30.:var a_:=randf()*TAU;var r_:=randf_range(6.,12.);var q_:=here()+Vector3(cos(a_)*r_,.1,sin(a_)*r_);G.fx.sp.append([q_,Vector3(-cos(a_)*7.,randf_range(1.,2.4),-sin(a_)*7.),0.,.9,Color("b0a898"),3.4,0.])   # grass and stones come along
		if l<rad+1.1:G.player.drain(G.player.maxhp*.03*dts)
		if randf()<dts*42.:var a:=randf()*TAU;G.fx.sp.append([here()+Vector3(cos(a)*6.,.8,sin(a)*6.),Vector3(-cos(a),0,-sin(a))*8.,0.,.6,Color("fff0a0"),2.,0.])
		await tock
	ar.cancel();await wait(.6)
var bubble:MeshInstance3D
func _bubble()->void:
	if is_instance_valid(bubble):bubble.queue_free()
	bubble=MeshInstance3D.new();var q:=SphereMesh.new();var r:=maxf(rad*1.25,float(d.h)*.58);q.radius=r;q.height=r*2.;bubble.mesh=q;var m:=ShaderMaterial.new();m.shader=load("res://shaders/bubble.gdshader");m.set_shader_parameter("col",Color("ffd860"));m.render_priority=5;bubble.material_override=m;bubble.cast_shadow=GeometryInstance3D.SHADOW_CASTING_SETTING_OFF;G.fx.add_child(bubble);mine.append(bubble)
# --- the third moves of Starless mode
## the ground dies under every step of the Starless Stag. It strides around you in wide arcs, and later the dead ground bursts into thorns
var rot:Rot;var rot_at:=Vector3.INF;var stride:=4.;var bloom:=9.
func _stag()->void:
	if rot==null:rot=Rot.new().setup(center,arena_r+3.);G.world.add_child(rot);rot_at=here()
	if rot_at.distance_to(here())>.45:
		var n:=int(rot_at.distance_to(here())/.45);for i in n:rot.stamp(rot_at.lerp(here(),(i+1.)/n),1.3)
		rot_at=here()
	third=.12;stride-=.12;bloom-=.12
	if stride<=0. and st=="chase" and not in_mech:
		stride=randf_range(5.,7.);cd=maxf(cd,1.6);var a0:=atan2(position.z-center.z,position.x-center.x);var sg:=1. if randf()<.5 else -1.;var e:=clock+1.5;var r:=clampf(position.distance_to(center),4.5,arena_r-2.);st="hold"
		while clock<e and alive() and not in_mech:
			a0+=sg*get_process_delta_time()*6.4/r;var v:=center+Vector3(cos(a0),0,sin(a0))*r-position;v.y=0;var l:=v.length();if l>.05:var q:=G.world.slide(position,Vector2(v.x,v.z)/l*minf(l,6.8*get_process_delta_time()),rad*.7);vel=(q-position)/maxf(get_process_delta_time(),.001);position=q;yaw=atan2(v.x,v.z)
			await tock
		if st=="hold" and not in_mech:st="chase"
	if hp<maxhp*.5 and bloom<=0. and rot and not in_mech:
		bloom=11.;rot.glow=1.4;G.ui.pop(self,"The dead ground stirs!");G.audio.play("bigwarn",-4.);await wait(1.2)
		if not alive() or rot==null:return
		G.audio.play("boom");var L:=[]
		for i in 26:
			var a:=randf()*TAU;var p:=center+Vector3(cos(a),0,sin(a))*sqrt(randf())*rot.R
			if rot.at(p):L.append(p)
		for p in L.slice(0,9):Haz.new({"k":"circ","w":.02,"rad":1.1,"pos":p,"src":self,"info":{"none":true},"look":["thorn","5a7a3a"]})
		if rot.at(you()):G.player.take(miss({"p":get_meta("miss")*.6}),you())
var eaten:=0
func _third(_dt:float)->void:
	if third>0. or in_mech and slug!="hollow-stag":return
	match slug:
		"hollow-stag":_stag()
		"gravelmane":
			third=14.;G.ui.pop(self,"Mountain Roar!");G.audio.play("roar");var dir:=face_you();var e:=clock+2.4;pose("roar",.6,1.8)
			while clock<e and alive():
				var hid:=false
				for q in G.world.props:if is_instance_valid(q) and str(q.get_meta("n")).begins_with("boulder") and q.position.distance_to(you())<1.9:hid=true
				for i in 3:var s_:=you()+Vector3(randf_range(-6,6),randf_range(.2,1.8),randf_range(-5,5));if G.fx.sp.size()<Fx.N:for k in 5:G.fx.sp.append([s_-dir*k*.16,dir*13.,0.,.35,Color("dfe8f0"),2.6-k*.4,0.])
				if not hid:G.player.position=G.world.slide(G.player.position,Vector2(dir.x,dir.z)*4.4*dts,.38)
				if G.world.raw(G.player.position.x,G.player.position.z)>-.5:G.player.drain(G.player.maxhp*.2*dts)
				await tock
		"skyrend":third=13.;Haz.new({"k":"ring","r0":4.2,"w":1.8,"rad":13.,"pos":here(),"src":self,"stick":true,"info":miss({"p":get_meta("miss")*.5}),"sound":"swing","shake":.1})
		"void-regent":
			third=9.
			for i in 3:Haz.new({"k":"circ","w":1.,"rad":2.,"pos":center+Vector3(randf_range(-8,8),0,randf_range(-6,6)),"src":self,"info":{},"stay":9.,"dps":G.player.maxhp*.05,"col":"5a2a9a"})
			if not G.set_off:G.set_off=true;hits_on=0;G.ui.pop(G.player,"Your set is silent")
		"solmarch":
			third=12.;var q:=face_you();var br:Array=G.world.props.filter(func(p):return is_instance_valid(p) and str(p.get_meta("n"))=="pillarb" and p.position.distance_to(center)<arena_r)
			for p in br:G.fx.rise(p.position,10,Color("fff0b0"),.5,2.);var v:Vector3=you()-p.position;v.y=0;lane(p.position,v.normalized(),1.4,{"wid":1.4})
			lane(here(),q.rotated(Vector3.UP,.5),1.2);lane(here(),q.rotated(Vector3.UP,-.5),1.2)
		"himothy":
			third=30.;var at=G.world.slide(center,Vector2(randf_range(-7,7),randf_range(-5,5)),1.);var s:MeshInstance3D=G.fx.model("fallstar",2.);mine.append(s);s.position=at;var e:=clock+6.;var ok:=[false];G.ui.pop(self,"It eats a star!");G.hitables.append({"node":s,"r":1.,"hit":func():ok[0]=true})
			while clock<e and alive() and not ok[0]:s.rotation.y+=dts*2.4;await tock
			G.hitables=G.hitables.filter(func(h):return h.node!=s);s.queue_free()
			if not ok[0]:eaten+=1;dmgv*=1.1;G.ui.toast("A star goes out. Himothy hits harder.")
			else:G.fx.rise(at,40,Color("fff0a0"),1.)
func _tick_extra(_dt:float)->void:
	if caught:   # a strand of silk from its claws to you, and it draws you in
		var P:=G.player
		if P.web<=0:caught=false
		else:
			var v:=here()-you();var l:=v.length();if l>rad+1.3:P.position=G.world.slide(P.position,Vector2(v.x,v.z)/l*reel*_dt,.38)
			var a:=position+Vector3(sin(yaw),0,cos(yaw))*rad*.7+Vector3(0,d.h*.42,0);var b:=P.position+Vector3(0,.8,0);var n:=int(a.distance_to(b)*7.)
			for i in n:var u:=float(i)/n;if G.fx.sp.size()<Fx.N:G.fx.sp.append([a.lerp(b,u)+Vector3(0,-.25*sin(u*PI)+.05*sin(u*30.+clock*40.),0),Vector3.ZERO,0.,.04,Color("e8f4ff") if i%3 else Color("a8d8ff"),2.2+P.web*.3,0.])
	if rot:rot.tick(_dt)
	if bubble:
		bubble.position=here()+Vector3(0,d.h*.45,0);var hurt:=1.-shield/maxf(shield0,1.);(bubble.material_override as ShaderMaterial).set_shader_parameter("hurt",hurt)
		if shield<=0.:bubble.queue_free();bubble=null
	if star and slug=="void-regent" and G.set_off and hits_on>=5:G.set_off=false
	if not fake_of:G.ui.fog=lerpf(G.ui.fog,fogv*(.7 if G.Powers.three(G.player,2) else 1.),minf(1.,_dt*2.4))
func take(v:float,from:Vector3,o:={})->float:
	if immune or st=="wait":return 0.
	if star and slug=="himothy" and not G.quest.night2.can_hurt() and not fake_of:
		G.ui.num(self,"0",Color("fff0a0"));G.fx.spark(position+Vector3(0,1.4,0),4,Color("fff0a0"),3.)
		if clock-float(get_meta("said",-9.))>5.:set_meta("said",clock);G.ui.pop(self,"Only a Starless weapon can hurt him!")
		return 0.
	if fake_of:
		if riposte:
			if clock-float(fake_of.get_meta("rip",-9.))>1.2:fake_of.set_meta("rip",clock);G.ui.pop(self,"Not me.");G.player.take(miss({"kind":"counter"}),position)   # one blow costs you once, not once for each copy it touched
			G.fx.spark(position+Vector3(0,1,0),14,Color("c8a0ff"),4.);fake_of.fakes.erase(self);_vanish.call_deferred();return 0.
		_vanish.call_deferred();fake_of.fakes.erase(self);G.ui.num(self,"?",Color("c8b8f0"));return 0.
	if riposte and glow_new:G.ui.num(self,"0",Color("c8b8f0"));return 0.
	if riposte:G.player.take(miss({"kind":"counter"}),position);G.ui.pop(self,"Riposte!");G.audio.play("clang");G.fx.spark(position+Vector3(0,1,0),14,Color("c8a0ff"),4.);riposte=false;rig.param("flash",0.);return 0.
	if star and slug=="fallen-titan" and shield>0. and Vector3(sin(yaw),0,cos(yaw)).dot((from-position).normalized())>-.1:G.ui.num(self,"0",Color("bfe8ff"));return 0.
	return super.take(v,from,o)
func beaten()->void:
	if st=="down":return
	while lamps.size()>0:_blow_out()
	for e in brood:if is_instance_valid(e) and e.alive():G.fx.puff(e.position,14,Color("e8f4ff"));e.st="down";G.enemies.erase(e);e.queue_free()
	brood.clear();fogv=0.;G.ui.fog=0.;G.ui.sight=0.;clean();unsplit();riposte=false;rig.param("flash",0.)
	for h in G.fx.haz:h.cancel()
	for s in G.fx.shots:s.gone=999.
	super.beaten();G.audio.boss(false);G.no_exit=false;G.arena=Vector3.INF;G.stage.shake=.2;G.ui.boss_bar(null);G.boss=null
## nothing it made stays behind, however it ends
func clean()->void:
	for n in mine:if is_instance_valid(n):n.queue_free()
	mine.clear();if caught:G.player.unwrap()
	caught=false
	if is_instance_valid(rot):rot.queue_free()
	rot=null
	if is_instance_valid(bubble):bubble.queue_free()
	bubble=null
func _exit_tree()->void:
	for n in mine:if is_instance_valid(n):n.queue_free()
	if caught and G.player:G.player.unwrap()
func _fade(dt:float)->void:
	if d.get("yield",false):rig.tick(dt);return
	super._fade(dt)
