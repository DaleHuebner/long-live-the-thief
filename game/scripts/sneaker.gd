class_name Sneaker extends RefCounted
## A guard who walks a round with a cone of sight on the ground.
var q:Quest;var n:Npc;var L:=[];var i:=0;var stop:=0.;var cone:MeshInstance3D;var far:=6.;var ang:=62.;var seen:=0.;var caught:=false;var turn:=0.;var spd:=1.7
func go(quest:Quest,npc:Npc,path:Array,r:=6.,a:=62.)->Sneaker:
	q=quest;n=npc;L=path;far=r*(1.-.12*clampi(int(quest.ck.get("lost",0))-1,0,4));   # after two tries they see less far each time
	ang=a;n.face_you=false;cone=G.fx.tele(3,Vector4(far,deg_to_rad(ang)*.5,0,0),Color("ffe27a"),.04);cone.reparent(G.world);Fx.setp(cone,"k",.45);if n.has_meta("solid"):G.world.unsolid(n.get_meta("solid"))
	return self
func look(dt:float)->void:
	if caught or not is_instance_valid(n) or not is_instance_valid(cone):return
	if n.path.is_empty() and not G.busy:
		stop-=dt;turn+=dt
		if stop<=0. and L.size()>1:i=(i+1)%L.size();var a:=n.position;var way:=[];var g:=0
		if stop<=0. and L.size()>1:
			n.walk(route(n.position,L[i]),spd);stop=1.8;turn=0.
		else:n.yaw+=sin(turn*2.2)*dt*1.1
	cone.position=Vector3(n.position.x,.04,n.position.z);cone.rotation.y=n.rig.shown_yaw
	var P:=G.player;var d:=P.position-n.position;d.y=0;var l:=d.length();var r:=far-.3;var vis:bool=l<r and absf(angle_difference(atan2(d.x,d.z),n.rig.shown_yaw))<deg_to_rad(ang)*.5 and G.world.sees(n.position,P.position)
	if G.busy:vis=false
	seen=clampf(seen+(dt*3.2 if vis else -dt*1.5),0.,1.);Fx.setp(cone,"col",Color("ffe27a").lerp(Color("ff4a28"),seen));Fx.setp(cone,"p",0.)
	if seen>=1.:
		caught=true;G.ui.pop(n,"!");G.audio.play("notice",0.);n.path.clear();n.yaw=atan2(d.x,d.z);G.ui.toast(["\"Hey! You! Don't move!\"","\"Did that shadow just move? Stop!\"","\"Thief!\""][randi()%3]);q.again()
static func route(a:Vector3,b:Vector3,r:=.45)->Array:   ## a way around houses in short straight lines
	var o:Array=G.world.route(a,b,r,true)
	if o.is_empty():o.append(a)
	return o
