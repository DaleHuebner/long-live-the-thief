extends RefCounted
## The six boss doors: two leaves in a big front, a slot for each half of the key, and the moment they open. Models: bake/gates.py
const GLOW:=["","c8f050","ffb050","6fdcff","b070ff","ffdf80","fff0b0"]
const H:=46.*.04      ## half of the way through, in meters
const OPEN:=1.75      ## how far a leaf swings
static func night()->bool:return G.S.starless and G.S.night
static func is_open(a:int)->bool:
	if night():return G.S.sl_keys.has(str(a)+"l") and G.S.sl_keys.has(str(a)+"r")
	return G.S.flags.has("opend%d"%a)
static func has_half(a:int,s:String)->bool:return is_open(a) or (G.S.sl_keys if night() else G.S.keys).has(str(a)+s)
static func setup(a:int)->void:   ## hangs the doors and lights what you already have
	var W=G.world;var d:Vector3=W.spot("door");var g=W.find("gate%d"%a,d.x,d.z,8.)
	if g==null:return
	var p:Vector3=g.position;W.set_meta("gate",p+Vector3(0,0,2.5));var c:=Color(GLOW[a]);var L:=[]
	for s in(["l"] if a==5 else ["l","r"]):L.append(W.prop("gleaf%d%s"%[a,s],p.x,p.z,0.,1.,false))
	var inn=W.glow(p.x,p.z-1.5,3.6,c,2.3,0.);inn.rotation.x=PI/2;inn.scale.z=1.25
	var fl:=MeshInstance3D.new();var am:=ArrayMesh.new();var v:PackedVector3Array=[];var uv:PackedVector2Array=[]
	for q in 9:
		for x in 8:for t in[[0,0],[1,0],[1,1],[0,0],[1,1],[0,1]]:var u=(x+t[0])/8.;var w:float=(q+t[1])/9.;v.append(Vector3(p.x+(u-.5)*2.*H*(1.+1.15*w),.04,p.z-1.9+w*8.6));uv.append(Vector2(u,w))
	var ar:=[];ar.resize(Mesh.ARRAY_MAX);ar[Mesh.ARRAY_VERTEX]=v;ar[Mesh.ARRAY_TEX_UV]=uv;am.add_surface_from_arrays(Mesh.PRIMITIVE_TRIANGLES,ar);fl.mesh=am;var m:=ShaderMaterial.new();m.shader=load("res://shaders/doorlight.gdshader");m.set_shader_parameter("col",c);fl.material_override=m;fl.cast_shadow=GeometryInstance3D.SHADOW_CASTING_SETTING_OFF;W.add_child(fl)
	g.set_meta("door",{"a":a,"leaves":L,"in":inn,"floor":fl,"p":p,"c":c,"lit":{}})
	for s in["l","r"]:if has_half(a,s):_light(g.get_meta("door"),s)
	pose(g.get_meta("door"),1. if is_open(a) else 0.,1. if is_open(a) else 0.)
static func slot(D:Dictionary,s:String)->Vector3:
	var x:float=[78.,78.,78.,78.,78.,93.,88.][D.a]*.04;return D.p+Vector3(-x if s=="l" else x,50*.04,[0,19,12,6,8,9,12][D.a]*.04)
static func _light(D:Dictionary,s:String)->void:
	if D.lit.has(s):return
	var W=G.world;var q:=slot(D,s);var k=W.prop("gkey%d%s"%[D.a,s],q.x,q.z,0.,1.,false);k.position.y=q.y;var o=W.glow(q.x,q.z+.32,1.5,D.c,q.y,.55);o.rotation.x=PI/2;W.glow(q.x,q.z+1.5,2.2,D.c,.04,.4);D.lit[s]=o
static func pose(D:Dictionary,u:float,light:float)->void:   ## u: 0 shut, 1 open
	var a:int=D.a;var p:Vector3=D.p
	for i in D.leaves.size():
		var n=D.leaves[i];if not is_instance_valid(n):return
		var s:=-1. if i==0 else 1.
		match a:
			2,6:n.position=p+Vector3(s*u*(1.72 if a==2 else 1.8),0,0)
			5:var r:=57.*.04;var k:=clampf(u/.22,0.,1.);var w:=clampf((u-.18)/.82,0.,1.);n.position=p+Vector3(-w*2.*r*.98,61*.04,-1.14*k);n.rotation.z=w*2.*.98   # first back, then it rolls behind the wall
			_:n.position=p+Vector3(s*H,0,-.32);n.rotation.y=-s*u*OPEN
	if is_instance_valid(D["in"]):Fx.setp(D["in"],"k",light*.62 if a!=6 else .26+light*.45)   # you see the star through its cage
	if is_instance_valid(D["floor"]):D["floor"].material_override.set_shader_parameter("k",light*.34)
static func open(a:int)->void:   ## the ground shakes, the light finds its way out, the doors move
	var W=G.world;var d:Vector3=W.spot("door");var g=W.find("gate%d"%a,d.x,d.z,8.)
	if g==null or not g.has_meta("door"):return
	var D:Dictionary=g.get_meta("door");var tr:=G.get_tree();G.busy=true;G.player.vel=Vector3.ZERO;G.player.face(Vector3(0,0,-1));G.cam_soft=2.2;G.cam_to=D.p+Vector3(0,0,.2)
	for s in["l","r"]:_light(D,s)
	G.audio.play("key");var t:=0.;var T:=4.3;var beat:={};var c:Color=D.c
	var once:=func(n:float)->bool:
		if t<n or beat.has(n):return false
		beat[n]=true;return true
	while t<T:
		var dt:=G.get_process_delta_time();t+=dt
		var u:=smoothstep(0.,1.,clampf((t-1.55)/2.2,0.,1.));u=u*u*(3.-2.*u)*.5+u*.5
		var li:=clampf((t-.9)/.9,0.,1.)*(1.+1.1*exp(-pow((t-2.5)/.7,2.)));pose(D,u,li)
		for s in["l","r"]:
			Fx.setp(D.lit[s],"k",.55+.9*exp(-t*1.4)*absf(sin(t*9.)))
			if t<1.5 and randf()<dt*60.:var q:=slot(D,s);var to:Vector3=D.p+Vector3(0,2.4,.4);G.fx.spark(q.lerp(to,randf()*minf(1.,t/1.1)),1,c,.4,.5,Vector3.ZERO,2.6,-.4)
		if once.call(.55):G.audio.play("clang")
		if once.call(1.0):G.audio.play("roar" if a in[1,2,3] else "boom",-9.,.55);G.audio.play("thud",-2.,.6)
		if once.call(1.55):G.audio.play("open",0.,.55);G.audio.play("boom",-6.,.7)
		if once.call(2.3):G.audio.play("beam",-10.,.8);G.audio.play("thud",-3.,.7)
		if once.call(3.75):G.audio.play("gong",-3.,.8);G.audio.play("thud",0.,.5);G.stage.shake=.16;G.fx.wave_ring(D.p+Vector3(0,0,2.),c,2.6)
		if t>.9 and t<3.7:
			G.stage.shake=maxf(G.stage.shake,.035+.05*sin(clampf((t-.9)/2.8,0.,1.)*PI))
			if randf()<dt*26.:G.fx.puff(D.p+Vector3(randf_range(-6.4,6.4),randf_range(0.,.4),randf_range(.4,1.6)),1,Color("a89a8c") if a!=4 and a!=6 else Color("6a5a8c"))
			if randf()<dt*16.:G.fx.spark(D.p+Vector3(randf_range(-5.,5.),randf_range(4.,6.6),.6),1,Color("8a7c70"),.3,.9,Vector3.ZERO,3.,7.)   # bits come loose above
		if t>1.7 and randf()<dt*70.:G.fx.spark(D.p+Vector3(randf_range(-H,H)*maxf(u,.1),randf_range(.2,4.2),-.5),1,c,.5,1.1,Vector3(0,.2,3.4),2.4,-.3)
		await tr.process_frame
		if not is_instance_valid(W) or G.world!=W:return
	pose(D,1.,1.);G.cam_to=Vector3.INF;G.busy=false
