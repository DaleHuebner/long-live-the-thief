class_name Ally extends RefCounted
## A friend who fights next to you, with their own weapon. They can be knocked down. Remy gets one of them up every 15 seconds.
const KIT:={"captain":["captain-nullblade","melee",70.,"slam"],"nodd":["nodd","melee",38.,""],"button":["button","melee",80.,"slam"],"corvin":["corvin","shot",46.,"p_spark"],"claire":["miner","shot",40.,"p_rock"],"seymour":["lookout","shot",44.,"p_star"],"phil":["glassmaker","shot",34.,"p_spark"],"wren":["wren","heal",0.,""],"remy":["remy","remy",0.,""],"maren":["maren","ward",0.,""],"vk1":["voidsteel-knight","melee",60.,"slam"]}
var id:String;var n:Npc;var w:Ward;var role:String;var dmg:float;var pose_:String;var cd:=1.;var down:=false;var t:=0.;var home:Vector3;var a0:float
static func make(q:Quest,ident:String,at:Vector3,hp:float)->Ally:
	var a:=Ally.new();var K:Array=KIT[ident];a.id=ident;a.role=K[1];a.dmg=K[2];a.pose_=K[3];a.home=at;a.n=q.npc(K[0],ident,at,0.);a.n.face_you=false;a.w=q.ward(a.n,hp,.4);a.w.node=a.n;a.cd=randf_range(.5,2.);a.a0=randf()*TAU;return a
func drop()->void:
	down=true;n.path.clear();n.sit=true;G.wards.erase(w);G.fx.puff(n.position,12,Color("d8d0f0"));G.audio.play("down",-6.);G.ui.pop(n,"Oof!")
func up()->void:
	down=false;n.sit=false;w.hp=w.maxhp;if not G.wards.has(w):G.wards.append(w)
	G.fx.rise(n.position,24,Color("9af0a8"),.5,2.);G.audio.play("heal",-6.);G.ui.pop(n,"Up!")
func tick(dt:float,b:Boss,L:Array)->void:
	if not is_instance_valid(n) or not is_instance_valid(b):return
	t+=dt;cd-=dt
	if down:return
	if w.hp<=0.:drop();return
	for h in G.fx.haz:   # they see the warnings too, and most of the time they get out of the way
		if not h.dead and h.t<float(h.o.w) and h.inside(n.position,.4) and not h.has_meta(id):
			h.set_meta(id,true)
			if randf()<.62:var v:Vector3=n.position-Vector3(h.o.pos);v.y=0;if v.length()<.1:v=Vector3(1,0,0)
			else:w.hp-=w.maxhp*randf_range(.10,.22)
	var P:=G.player;var to:=b.position-n.position;to.y=0;var d:=to.length()
	match role:
		"melee":
			var want:=b.position+Vector3(cos(a0),0,sin(a0))*(b.rad+1.15)
			if n.position.distance_to(want)>1.1:n.path=[G.world.slide(want,Vector2(.01,0),.4)];n.spd=4.2
			elif cd<=0.:
				cd=1.6;n.path.clear();n.yaw=atan2(to.x,to.z)
				if pose_!="" and n.rig is MobRig:n.rig.strike(pose_,.35,.12,.35)
				else:n.talk=.5
				G.fx.spark(b.position+Vector3(-to.x,0,-to.z).normalized()*b.rad+Vector3(0,1.,0),8,Color("ffe9a0"),3.);b.take(dmg*1.6,n.position,{"quiet":true});G.audio.play("hit",-16.)
		"shot":
			if d>8.5:n.path=[G.world.slide(b.position-to.normalized()*7.,Vector2(.01,0),.4)];n.spd=4.
			elif d<4.5:n.path=[G.world.slide(n.position-to.normalized()*3.,Vector2(.01,0),.4)];n.spd=4.
			elif cd<=0.:
				cd=1.7;n.path.clear();n.yaw=atan2(to.x,to.z);n.talk=.4;var v:=dmg*1.7;var from:=n.position;var o:={"pos":n.position+Vector3(0,1.1,0),"dir":to.normalized(),"spd":13.,"life":15.,"sz":.26,"col":{"corvin":"ff8a8a","claire":"d8b080","seymour":"c8b0ff","phil":"ffe070"}.get(id,"ffe9a0"),"foe":false,"done":func(e,_s):e.take(v,from,{"quiet":true})}
				if pose_=="p_rock":o.prop="p_rock"
				G.fx.shoot(o);G.audio.play("shot",-14.)
		"heal":
			_stay(P,2.6)
			if cd<=0. and P.hp<P.maxhp*.85:cd=6.;P.heal(P.maxhp*.06);G.fx.rise(P.position,10,Color("9af0a8"),.4);n.talk=.8
		"ward":
			_stay(P,3.4)
			if cd<=0.:cd=22.;P.fight_shield=maxf(P.fight_shield,P.maxhp*.12);G.fx.rise(P.position,20,Color("ffe070"),.6,2.);G.ui.pop(n,"Hold!");n.talk=.8
		"remy":
			_stay(P,2.2)
			if cd<=0.:
				var o=null
				for a in L:if a.down:o=a;break
				if o:
					if n.position.distance_to(o.n.position)>1.6:n.path=[o.n.position+Vector3(.9,0,.4)];n.spd=5.
					else:cd=15.;o.up();n.talk=1.
				elif P.hp<P.maxhp*.7:cd=8.;P.heal(P.maxhp*.08);G.fx.rise(P.position,12,Color("9af0a8"),.4);n.talk=.8
func _stay(P:Player,r:float)->void:
	if n.path.is_empty() and n.position.distance_to(P.position)>r+2.2:n.path=[G.world.slide(P.position+Vector3(cos(a0),0,sin(a0))*r,Vector2(.01,0),.4)];n.spd=4.4
