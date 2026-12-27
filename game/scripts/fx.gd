class_name Fx extends Node3D
## Sparks of light, shots, and warnings on the ground.
var tele_sh:Shader=load("res://shaders/tele.gdshader")
var orb_sh:Shader=load("res://shaders/orb.gdshader")
var mm:MultiMesh
var sp:=[]          ## live sparks: pos, vel, life, max, color, size, gravity
var shots:=[]
var haz:=[]
const N:=700
var sparks_:Node3D
var looks:=[]       ## what an attack really does: roots, fire, stones
func _init()->void:
	mm=MultiMesh.new();mm.transform_format=MultiMesh.TRANSFORM_3D;mm.use_colors=true;var q:=QuadMesh.new();q.size=Vector2(1,1);mm.mesh=q;mm.instance_count=N;mm.visible_instance_count=0
	var mi:=MultiMeshInstance3D.new();mi.multimesh=mm;var m:=ShaderMaterial.new();m.shader=load("res://shaders/spark.gdshader");mi.material_override=m;mi.cast_shadow=GeometryInstance3D.SHADOW_CASTING_SETTING_OFF;mi.extra_cull_margin=9999.;mi.custom_aabb=AABB(Vector3(-500,-5,-500),Vector3(1000,50,1000));add_child(mi);sparks_=mi
func reset()->void:
	for s in shots:s.node.queue_free()
	for h in haz:h.free_all()
	for s in sl:s[0].queue_free()
	sl.clear()
	shots.clear();haz.clear();sp.clear();looks.clear()
	for c in get_children():if c!=sparks_:c.queue_free()   # nothing of the last place stays: not a star, not a rock in the air
func spark(p:Vector3,n:int,c:Color,spd:=3.,life:=.5,dir:=Vector3.ZERO,size:=2.,grav:=5.)->void:
	for i in n:
		if sp.size()>=N:return
		var v:=Vector3(randf()-.5,randf()*.9,randf()-.5).normalized()*spd*randf_range(.4,1.)+dir*randf_range(.4,1.);sp.append([p+Vector3(randf()-.5,randf()-.5,randf()-.5)*.25,v,0.,life*randf_range(.6,1.2),c if randf()>.3 else c.lerp(Color.WHITE,.6),size,grav])
var bolts:=[]
func bolt(a:Vector3,b:Vector3,c:Color)->void:   ## lightning between two points: a crooked line that is gone at once
	var n:=5;var L:=[a];var d:=b-a;var s:=Vector3(-d.z,0,d.x).normalized()
	for i in range(1,n):L.append(a+d*i/n+s*randf_range(-.4,.4)+Vector3(0,randf_range(-.25,.35),0))
	L.append(b)
	for i in n:for k in 4:if sp.size()<N:sp.append([L[i].lerp(L[i+1],k/4.),Vector3.ZERO,0.,randf_range(.16,.32),c if k%2 else Color.WHITE,3.4,0.])
func wave_ring(p:Vector3,c:Color,r:=1.3)->void:   ## a ring of light that opens on the ground
	for i in 18:
		if sp.size()>=N:return
		var a:=TAU*i/18.;sp.append([p+Vector3(cos(a)*.3,.08,sin(a)*.3),Vector3(cos(a),0,sin(a))*r*2.4,0.,.34,c,2.2,0.])
func rise(p:Vector3,n:int,c:Color,r:=.5,h:=1.5)->void:   ## light that floats up
	for i in n:
		if sp.size()>=N:return
		sp.append([p+Vector3(randf_range(-r,r),randf()*h,randf_range(-r,r)),Vector3(randf_range(-.3,.3),randf_range(.8,2.2),randf_range(-.3,.3)),0.,randf_range(.5,1.2),c if randf()>.4 else c.lerp(Color.WHITE,.6),2.,-1.])
func puff(p:Vector3,n:int,c:Color)->void:
	for i in n:
		if sp.size()>=N:return
		var a:=randf()*TAU;sp.append([p+Vector3(cos(a),.1,sin(a))*.2,Vector3(cos(a)*1.6,.5+randf()*.5,sin(a)*1.6)*randf_range(.4,1.),0.,randf_range(.25,.5),c,4.,1.5])
static var clear:=false   ## clearer warning colors, in the settings
func tele(kind:int,a:Vector4,c:=Color("ff5a28"),y:=.035)->MeshInstance3D:
	var r:=maxf(a.x,a.y)
	if kind==4:r=34.
	var mi:=MeshInstance3D.new();var am:=ArrayMesh.new();var v:PackedVector3Array=[];var u:PackedVector2Array=[];var ix:PackedInt32Array=[];var n:=10 if kind!=2 else 8
	var lo:=Vector2(-r,-r);var hi:=Vector2(r,r)
	if kind==2:lo=Vector2(-a.y*.5,0);hi=Vector2(a.y*.5,a.x)
	elif kind==3:lo=Vector2(-r,0 if a.y<PI*.5 else -r)
	for k in n+1:for i in n+1:var q:=Vector2(lerpf(lo.x,hi.x,i/float(n)),lerpf(lo.y,hi.y,k/float(n)));v.append(Vector3(q.x,0,q.y));u.append(q)
	for k in n:for i in n:var o:=k*(n+1)+i;ix.append_array([o,o+1,o+n+1,o+1,o+n+2,o+n+1])
	var ar:=[];ar.resize(Mesh.ARRAY_MAX);ar[Mesh.ARRAY_VERTEX]=v;ar[Mesh.ARRAY_TEX_UV]=u;ar[Mesh.ARRAY_INDEX]=ix;am.add_surface_from_arrays(Mesh.PRIMITIVE_TRIANGLES,ar);mi.mesh=am
	var m:=ShaderMaterial.new();m.shader=tele_sh;m.set_shader_parameter("kind",kind);m.set_shader_parameter("a",a);m.set_shader_parameter("col",Color(c.r,c.g,c.b).lerp(Color("ff2e10") if c.r>c.b else Color("ff40ff"),.8) if clear else c);if clear:m.set_shader_parameter("k",2.)
	mi.material_override=m;mi.cast_shadow=GeometryInstance3D.SHADOW_CASTING_SETTING_OFF;mi.extra_cull_margin=4.;mi.position.y=y;add_child(mi);return mi
var arrow_m:ShaderMaterial;var arrow_:ArrayMesh
func arrow()->MeshInstance3D:   ## an arrow head on the ground that points along +z: it shows where an attack will move
	if arrow_==null:
		arrow_=ArrayMesh.new();arrow_m=ShaderMaterial.new();arrow_m.shader=load("res://shaders/arrow.gdshader");arrow_m.render_priority=3
		var v:=PackedVector3Array();var c:=PackedColorArray();var q:=func(k:float,col:Color):   # k makes it larger all around, for the dark edge
			var T:=[Vector2(0,.42+k*1.5),Vector2(.46+k*1.5,-.14-k*.4),Vector2(.46+k*.6,-.40-k*1.3),Vector2(0,.04-k*1.4),Vector2(-.46-k*.6,-.40-k*1.3),Vector2(-.46-k*1.5,-.14-k*.4)]
			for i in[0,1,2,0,2,3,0,3,4,0,4,5]:v.append(Vector3(T[i].x,0. if k>0. else .004,T[i].y));c.append(col)
		q.call(.055,Color(.16,.03,.02));q.call(0.,Color(1.,.93,.55));var A:=[];A.resize(Mesh.ARRAY_MAX);A[Mesh.ARRAY_VERTEX]=v;A[Mesh.ARRAY_COLOR]=c;arrow_.add_surface_from_arrays(Mesh.PRIMITIVE_TRIANGLES,A)
	var mi:=MeshInstance3D.new();mi.mesh=arrow_;mi.material_override=arrow_m;mi.cast_shadow=GeometryInstance3D.SHADOW_CASTING_SETTING_OFF;mi.visible=false;mi.extra_cull_margin=2.;add_child(mi);return mi
static func setp(mi:MeshInstance3D,n:String,v)->void:mi.material_override.set_shader_parameter(n,v)
## a sweep of light on the ground: at p, toward yaw, r wide, deg of a circle. It opens up and is gone after t seconds
var slash_sh:Shader=load("res://shaders/slash.gdshader");var sl:=[]
func slash(p:Vector3,yaw_:float,r:float,deg:float,c:Color,c2:Color,t:=.35,stars:=false,y:=.12)->MeshInstance3D:
	var mi:=MeshInstance3D.new();var q:=PlaneMesh.new();q.size=Vector2(r,r)*2.08;mi.mesh=q;var m:=ShaderMaterial.new();m.shader=slash_sh;m.set_shader_parameter("col",c);m.set_shader_parameter("col2",c2);m.set_shader_parameter("half_",deg_to_rad(deg)*.5 if deg<359. else 3.2);m.set_shader_parameter("stars",1. if stars else 0.);m.render_priority=2
	mi.material_override=m;mi.cast_shadow=GeometryInstance3D.SHADOW_CASTING_SETTING_OFF;mi.extra_cull_margin=2.;add_child(mi);mi.position=p*Vector3(1,0,1)+Vector3(0,y,0);mi.rotation.y=yaw_;sl.append([mi,0.,t]);return mi
## three claws through the air from one side to the other, scratches in the ground, and dust
func claws(p:Vector3,yaw_:float,r:float,sd:float)->void:
	var P0:=p*Vector3(1,0,1)
	for i in 3:
		var m:=slash(P0,yaw_,r*(1.-.19*i),105.,Color("fff2d8"),Color.WHITE,.26,false,.55+.16*i);setp(m,"claw",sd)
	for i in 3:
		var m:=slash(P0,yaw_,r*(1.-.19*i),92.,Color("2a1c14"),Color("2a1c14"),2.2,false,.03);setp(m,"claw",sd*2.)
	for i in 9:var a:=yaw_+sd*(i/8.-.5)*1.7;puff(P0+Vector3(sin(a),0,cos(a))*r*.82,1,Color("c8b890"))
## the shape of a shot by who made it: every kind of enemy has its own, and none looks like yours
const MINE:={"wand":1,"gloves":2,"tome":3,"staff":4,"boss_magic":5,"boss_ranged":6}
const THEIRS:={"candle-wisp":10,"ember-oracle":10,"dawn-phoenix":10,"emberweaver":10,"fog-caller":11,"mist-widow":11,"hollow-stag":12,"mossback-toad":17,"thorn-slinger":12,"thistle-queen":12,"silkweaver":13,"loom-mother":13,"cave-wyvern":15,"twinfang-serpent":15,"sunscale-drake":15,"skyrend":10,"starscale-wyrm":15,"sunspear":16,"supernova-hawk":16,"solmarch":16,"himothy":0}
func shape(n:MeshInstance3D,sh:int,sz:float,dir:Vector3)->void:
	if sh==0:return
	n.mesh.size=Vector2(sz,sz)*4.6;n.material_override.set_shader_parameter("shape",sh);turn(n,dir)
static func turn(n:MeshInstance3D,dir:Vector3)->void:n.material_override.set_shader_parameter("ang",atan2(-dir.z*sin(Stage.PITCH)+dir.y*cos(Stage.PITCH),dir.x))
func orb(c:Color,sz:float,dark:=false)->MeshInstance3D:
	var mi:=MeshInstance3D.new();var q:=QuadMesh.new();q.size=Vector2(sz,sz)*2.;mi.mesh=q;var m:=ShaderMaterial.new();m.shader=orb_sh;m.set_shader_parameter("col",c);m.set_shader_parameter("dark",1. if dark else 0.);mi.material_override=m;mi.rotation.x=-Stage.PITCH;mi.cast_shadow=GeometryInstance3D.SHADOW_CASTING_SETTING_OFF;add_child(mi);return mi
func model(n:String,sc:=1.)->MeshInstance3D:
	var mi:=MeshInstance3D.new();mi.mesh=Bank.mesh([["prop/"+n,"a"]],false);mi.material_override=G.world.prop_mat2;mi.scale=Vector3.ONE*Bank.U*sc;add_child(mi);return mi
## o: pos, dir, spd, sz, col, prop, life(range in m), foe(bool: hurts you), src, info, home, pierce, area, fx
func shoot(o:Dictionary)->Dictionary:
	var c:=Color.html(o.get("col","ffd070"));var n:MeshInstance3D
	if o.get("prop","")!="":n=model(o.prop,1.15);n.basis=Basis.looking_at(-o.dir,Vector3.UP).scaled(Vector3.ONE*Bank.U*1.25)
	else:
		n=orb(c,o.get("sz",.3));var sh:=int(o.get("shape",0))
		if o.get("foe",false):sh=int(THEIRS.get(o.src.slug if is_instance_valid(o.get("src")) and "slug" in o.src else "",14))
		shape(n,sh,maxf(.24,o.get("sz",.3)),o.dir)
	var s:=o.duplicate();s.flat=o.get("prop","")=="";s.node=n;s.c=c;s.p=o.pos;s.gone=0.;s.hit=[];n.position=s.p;shots.append(s);return s
func tick(dt:float)->void:
	# sparks
	var B:=Basis(Vector3.RIGHT,-Stage.PITCH);var i:=0
	while i<sp.size():
		var s:Array=sp[i];s[2]+=dt
		if s[2]>=s[3]:sp[i]=sp[-1];sp.pop_back();continue
		s[1].y-=s[6]*dt;s[1]*=1.-dt*1.4;s[0]+=s[1]*dt
		if s[0].y<.05 and s[6]>0.:s[0].y=.05;s[1].y=absf(s[1].y)*.3
		var k:float=s[2]/s[3];var z:float=(maxf(1.,roundf(s[5]*(1.-k*k))) if G.stage.pixels else maxf(.8,s[5]*(1.-k*k)*1.25))*Stage.PX;mm.set_instance_transform(i,Transform3D(B.scaled(Vector3(z,z,z)),s[0]));mm.set_instance_color(i,s[4]);i+=1
	mm.visible_instance_count=sp.size()
	# sweeps of light
	i=0
	while i<sl.size():
		var s:Array=sl[i];s[1]+=dt
		if s[1]>=s[2]:s[0].queue_free();sl.remove_at(i)
		else:s[0].material_override.set_shader_parameter("u",s[1]/s[2]);i+=1
	# shots
	i=0
	while i<shots.size():
		var s:Dictionary=shots[i]
		if _shot(s,dt):s.node.queue_free();shots.remove_at(i)
		else:i+=1
	i=0
	while i<looks.size():
		if not is_instance_valid(looks[i]):looks.remove_at(i)
		elif looks[i].tick(dt):looks[i].queue_free();looks.remove_at(i)
		else:i+=1
	i=0
	while i<haz.size():
		var h:Haz=haz[i]
		if h.tick(dt):h.free_all();haz.remove_at(i)
		else:i+=1
func _shot(s:Dictionary,dt:float)->bool:
	if s.has("home") and s.home:
		var t=s.get("tgt")
		if t is Dictionary or t==null or not is_instance_valid(t) or not t.alive():
			t=null
			if not s.get("foe",false):t=G.nearest(s.p,5.);s.tgt=t
		if s.has("bend"):   # it leans toward you a little and then flies on straight, so one step aside is enough
			if t and s.bend>0.:
				var v:Vector3=t.position-s.p;var an:=angle_difference(atan2(s.dir.x,s.dir.z),atan2(v.x,v.z))
				if absf(an)<1.2:var tn:=clampf(an,-dt*.62,dt*.62);tn=clampf(tn,-s.bend,s.bend);s.bend-=absf(tn);s.dir=Vector3(s.dir).rotated(Vector3.UP,tn)
		elif t:var want:Vector3=t.position-s.p;want.y=0;s.dir=s.dir.lerp(want.normalized(),minf(1.,dt*float(s.get("turn",7.)))).normalized()
	var stp:float=s.spd*dt;s.p+=s.dir*stp;s.gone+=stp;s.node.position=s.p
	if s.get("prop","")!="":s.node.basis=Basis.looking_at(-s.dir,Vector3.UP).scaled(Vector3.ONE*Bank.U*1.25)
	elif s.has("home") or s.get("spin",0.)!=0.:turn(s.node,s.dir)
	if s.get("spin",0.)!=0. and not s.flat:s.node.rotate_y(s.spin*dt)
	if s.get("trail",false):
		s.node.rotate_object_local(Vector3(0,0,1),s.gone*5.)
		if randf()<dt*55.:spark(s.p-s.dir*.15,1,s.c,.12,.38,Vector3.ZERO,2.4,0.)
	if s.get("stars",false):
		if randf()<dt*70.:spark(s.p,1,[s.c,Color("fff6d8"),Color("8f7cff")][randi()%3],.7,.55,-s.dir*.6,2.6,0.)
	elif randf()<dt*(22. if not s.get("spec",false) else 60.):spark(s.p,1,s.c,.3 if not s.get("spec",false) else .8,.3 if not s.get("spec",false) else .45,Vector3.ZERO,1. if not s.get("spec",false) else 2.,0.)
	if s.gone>s.life:
		if s.get("lands",false):return _pop(s)
		spark(s.p,3,s.c,1.,.25);return true
	if G.world.raw(s.p.x,s.p.z)>.7 and not (s.get("far",false) and G.world.j.kind!="inside" and G.world.j.border!="wall"):return _pop(s)   # the toy rifle also shoots out over a cliff
	var ns:Array=G.world.near_solid(s.p.x,s.p.z,0.)
	if ns[0]<.05 and s.gone>.3:return _pop(s)
	var rz:float=s.get("sz",.25)
	if s.get("foe",false):
		for t in G.targets():
			if Vector2(t.position.x-s.p.x,t.position.z-s.p.z).length()<t.rad+rz*.7 and not s.hit.has(t) and not (s.has("vol") and s.vol.has(t)):
				s.hit.append(t)
				if s.has("vol"):s.vol.append(t)
				var r:String=t.take(s.info,s.p-s.dir*.6)
				if r!="dodge":
					spark(s.p,7,s.c,2.5)
					if s.has("done"):s.done.call(t,r)
					if s.get("lands",false):s.end.call(s)
					return true
	else:
		for e in G.enemies:
			if e.alive() and not s.hit.has(e) and Vector2(e.position.x-s.p.x,e.position.z-s.p.z).length()<e.rad+rz*.8+.1:
				s.hit.append(e);spark(s.p,6,s.c,2.5);s.done.call(e,s)
				if s.get("area",0.)>0.:return _pop(s)
				if int(s.get("pierce",0))<=0:return true
				s.pierce-=1
		for w in G.hitables:
			if is_instance_valid(w.node) and Vector2(w.node.position.x-s.p.x,w.node.position.z-s.p.z).length()<w.r+rz and not s.hit.has(w.node):s.hit.append(w.node);w.hit.call();return _pop(s)
	return false
func _pop(s:Dictionary)->bool:
	spark(s.p,6,s.c,2.)
	if s.has("end"):s.end.call(s)
	return true
