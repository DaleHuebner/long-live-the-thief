class_name Player extends Node3D
const Powers:=preload("res://scripts/powers.gd")
## You: walking, dodging, blocking, fighting.
const STEP:=1.4
var rig:HeroRig
var hp:=1000.;var maxhp:=1000.;var rad:=.38
var vel:=Vector3.ZERO;var yaw:=0.;var aim:=Vector3(0,0,1)
var blocking:=false;var pw:={}   ## what the powers of your set remember, see powers.gd
var sick:={}   ## what a boss put on you: "poison" and "fire" hurt, "ice" slows. kind: [seconds, damage a second, until the next number]
var catch_t:=-9.;var shove_t:=-9.
var dash_n:=2;var dash_end:=-9.;var mud:=0.;var web:=0;var web_t:=0.;var dash_cd:=0.;var dash_t:=0.;var dash_len:=.36;var dash_dir:=Vector3.ZERO;var dash_far:=3.*STEP
var spec_cd:=0.;var helping:=0.;var since_d:=9.;var cloak:=false;var flask:=3;var drink:=0.
var atk:="";var atk_t:=0.;var atk_len:=1.;var atk_hit:=false;var combo:=0;var combo_t:=0.;var buf:=0.;var is_spec:=false;var spec_k:=""
var hold_t:=0.;var pull_src:Node3D;var pull_t:=0.;var pull_v:=0.;var held_safe:=0.;var knock:=Vector3.ZERO
var mods:={}
var haze:=false;var curse:=0;var marked:=0.
var hitback:=false;var quick:=0.;var nhit:=0;var follow:=false;var grudge:=0.;var timing:=0.;var hits25:=0;var got25:=0;var streak:=0;var streak_e:Node3D
var fight_shield:=0.;var fight_t:=99.;var once:={}
var ko:=false;var locked:=false;var carried:=false;var down_t:=0.
var fast_shot:=false
var aims:=false                         ## the mouse or the right stick says where to look
var auto:Vector3;var auto_on:=false      ## walked by a scene
var carry:Node3D
var ghost:=0.
var rolling:=0.;var tipsy:=0.   ## perks that wait for the next hit, or run for a while
func _init()->void:
	rig=HeroRig.new();add_child(rig)
func alive()->bool:return not ko
func can_be_seen()->bool:return not ko and not G.busy and ghost<=0.
func refresh(full:=false)->void:   ## after changing gear, level or perks
	mods=G.mods();var m:float=roundf(DB.health(G.lv())+mods.health);hp=m if full else clampf(hp/maxf(maxhp,1.)*m,1.,m);maxhp=m;tool="";job=null;_dress();rig.settle()
func _dress()->void:
	var w:Dictionary=G.weapon();var wear:Dictionary=G.S.wear;var gear:={}
	for s in["helm","chest","legs","gloves","boots","shield"]:
		if wear.has(s) and wear[s]:gear[s]=[wear[s].c,maxi(1,int(wear[s].t))]
	var wk:String=w.w
	if DB.wp(wk).th or w.has("boss"):gear.erase("shield")
	if wk=="gloves":gear["gloves"]=["glv",maxi(1,int(w.t))]
	var L:Dictionary=G.S.look.duplicate();L.cls=G.S.cls;L.gear=gear;L.cape=int(wear.cape.t) if wear.get("cape") else 0;L.weapon="" if wk=="sling0" or G.S.flags.has("stash") else wk;var wt:=maxi(1,int(w.t))
	if wk=="ak":L.weapon=Ak.model();wt=Ak.tier()
	elif wk in["scythe","crossbow","staff"]:wt=7 if w.has("boss") else 6
	if tool!="":L.weapon=tool;wt=maxi(1,G.tool_lv(tool))
	L.wtier=wt;L.hide_helm=G.S.opt.get("hide_helm",false);rig.dress(L)
# ---- the hatchet and the pickaxe
var job:Gatherable=null;var tool:="";var tool_t:=0.
func gather(n:Gatherable)->void:
	if ko or carry or dash_t>0. or atk!="" or not n.here:return
	var no:=G.tool_no("hatchet" if n.tree else "pickaxe",n.ar)
	if no!="":G.ui.toast(no);G.audio.play("no",-6.);return
	job=n;_tool("hatchet" if n.tree else "pickaxe");auto_on=false
func _tool(k:String)->void:
	tool_t=.7
	if k==tool:return
	tool=k;_dress()
func _work(dt:float,mv:Vector3)->void:
	if tool=="":return
	if job and (not is_instance_valid(job) or not job.here or mv.length()>.3 or dash_t>0. or G.busy):job=null
	if job:
		var q:=job.position-position;q.y=0;aim=q.normalized();tool_t=.7
		if atk=="":atk="chop" if job.tree else "mine";atk_len=.62 if job.tree else .74;atk_t=0.;atk_hit=false;is_spec=false;rig.play(atk,atk_len);set_meta("show",atk_len);G.audio.play("whoosh",-14.,randf_range(.8,.95))
	elif atk=="":
		tool_t-=dt
		if tool_t<=0.:_tool("")
func _ready()->void:pass
func warp(p:Vector3)->void:unwrap();position=p;vel=Vector3.ZERO;rig.settle();auto_on=false;pull_t=0.;hold_t=0.;dash_t=0.;knock=Vector3.ZERO;_show_all()
func _show_all()->void:   ## no dash leaves you unseen
	if veil>=0. and veil_k=="magic":rig.param("gone",0.)
	veil=-1.;veil_g=0.
func face(d:Vector3)->void:
	if d.length()>.01:yaw=atan2(d.x,d.z);aim=Vector3(d.x,0,d.z).normalized()
func tick(dt:float)->void:
	fight_t+=dt;combo_t-=dt;tipsy-=dt;buf-=dt;helping-=dt;since_d+=dt;spec_cd=maxf(0.,spec_cd-dt);quick-=dt;grudge-=dt;timing-=dt;marked-=dt;held_safe-=dt;ghost-=dt
	if dash_n<G.max_dash():
		dash_cd-=dt
		if dash_cd<=0.:dash_n+=1;dash_cd=G.dash_back()
	if ko:down_t+=dt;rig.want_kneel=true;rig.vel=Vector3.ZERO;rig.tick(dt);return
	var free:bool=not G.busy and not locked;var mv:=Vector3.ZERO;var I:=G.input
	Powers.tick(self,dt);_sick(dt)
	if free:mv=I.move();
	if web>0:mv=Vector3.ZERO;_web(dt,free)
	if auto_on:
		var q:=auto-position;q.y=0
		if q.length()<.12:auto_on=false
		else:mv=q.normalized()*minf(1.,q.length()*2.+.3)*.55
	if hold_t>0.:
		hold_t-=dt;mv=Vector3.ZERO
		if randf()<dt*14.:G.fx.spark(position+Vector3(randf_range(-.4,.4),randf()*1.2,.2),1,Color("e8f4ff"),.3,.4)
	var hurry:=1. if auto_on or G.busy else G.walk_x();var spd=walk_speed()*hurry
	if carry:spd*=.72
	if mud>0.:mud-=dt;spd*=.68
	var W:=G.weapon();var wd:Dictionary=DB.wp(W.w)
	if free:
		if not auto_on:_aim(I,dt)
		var th:bool=wd.th or W.has("boss")
		var was:=blocking;blocking=I.held("block") and not th and G.has_shield() and dash_t<=dash_len*.5 and not carry and web<=0 and hold_t<=0.   # up at once, and up for as long as you hold it
		if blocking:
			if atk!="" or job:atk="";job=null;rig.stop()
			buf=0.
			if not aims:   # toward whoever is close
				var e:=G.nearest(position,7.);if e:var q:=e.position-position;q.y=0;aim=q.normalized()
			if not was:G.audio.play("equip",-14.,1.3)
		if I.hit("dash"):_dash(mv)
		if I.held("attack") or I.hit("attack"):buf=.16
		if I.hit("special") and not blocking:_special()
		if I.hit("flask"):_flask()
		if tool!="" and (blocking or dash_t>0. or drink>0.):_tool("")
		if buf>0. and atk=="" and dash_t<=0. and drink<=0. and not blocking and not carry:_attack()
	else:blocking=false;aims=false
	rig.want_block=blocking;if blocking:spd*=.42
	if atk!="" and not (W.w in["knucks","sling0"]):spd*=.5
	if drink>0.:
		drink-=dt;if not G.has_perk("qsip"):mv*=.35
	# moving
	var goal=mv*spd;vel=vel.lerp(goal,1.-exp(-dt*(16. if mv.length()>.1 else 20.)));var stp:=vel*dt
	if pull_t>0.:
		pull_t-=dt
		if is_instance_valid(pull_src):var q:=pull_src.position-position;q.y=0;if q.length()>1.2:stp+=q.normalized()*pull_v*dt
	if knock.length()>.05:stp+=knock*dt;knock=knock.lerp(Vector3.ZERO,minf(1.,dt*8.))
	if dash_t>0.:
		dash_t-=dt;var u:=1.-dash_t/dash_len;stp=dash_dir*dash_far/dash_len*dt*(1.5-u if G.S.cls!="magic" else 6.*u*(1.-u))   # magic: the way is made while nobody sees you
		if dash_t<=0.:vel=dash_dir*spd*.6
	if not carried:position=G.world.slide(position,Vector2(stp.x,stp.z),rad)
	if dash_t<=0.:_room(dt)
	# facing
	if dash_t>0.:pass
	elif job and is_instance_valid(job):yaw=atan2(job.position.x-position.x,job.position.z-position.z)
	elif atk!="" or blocking or (aims and not auto_on):yaw=atan2(aim.x,aim.z)   # you look where you aim, and your legs go where you walk
	elif mv.length()>.1:yaw=atan2(mv.x,mv.z)
	_work(dt,mv)
	if atk!="":_run_attack(dt,W,wd)
	rig.yaw=yaw;rig.vel=(stp/maxf(dt,.0001) if dash_t<=0. else dash_dir*{"melee":5.,"ranged":5.,"magic":.1}[G.S.cls]) if (mv.length()>.05 or dash_t>0.) else vel
	if hurry>1. and dash_t<=0.:var n0:=rig.vel.length();var n1:=walk_speed()*1.15;if n0>n1:rig.vel*=(n1+(n0-n1)*.25)/n0   # long strides instead of legs that blur
	if twin>0.:
		twin-=dt
		if twin<=0. and Ak.on() and not ko and dash_t<=0.:Ak.fire(self,aim)
	_veil(dt);_shine(dt);rig.tick(dt)
	if fight_t>4. and hp<maxhp and not G.no_heal and not sick.has("poison"):hp=minf(maxhp,hp+maxhp/(30. if G.has_perk("catch") else 60.)*(1.+en("rest"))*dt)
	if carry and not is_instance_valid(carry):carry=null
	if carry:
		if rig.act!="free_carry":rig.play("free_carry",1.,true)
		carry.position=position+Vector3(sin(rig.shown_yaw),0,cos(rig.shown_yaw))*.46+Vector3(0,float(carry.get_meta("h",.70)),0);carry.rotation.y=rig.shown_yaw
	elif rig.act=="free_carry":rig.stop()
# ---- wrapped in silk: every press tears one layer
var wraps:=[]
func wrap(n:int)->void:
	unwrap();web=n;web_t=0.;atk="";rig.stop();vel=Vector3.ZERO;G.audio.play("web")
	for i in n:
		var mi:=MeshInstance3D.new();mi.mesh=Look._mesh("silk",Color("e8f4ff"));var m:=ShaderMaterial.new();m.shader=load("res://shaders/look.gdshader");m.set_shader_parameter("g",1.);mi.material_override=m;mi.cast_shadow=GeometryInstance3D.SHADOW_CASTING_SETTING_OFF;add_child(mi);mi.rotation.y=i*1.3;mi.position.y=.02+.05*i;mi.scale=Vector3(1.02,.55+i*.24,1.02);wraps.append(mi)
func unwrap()->void:
	web=0;for w in wraps:if is_instance_valid(w):w.queue_free()
	wraps.clear()
func _web(dt:float,free:bool)->void:
	web_t+=dt;for i in wraps.size():wraps[i].rotation.y+=dt*sin(web_t*9.+i)*.6
	if not free:return
	if web_t>.08 and (G.input.hit("attack") or G.input.hit("dash")) or web_t>.38 and G.input.held("attack"):
		web_t=0.
		for _k in (2 if Powers.three(self,3) else 1):
			web-=1;var w=wraps.pop_back() if not wraps.is_empty() else null;if is_instance_valid(w):w.queue_free()
		G.audio.play("cut",0.,1.+.08*wraps.size());G.fx.spark(position+Vector3(0,.8,0),12,Color("e8f4ff"),3.2);G.stage.shake=maxf(G.stage.shake,.03);buf=0.
		if web<=0:G.ui.pop(self,"Free!");ghost=maxf(ghost,.25)
		else:G.ui.pop(self,str(web))
func _room(dt:float)->void:   ## keep out of other bodies
	for n in G.npcs+G.enemies:
		if not is_instance_valid(n) or not n.visible:continue
		var m:=.62;if n is Enemy:
			if not n.alive() or n.st in["down","wait"]:continue
			m=.25+n.rad*.8
		elif n.follow==self:m=.5
		var q=position-n.position;q.y=0.;var l=q.length()
		if l<m:
			var u=q/l if l>.03 else Vector3(cos(n.position.z*9.),0,sin(n.position.x*9.));var g:=minf(m-l,dt*5.);position=G.world.slide(position,Vector2(u.x,u.z)*g,rad)
func _aim(I,dt:float)->void:
	var a:Vector3=I.aim(position);aims=a.length()>.1
	if aims:aim=a
	elif atk=="" and vel.length()>.4:aim=vel.normalized()
	# shots and swings bend a little toward the closest enemy
	if I.pad and G.S.opt.get("assist",true):
		var e:=G.nearest(position+aim*2.5,4.5)
		if e and a.length()<.1:var q:=e.position-position;q.y=0;if q.length()<9. and aim.angle_to(q)<1.1:aim=q.normalized()
func bend_aim(dir:Vector3,rng:float)->Vector3:
	if not G.S.opt.get("assist",true):return dir
	var b:=.20;var o:=dir
	for e in G.enemies:
		if e.alive():
			var q:Vector3=e.position-position;q.y=0;var l:=q.length()
			if l<rng+1. and l>.3:var a:=dir.angle_to(q);var w:float=e.rad/l;if a-w*.5<b:b=maxf(0.,a-w*.5);o=q.normalized()
	return o
func reach_to()->float:   ## how far ahead of you the crosshair stands
	var W:=G.weapon();return 7. if W.w=="ak" else clampf(float(DB.wp(W.w).r)*STEP*(1.+mods.get("reach",0.)),2.2,7.5)
func walk_speed()->float:
	var s=4.*STEP*(1.+mods.run*(1. if fight_t>4. else 0.))
	if fight_t>4. and mods.legs>0.:s*=1.1
	if sick.has("ice"):s*=.84 if Powers.three(self,2) else .70
	return s*(1.+(en("march") if fight_t>4. else en("wind_"))+(en("away") if since_d<2.4 else 0.))
func speed()->float:
	var W:=G.weapon();var v:float=DB.wp(W.w).v
	if W.has("boss"):v=1.15 if W.c=="melee" else 1.
	return v*(1.05 if quick>0. else 1.)*(1.+(.03 if G.has_perk("hands") else 0.)+en("nimble")+(.05 if Powers.rare(self,"loom-mother") else 0.))
func _attack()->void:
	if G.nearest(position,6.)==null:   # nobody to fight: a tree or a rock right in front is what you mean
		for t in G.things:
			if t.has("late") and t.on.call() and G.tool_no(t.need[0],t.need[1])=="" and Vector2(t.pos.x-position.x,t.pos.z-position.z).length()<float(t.r) and absf(aim.angle_to((t.pos-position)*Vector3(1,0,1)))<1.1:buf=0.;t.cb.call();return
	if job:buf=0.;return
	if tool!="":_tool("")
	var W:=G.weapon();var L:=Moves.combo("" if W.w=="sling0" else W.w if W.w!="ak" else Ak.model())
	if combo_t<=0.:combo=0
	atk=L[combo%L.size()];combo+=1;atk_len=1./speed();atk_t=0.;atk_hit=false;is_spec=false;buf=0.
	if fast_shot and W.w=="crossbow":atk_len*=.45;fast_shot=false
	combo_t=atk_len+.35;var show:=minf(atk_len,.95) if W.w!="ak" else .16;rig.play(atk,show);atk_len=maxf(atk_len,.1);set_meta("show",show);if W.w!="ak":G.audio.play("whoosh" if DB.wp(W.w).c=="melee" else "draw",-12.,randf_range(.9,1.1))
	var rng:float=float(DB.wp(W.w).r)*STEP;aim=bend_aim(aim,rng);yaw=atan2(aim.x,aim.z)
func _special()->void:
	if spec_cd>0. or atk!="" and is_spec or dash_t>0. or carry:return
	var W:=G.weapon();var wd:Dictionary=DB.wp(W.w)
	if G.skill(G.S.cls)<int(wd.sk) and not W.has("boss") and not G.S.flags.has("dream"):G.ui.toast("%s wakes at %s skill %d."%[wd.sp,DB.CNAME[G.S.cls],wd.sk]);return
	spec_cd=(6. if W.has("boss") else 8.)-(1. if G.has_perk("show") else 0.)-en("echo")
	if G.has_perk("encore") and randf()<.15:spec_cd=.8;G.ui.pop(self,"Encore!")
	if tool!="":job=null;_tool("")
	var sn:String=DB.BOSSW[W.c][2] if W.has("boss") else wd.sp;G.ui.special(self,sn);flare=1.
	if W.w=="dagger":slip_on()
	atk=Moves.special("" if W.w=="sling0" else W.w if W.w!="ak" else Ak.model());atk_len=.72;atk_t=0.;atk_hit=false;is_spec=true;spec_k=W.w if not W.has("boss") or int(W.boss)<1000 else "boss_"+G.S.cls;rig.play(atk,.72);set_meta("show",.72);G.audio.play("special",-4.);aim=bend_aim(aim,8.);yaw=atan2(aim.x,aim.z);G.fx.rise(position,18,sp_col(),.6,1.6);G.fx.slash(position,0.,1.25,360.,sp_col(),Color.WHITE,.42,W.has("boss"))
const AURA:={"melee":["5a78ff","ffe39a"],"ranged":["6fd0ff","ffe39a"],"magic":["9a86ff","ffe39a"]}   ## the light of the three boss weapons, no other weapon has it
var flare:=0.   ## 1 right after a special move starts, then it fades
func boss_weapon()->bool:return G.weapon().has("boss") and tool==""
func sp_col()->Color:return G.glow_color() if G.S.elem!="" or not boss_weapon() else Color(AURA[G.S.cls][0]).lightened(.2)
func _shine(dt:float)->void:
	flare=maxf(0.,flare-dt/(.55 if is_spec and atk!="" else .30));var B:=boss_weapon();var el:bool=G.S.elem!="" and tool=="" and rig.weapon!=""
	var c=null
	if el:c=Color.html(DB.ELEM[G.S.elem][2]);if B and G.S.elem2!="" and int(G.weapon().get("boss",0))>=1000:c=c.lerp(Color.html(DB.ELEM[G.S.elem2][2]),snappedf(.5+.5*sin(G.now*2.),.1))
	rig.shine(c,[Color(AURA[G.S.cls][0]),Color(AURA[G.S.cls][1])] if B else [],snappedf(sqrt(flare),.05));var T:=rig.trail
	var sp:=is_spec and atk!="";T.color=c if c!=null else Color(AURA[G.S.cls][0]) if B else Color("fff2c8") if not sp else sp_col();T.stars=1. if B else 0.;T.LIFE=(.13 if not B else .24)*(2. if sp else 1.)
	if rig.weapon=="" or G.busy:return
	if B and randf()<dt*11.:G.fx.spark(rig.along(randf()),1,[Color(AURA[G.S.cls][0]),Color(AURA[G.S.cls][1]),Color("fff6d8")][randi()%3],.35,.8,Vector3(0,.5,0),2.2,-.4)
	elif el and randf()<dt*2.5:G.fx.spark(rig.along(randf_range(.3,1.)),1,c,.25,.6,Vector3(0,.4,0),1.6,-.3)
	if flare>.05 and randf()<dt*60.*flare:G.fx.spark(rig.along(randf()),1,sp_col(),1.4,.4,Vector3.ZERO,2.4,0.)
var twin:=-1.   ## until the second shot of a forged dev weapon, halfway to the next first one
func _run_attack(dt:float,W:Dictionary,wd:Dictionary)->void:
	atk_t+=dt;var show:float=get_meta("show",atk_len)
	if not atk_hit and atk_t>=Moves.hit(atk)*show:
		atk_hit=true
		if atk in["chop","mine"]:
			if is_instance_valid(job) and job:job.hit()
		elif is_spec:_spec_hit(W,wd)
		else:_hit(W,wd)
	if atk_t>=atk_len:atk=""
func tip()->Vector3:return rig.hand_tip()
func _hit(W:Dictionary,wd:Dictionary)->void:
	if W.w=="ak":Ak.fire(self,aim);twin=atk_len*.5 if Ak.fast() else -1.;return
	var dir:=aim;var rng:float=float(wd.r)*STEP*(1.+mods.reach);var pm:=Powers.swing(self,W,wd,dir)
	if wd.c=="melee":
		G.audio.play("swing",-7.,randf_range(.92,1.08));if boss_weapon():G.fx.slash(position+dir*.3,atan2(dir.x,dir.z),rng+.9,float(wd.arc)*.9+30.,Color(AURA.melee[0]),Color(AURA.melee[1]).lightened(.5),.34,true,.8)
		var L:=_in_arc(dir,rng,float(wd.arc));var most:=2 if W.w in["sword","scythe"] else 1
		for e in L.slice(0,most):strike(e,1.)
		G.hit_things(position,dir,rng,float(wd.arc));return
	G.audio.play("shot" if wd.c=="ranged" else "cast",-7.,randf_range(.92,1.08));_shoot(W,wd,dir,pm)
const SHOT:={"sling0":{"prop":"p_nugget","spd":15.,"sz":.22,"spin":12.},"blowgun":{"prop":"p_dart","spd":18.,"sz":.18},"slingshot":{"prop":"p_stone","spd":15.,"sz":.22,"spin":12.},"bow":{"prop":"p_arrow","spd":19.,"sz":.22},"crossbow":{"prop":"p_bolt","spd":21.,"sz":.24},"wand":{"spd":11.,"sz":.26,"home":true},"gloves":{"spd":13.,"sz":.24},"tome":{"spd":11.,"sz":.32,"area":1.5,"home":true,"turn":1.1},"staff":{"spd":14.,"sz":.30,"pierce":1}}
func _shoot(W:Dictionary,wd:Dictionary,dir:Vector3,m:float,o:={})->Dictionary:
	var s:Dictionary=SHOT[W.w].duplicate();s.pos=position+Vector3(0,.95,0)+dir*.55;s.dir=dir;s.life=6.*STEP*(1.+mods.reach);s.col=G.glow_hex();s.shape=int(Fx.MINE.get(W.w,0));s.merge(o,true);var from:=position
	if W.has("boss"):s.prop="";s.shape=Fx.MINE["boss_"+wd.c];s.stars=true;s.col=AURA[wd.c][1 if wd.c=="ranged" else 0];s.sz=maxf(s.sz,.34)*(1. if not o.has("spec") else 1.25)
	elif o.has("spec") and s.get("prop","")=="":s.sz=float(s.sz)*1.35
	if o.has("spec") and G.now-burst_t>.1:burst_t=G.now;G.fx.slash(position,atan2(dir.x,dir.z),2.1,120.,sp_col(),Color.WHITE,.30,W.has("boss"),.8)
	if s.get("area",0.)>0.:s.end=func(q):
		G.fx.puff(q.p*Vector3(1,0,1),10,q.c)
		for e in G.enemies:if e.alive() and not q.hit.has(e) and Vector2(e.position.x-q.p.x,e.position.z-q.p.z).length()<float(q.area)+e.rad*.6:strike(e,m,{"from":from})
	s.done=func(e,q):strike(e,m*(1.1 if W.w=="bow" and from.distance_to(e.position)>=4.*STEP else 1.),{"from":from}.merged(o))
	return G.fx.shoot(s)
func _in_arc(dir:Vector3,rng:float,ang:float)->Array:
	var L:=[]
	for e in G.enemies:
		if e.alive():
			var q:Vector3=e.position-position;q.y=0;var l:=q.length()
			if l-e.rad<=rng and (l<e.rad+.35 or absf(dir.signed_angle_to(q,Vector3.UP))<deg_to_rad(ang)*.5+e.rad*.6/maxf(l,.5)):L.append([l-e.rad*.5+absf(dir.angle_to(q))*1.2,e])
	L.sort_custom(func(a,b):return a[0]<b[0]);return L.map(func(x):return x[1])
func around(r:float)->Array:return G.enemies.filter(func(e):return e.alive() and Vector2(e.position.x-position.x,e.position.z-position.z).length()<r+e.rad)
## all the rules of your damage in one place
func en(k:String)->float:return mods.en.get(k,0.) if mods.has("en") else 0.   ## how much of an enchantment you wear
func strike(e:Enemy,m:float,o:={})->float:
	if not is_instance_valid(e) or not e.alive():return 0.
	var W:=G.weapon();var wd:Dictionary=DB.wp(W.w);var spec:bool=o.get("spec",false);var bossy:=e.d.has("mech");var from:Vector3=o.get("from",position);fight();var extra:bool=o.get("extra",false)
	var def:float=DB.BDEF[int(e.d.a)] if bossy else e.df[DB.tri(e.d.c,wd.c)]
	if bossy and e.has_meta("def"):def=e.get_meta("def")
	var v:=DB.dmg(DB.idmg(W),def)*m;var ex:=0.;if not extra:nhit+=1;hits25+=1
	if W.w=="dagger" and Vector3(sin(e.yaw),0,cos(e.yaw)).dot((from-e.position).normalized())<-.2:v*=1.1
	v*=Powers.strike(self,e,o)
	if (wd.th or W.has("boss")) and G.full_set()==G.S.cls and not G.set_off:v*=1.05   # a full set makes up for the missing shield
	# small extras, together at most 10%
	ex+=en("bite")
	var one:=0.   # what makes a single hit stronger counts on its own
	if e.hp>=e.maxhp and G.has_perk("first"):one+=.20
	if e.hp<e.maxhp*.25 and G.has_perk("last"):one+=.10
	if e.hp>e.maxhp*.75:one+=en("start")
	if e.hp<e.maxhp*.25:one+=en("close")
	if hits25%10==0 and not extra:one+=en("charm");if en("chill")>0.:e.slow=maxf(e.slow,en("chill"))
	if spec:one+=en("showy")
	if e.d.has("mech") or e.d.u:ex+=en("game")
	if hp<maxhp*.5:ex+=en("brave")
	if helping>0.:ex+=en("grit")
	if cloak:cloak=false;one+=en("cloak")
	if rolling>0.:rolling=0.;one+=.12
	if tipsy>0.:ex+=.08
	if G.has_perk("crowd") and around(6.).size()>=2:ex+=.05
	if grudge>0.:ex+=.05
	if follow and not spec:follow=false;if G.has_perk("follow"):one+=.30
	if timing>0.:ex+=.08
	if G.has_perk("finale") and e.d.has("mech"):ex+=.05
	if mods.parts.has("horn") and e.hits_on==0:one+=.20
	if mods.parts.has("fang") and hp<maxhp*.5:ex+=.10
	if mods.parts.has("scale"):
		if streak_e==e:streak=mini(streak+1,5)
		else:streak=0;streak_e=e
		ex+=.01*streak
	v*=G.boost
	v*=1.+minf(ex,.10)+minf(one,.40)
	if mods.parts.has("tooth") and hits25%25==0 and not extra:v*=2.
	if haze:haze=false;v*=.75
	if curse>0:curse-=1;v*=.70;if curse==0:G.ui.pop(self,"The curse breaks.")
	if spec:
		follow=true
		if G.has_perk("slow"):e.slow=maxf(e.slow,3.)
		if G.has_perk("after") and G.now-after_t>1.:after_t=G.now;heal(maxhp*.012,false)
	var dealt:=e.take(v,from,{"push":o.get("push",.12 if not spec else .5),"quiet":W.w=="blowgun","strong":spec,"col":Color("ffe9a0") if spec else Color.WHITE,"fire":(G.S.elem=="fire" or G.S.elem2=="fire" and int(W.get("boss",0))>=1000)})
	if dealt<=0. and e.shield<=0.:return dealt
	G.audio.play("hit",-5.,randf_range(.9,1.12));G.stage.shake=maxf(G.stage.shake,.018 if not spec else .05);G.fx.spark(e.position+Vector3(0,minf(e.d.h*.5,1.4),0)+(from-e.position).normalized()*e.rad*.6,5,G.glow_color(),3.)
	if mods.parts.has("leech"):heal(dealt*.02,false)
	if W.w=="slingshot" and nhit%4==0:e.interrupt()
	if W.w=="gloves":dash_cd-=.12
	# element
	if G.S.elem!="" and e.alive():
		if not extra:G.element(e,DB.dmg(DB.idmg(W),def)*.1*(m if spec else minf(1.,m))*(1.+en("quick"))*(.5 if bossy else 1.))
	Powers.after(self,e,m,o)
	return dealt
func _spec_hit(W:Dictionary,wd:Dictionary)->void:
	var M:=2.*float(wd.v);_sweep(W);Powers.special(self,aim)
	if W.has("boss"):M=2.
	var o:={"spec":true};var dir:=aim;G.stage.shake=.04
	match spec_k:
		"ak":Ak.nuke()
		"knucks":
			for i in 2:get_tree().create_timer(i*.14,false).timeout.connect(func():for e in _in_arc(aim,2.6,90).slice(0,2):strike(e,M*.5,{"spec":true,"push":1.1}))
		"dagger":
			var seen:bool=once.get("seen",false);var L:=_in_arc(dir,6.,60);var to:=position+dir*3.4
			if L.size()>0:
				var e:Enemy=L[0];to=e.position+(e.position-position).normalized()*(e.rad+1.);
				strike(e,M,{"spec":true,"from":e.position+(e.position-position).normalized()})
			G.fx.puff(position,8,Color("e8dcc0"));position=G.world.slide(position,Vector2(to.x-position.x,to.z-position.z),rad);slip_end(seen)
			if L.size()>0:face(L[0].position-position)
		"sword":for e in around(2.9):strike(e,M*.8,o)
		"scythe":
			for e in around(4.6):if not e.d.has("mech"):var q:Vector3=position-e.position;e.position=G.world.slide(e.position,Vector2(q.x,q.z)*.5,e.rad)
			for e in around(3.6):strike(e,M*.8,o)
		"boss_melee":
			G.stage.shake=.18;G.audio.play("boom");G.fx.puff(position+dir*2.,24,Color("fff0c0"))
			for e in _in_arc(dir,4.6,120):strike(e,M,o);if not e.d.has("mech"):e.stun=1.2
		"sling0":for i in 5:_shoot(W,wd,dir.rotated(Vector3.UP,deg_to_rad(-26+13*i)),M/3.,o)
		"blowgun":_shoot(W,wd,dir,M*.5,{"spec":true,"col":"c9d8ff"}).done=func(e,q):
			strike(e,M*.5,o)
			if e.alive() and not e.d.u:e.asleep=3.;G.ui.pop(e,"Zzz")
		"slingshot":_shoot(W,wd,dir,M,{"spec":true,"prop":"p_rock","sz":.5}).done=func(e,q):
			strike(e,M,{"spec":true,"push":1.4})
			if e.alive():e.interrupt(true);if not e.d.has("mech"):e.stun=.9
		"bow":_shoot(W,wd,dir,M*.75,{"spec":true,"pierce":9,"spd":26.,"sz":.4,"life":14.})
		"crossbow":
			var L:=G.enemies.filter(func(e):return e.alive());L.sort_custom(func(a,b):return a.position.distance_to(position)<b.position.distance_to(position));L=L.slice(0,3)
			for i in 3:
				var t:Vector3=dir.rotated(Vector3.UP,(i-1)*.25)
				if L.size()>0:t=L[i%L.size()].position-position;t.y=0;t=t.normalized()
				_shoot(W,wd,t,M/float(3 if L.size()<2 else 2 if L.size()<3 else 1.4),{"spec":true,"home":true})
		"boss_ranged":_shoot(W,wd,dir,M,{"spec":true,"home":true,"turn":14.,"life":40.,"spd":24.,"sz":.5,"pierce":0})
		"wand":for i in 5:_shoot(W,wd,dir.rotated(Vector3.UP,deg_to_rad(-60+30*i)),M/5.,{"spec":true,"home":true,"life":14.,"spd":9.})
		"gloves":
			G.fx.rise(position+dir*1.6,24,G.glow_color(),1.,1.4)
			for e in _in_arc(dir,4.4,110):strike(e,M*.8,{"spec":true,"push":2.2})
		"tome":
			var q:=position+dir*4.;var e0:=G.nearest(q,4.)
			if e0:q=e0.position
			Haz.new({"k":"circ","w":.25,"rad":2.6,"pos":q,"info":{},"col":"ffd890","land":func():
				for e in G.enemies:if e.alive() and Vector2(e.position.x-q.x,e.position.z-q.z).length()<2.6+e.rad:strike(e,M*.85,o);if not e.d.has("mech"):e.stun=.7})
		"staff":
			G.fx.puff(position,30,G.glow_color())
			for e in around(4.6):strike(e,M*.8,{"spec":true,"push":2.8})
		"boss_magic":
			G.fx.rise(position,60,Color("e0d0ff"),4.,1.5)
			for e in around(7.):strike(e,M*.8,o);if not e.d.has("mech") and not e.d.u:e.stun=2.
const SWEEP:={"knucks":[2.8,110.],"dagger":[2.4,150.],"sword":[3.3,360.],"scythe":[4.7,360.],"boss_melee":[5.2,150.],"gloves":[4.7,130.],"staff":[4.9,360.],"boss_magic":[7.4,360.],"tome":[2.,360.]}
func _sweep(W:Dictionary)->void:   ## how far the special reaches, drawn in light
	if not SWEEP.has(spec_k):return
	var q:Array=SWEEP[spec_k];var B:=W.has("boss");G.fx.slash(position,atan2(aim.x,aim.z),q[0],q[1],sp_col(),Color.WHITE if not B else Color(AURA[G.S.cls][1]).lightened(.4),.5 if not B else .7,B,.35)
	if B:G.fx.slash(position,atan2(aim.x,aim.z),float(q[0])*.66,q[1],Color(AURA[G.S.cls][1]),Color.WHITE,.55,true,.5)
	for i in 14:var a:=randf_range(-.5,.5)*deg_to_rad(q[1]);var d:=aim.rotated(Vector3.UP,a);G.fx.spark(position+d*float(q[0])*randf_range(.4,.9)+Vector3(0,.5,0),1,sp_col(),1.6,.6,d*2.,2.6,1.)
## the special of the dagger is a dodge as well: nothing touches you from the press until a moment after you land
func slip_on()->void:ghost=maxf(ghost,.72*Moves.hit(Moves.special("dagger"))+.35);once["seen"]=false;since_d=0.
func slip_end(seen:bool)->void:   ## seen: this one has already been counted
	ghost=maxf(ghost,.3);once["seen"]=seen;since_d=0.;cloak=en("cloak")>0.
	if G.has_perk("rolling"):rolling=1.
func _dash(mv:Vector3)->void:
	if web>0 or dash_n<=0 or dash_t>0. or hold_t>0. or drink>.5:return
	if G.has_perk("rolling"):rolling=1.
	dash_n-=1;dash_end=G.now+.5;if dash_n==0:G.S.flags.erase("dash_new")
	if dash_cd<=0. or dash_n==G.max_dash()-1:dash_cd=G.dash_back()
	atk="";rig.stop();dash_dir=mv.normalized() if mv.length()>.1 else Vector3(sin(yaw),0,cos(yaw));since_d=0.;cloak=en("cloak")>0.;dash_far=3.*STEP*(1.+en("slip"))*(maxf(1.,G.walk_x()*.6) if fight_t>4. else 1.);yaw=atan2(dash_dir.x,dash_dir.z);var c:String=G.S.cls;dash_len=.38 if c=="melee" else .38 if c=="ranged" else .26;dash_t=dash_len;dash_end=G.now+dash_len;rig.dash({"melee":"roll","ranged":"roll","magic":"blink"}[c],dash_len*(1.22 if c!="magic" else 1.));G.audio.play({"melee":"roll","ranged":"puff","magic":"blink"}[c],-6.);fast_shot=true;once["seen"]=false
	if sick.has("fire"):sick.erase("fire");G.ui.pop(self,"Put out!");G.fx.puff(position,8,Color("c8c0b8"))
	Powers.dash(self)
	if c=="melee":G.fx.puff(position,5,Color("e8dcc0"))
	else:
		veil=0.;veil_k=c;veil_n=0
		if c=="ranged":Smoke.of(G.fx).cloud(position,20,.95,.62,.85,dash_dir*1.5)
		else:_helix(false)
## what is seen of a dash: magic melts into light and comes together again further on, ranged rolls inside a cloud of smoke that travels along
var veil:=-1.;var veil_k:="";var veil_n:=0;var veil_g:=0.
func _helix(arrive:bool)->void:   ## the winding sparks of travel by light, all at once
	var c:Color=G.glow_color().lerp(Color("ffe9a0"),.45);G.fx.wave_ring(position,c,1.5)
	for i in 66:
		var u:=i/66.;var a:=u*TAU*1.3+(i%3)*TAU/3.;var o:=Vector3(cos(a),0,sin(a))
		G.fx.spark(position+o*(.62-.2*u)+Vector3(0,.1+u*2.,0),1,c if i%3 else G.glow_color(),.2,.46,Vector3(-o.z,0,o.x)*2.4+Vector3(0,1.8 if not arrive else -1.2,0),4.6,-.6)
func _veil(dt:float)->void:
	if veil<0.:return
	veil+=dt
	if veil_k=="ranged":
		while veil_n<8 and veil>veil_n*dash_len/8.:veil_n+=1;Smoke.of(G.fx).wrap(position,dash_dir,dash_far/dash_len)
		if veil>=dash_len:veil=-1.;Smoke.of(G.fx).cloud(position-dash_dir*.2+Vector3(0,0,-.25),10,1.,.50,.6,dash_dir*1.5)
		return
	var back:=dash_len-.05;var T:=.17
	if veil<back:
		veil_g=maxf(veil_g,minf(1.,veil/.10))
		var c:Color=G.glow_color();for i in 7:G.fx.spark(position+dash_dir*randf_range(-.35,.35)+Vector3(0,.35+i*.2,0),1,c.lerp(Color("ffe9a0"),.4) if i%2 else c,.25,.34,-dash_dir*1.2,4.4,0.)
	else:
		if veil_n==0:veil_n=1;_helix(true)
		veil_g=clampf(1.-(veil-back)/T,0.,1.)
		if veil_g<=0.:veil=-1.
	rig.param("gone",veil_g)
func _flask()->void:
	if flask<=0 or drink>0. or hp>=maxhp:return
	if sick.has("poison"):G.ui.pop(self,"Not while poisoned");G.audio.play("no",-8.);return
	flask-=1;drink=.7*(1.-en("steady"));helping=5.+drink
	if G.has_perk("booze"):tipsy=6.
	rig.play("free_drink",drink);atk="";G.audio.play("drink");heal(maxhp*G.sip()*(1.+en("kind")))
func heal(v:float,show:=true)->void:
	if ko or sick.has("poison"):return
	hp=minf(maxhp,hp+v)
	if show:G.ui.num(self,"+%d"%int(v),Color("9af09a"));G.fx.rise(position,14,Color("a8f8a8"),.5,1.6)
func fight()->void:
	if fight_t>4.:
		once={};fight_shield=maxhp*.05 if mods.parts.has("bark") else 0.
	fight_t=0.
func defense(c:String)->float:return G.defense()[c]
func pull(src:Node3D,t:float,v:float)->void:
	if held_safe>0.:return
	pull_src=src;pull_t=t-(1. if G.has_perk("slippery") else 0.)-en("loose");pull_v=v;held_safe=t+5.
func hold(t:float)->void:
	if held_safe>0. or ghost>0.:return
	if Powers.three(self,1):t*=.75
	hold_t=maxf(.3,t-(1. if G.has_perk("slippery") else 0.)-en("loose"));held_safe=hold_t+5.;vel=Vector3.ZERO;atk="";rig.stop()
## poison and fire of a boss: seconds, and how much of your health it takes in all. Ice only slows
func afflict(k:String,t:float,share:=0.)->void:
	if ko or G.busy or ghost>0. or dash_t>dash_len*.5:return
	if k=="poison" and Powers.three(self,1):t*=.75
	var old:Array=sick.get(k,[0.,0.,0.]);if old[0]<=0.:G.ui.pop(self,{"poison":"Poisoned","fire":"On fire! Dodge to put it out","ice":"Slowed by ice"}[k])
	sick[k]=[maxf(old[0],t),maxhp*share/maxf(t,.1),old[2]]
func _sick(dt:float)->void:
	for k in sick.keys():
		var q:Array=sick[k];q[0]-=dt
		if q[0]<=0. or ko:sick.erase(k);continue
		if randf()<dt*(16. if k=="fire" else 8.):G.fx.rise(position+Vector3(randf_range(-.3,.3),randf()*1.1,.15),1,{"poison":Color("9ade6a"),"fire":Color("ff9a3c"),"ice":Color("bfeaff")}[k],.1,.7)
		if float(q[1])>0. and not G.busy:
			q[2]+=dt;if q[2]>=.5:q[2]-=.5;var v:float=q[1]*.5;hp-=v;fight();G.ui.num(self,"-%d"%maxi(1,int(v)),Color("9ade6a") if k=="poison" else Color("ffa050"),true);if hp<=0.:_down();return
func block_part()->float:   ## how much a block takes off
	return minf(.85,1.-(.40-en("brace")-(.05 if G.has_perk("grip") else 0.)-(.10 if Powers.rare(self,"captain-nullblade") else 0.))*(1.-en("walls")))
func drain(v:float)->void:   ## slow loss that ignores everything
	if ko or G.busy:return
	hp-=v;fight();if hp<=0.:_down()
func direct(v:float,_src)->void:if not ko:hp=maxf(1.,hp-v)
## something hits you. info: d attack value, c class, m times, p share of health, big, fx. returns "hit", "block", "dodge" or ""
var miss_t:=-9.;var burst_t:=-9.;var after_t:=-9.
func take(i:Dictionary,from:Vector3)->String:
	if ko or G.busy or i.is_empty() or i.get("none",false) or G.god:return ""
	if ghost>0. or (dash_t>dash_len*.5) or i.get("wave",false) and G.now<dash_end+.1:   # a wave runs under you for the whole of the dodge
		if not once.get("seen",false):
			once["seen"]=true;G.audio.play("dodge",-6.);G.ui.pop(self,"Dodge!")
			if G.has_perk("timing"):timing=5.
			if Powers.on(self,"ranged",1):quick=4.
			G.stat("dodge")
		return "dodge"
	if i.get("miss",false):   # one big move costs you once, also when two halves of it touch you together
		if G.now-miss_t<.7:return ""
		miss_t=G.now
	fight();got25+=1
	if tool!="":job=null;atk="";rig.stop();_tool("")
	if mods.parts.has("blink") and got25%25==0:G.ui.num(self,"miss",Color("d8c8ff"));return "dodge"
	var v:float;var df:=defense(i.c);var big:bool=i.get("big",false);var miss:bool=i.get("miss",false);var p:float=i.get("p",0.);var m:float=i.get("m",1.)
	if miss:v=maxhp*p
	elif p>0.:v=maxhp*p*(1.-df/20.*.01)
	elif i.get("boss",false) or i.get("mini",false):v=DB.dmg(i.d,G.defense().medium)*m
	else:v=DB.dmg(i.d,df)*m
	if not miss and p<=0.:v*=G.behind(DB.tier(i.src.lv) if is_instance_valid(i.get("src")) and i.src is Boss and i.src.star else int(i.src.d.a) if is_instance_valid(i.get("src")) and i.src is Enemy else int(G.world.j.area))   # armor from an earlier area lets more through
	var gd:=Powers.guard(self,i,big or miss)
	if gd<0.:return "block"
	v*=gd
	if marked>0. and i.get("fx","")=="":pass
	if G.has_perk("prickly") and is_instance_valid(i.get("src")) and i.src is Enemy and i.src.alive() and i.src.position.distance_to(position)<i.src.rad+2.2:i.src.loose(DB.dmg(DB.idmg(G.weapon()),i.src.df[DB.tri(i.src.d.c,G.S.cls)] if not i.src.d.has("mech") else DB.BDEF[int(i.src.d.a)])*.25);G.fx.spark(i.src.position+Vector3(0,1,0),5,Color("c8f0a0"),3.)
	var less:=0.
	if is_instance_valid(G.boss) and (i.get("boss",false) or i.get("mini",false)):v*=1.-.1*G.boss.fell()
	if i.get("mini",false) and G.has_perk("yourself"):less+=.08
	if big and not once.get("shrug",false) and G.has_perk("shrug"):once["shrug"]=true;less+=.25
	if hp<maxhp*.5 and G.has_perk("stand"):less+=.08
	if big:less+=en("coat")
	if hp<maxhp*.5:less+=en("pinky")
	if since_d<2.4:less+=en("cover")
	if not miss:v*=1.-minf(less,.25)
	var dir:=position-from;dir.y=0;dir=dir.normalized() if dir.length()>.01 else -Vector3(sin(yaw),0,cos(yaw))
	if blocking and Vector3(sin(yaw),0,cos(yaw)).dot(-dir)>.35:   # every hit from the front, for as long as the shield is up
		var cut_:=v*block_part();v-=cut_;Powers.block(self,cut_)
		if en("catch")>0. and G.now-catch_t>3.:catch_t=G.now;heal(maxhp*en("catch"),false)
		if en("shove")>0. and G.now-shove_t>3. and is_instance_valid(i.get("src")) and i.src is Enemy and i.src.alive():shove_t=G.now;i.src.slow=maxf(i.src.slow,en("shove"));if not i.src.d.has("mech") and not i.src.d.u:i.src.position=G.world.slide(i.src.position,Vector2(-dir.x,-dir.z)*.9,i.src.rad)
		rig.guard_hit();G.audio.play("block");G.fx.spark(position+Vector3(sin(yaw),1.,cos(yaw))*.6,14,Color("ffe8b0"),4.);G.ui.pop(self,"Block!");knock+=dir*(1.4 if not big else 3.);_lose(v,i);return "block"
	grudge=5. if G.has_perk("grudge") else 0.
	rig.hit(dir*(1.6 if big else 1.));G.flash(self,.12);G.audio.play("hurt" if not big else "hurtbig",-3.);G.stage.shake=maxf(G.stage.shake,.05 if not big else .16);G.fx.spark(position+Vector3(0,1,0),8,Color("ff9080"),3.)
	if big:knock+=dir*9.*(1.-en("firm"));atk="";rig.stop()
	match i.get("fx",""):
		"haze":if randf()>=en("clear"):haze=true;G.ui.pop(self,"Hazy")
		"curse":if randf()>=en("clear"):curse=3;G.ui.pop(self,"Cursed: land 3 hits")
		"mark":marked=6.;G.ui.pop(self,"Marked!")
		"hold":hold(float(i.holdt));G.ui.pop(self,"Stuck!")
	if i.get("pin",0.)>0.:hold(i.pin)
	if not i.get("ill",[]).is_empty():afflict(i.ill[0],i.ill[1],i.ill[2])
	if en("thorny")>0. and is_instance_valid(i.get("src")) and i.src is Enemy and i.src.alive():i.src.loose(v*en("thorny"))
	if mods.parts.has("quill") and is_instance_valid(i.get("src")) and i.src is Enemy:i.src.loose(v*.05)
	if is_instance_valid(i.get("src")) and i.src is Enemy and i.src.d.has("drain"):i.src.heal(v*float(i.src.d.drain))
	_lose(v,i);return "hit"
func _lose(v:float,_i:Dictionary)->void:
	if G.has_meta("hits"):print("HIT %4d by %s %s %s boss %s"%[v,_i.src.slug if is_instance_valid(_i.get("src")) and _i.src is Enemy else "?",_i.src.atk.get("k","") if is_instance_valid(_i.get("src")) and _i.src is Enemy else "","MISSED BIG MOVE" if _i.get("miss",false) else "",str(int(G.boss.hp)) if G.boss else "-"])
	if fight_shield>0.:var s:=minf(v,fight_shield);fight_shield-=s;v-=s
	hp-=v;G.ui.num(self,"-%d"%int(round(v)),Color("ff8070"));G.ui.hurt(v/maxhp);G.stat("hurt",v);G.quest.parcel_hit()
	if hp<maxhp*.25 and hp>0. and mods.parts.has("feather") and not once.get("feather",false):once["feather"]=true;heal(maxhp*.10)
	if hp<maxhp*.25 and hp>0. and en("back")>0. and not once.get("back",false):once["back"]=true;heal(maxhp*en("back"))
	if hp<=0.:
		if en("wind")>0. and not once.get("wind",false):once["wind"]=true;hp=maxhp*en("wind");G.ui.pop(self,"Second Wind!");G.fx.rise(position,30,Color("fff0c0"),.6);return
		if G.has_perk("feet") and not G.S.flags.has("feet_used"):   # once between two rests
			G.S.flags["feet_used"]=true;hp=maxhp*.15;ghost=1.5;G.ui.pop(self,"Back on your feet!");G.fx.rise(position,40,Color("fff0c0"),.7,2.);G.audio.play("heal");return
		_down()
func _down()->void:
	hp=0.;ko=true;down_t=0.;atk="";rig.stop();blocking=false;drop();G.audio.play("ko");G.player_down()
func revive(share:=1.)->void:sick.clear();pw.clear();unwrap();mud=0.;ko=false;rig.want_kneel=false;hp=maxhp*share;hold_t=0.;pull_t=0.;haze=false;curse=0;marked=0.;spec_cd=0.;dash_n=G.max_dash();fight_t=99.;ghost=1.
func drop()->Node3D:
	var c:=carry;carry=null;if c:c.position=Vector3(position.x+sin(yaw)*.6,0,position.z+cos(yaw)*.6)
	return c
