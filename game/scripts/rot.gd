class_name Rot extends Node3D
## The dead ground of the Starless Stag: wherever it steps the earth turns black, stays so for a while, and heals from the edges.
const N:=96
var im:Image;var tx:ImageTexture;var till:=PackedFloat32Array();var now:=0.;var R:=14.;var c:=Vector3.ZERO;var m:ShaderMaterial;var up_t:=0.;var feet:=0.;var glow:=0.;var gone:=false;var cells:=0
func setup(center:Vector3,r:float)->Rot:
	R=r;c=center;till.resize(N*N);im=Image.create(N,N,false,Image.FORMAT_R8);tx=ImageTexture.create_from_image(im);position=Vector3(c.x,.045,c.z)
	var mi:=MeshInstance3D.new();var p:=PlaneMesh.new();p.size=Vector2(R,R)*2.;p.subdivide_width=12;p.subdivide_depth=12;mi.mesh=p;m=ShaderMaterial.new();m.shader=load("res://shaders/rot.gdshader");m.set_shader_parameter("map",tx);m.render_priority=-1;mi.material_override=m;mi.cast_shadow=GeometryInstance3D.SHADOW_CASTING_SETTING_OFF;add_child(mi)
	for z in N:for x in N:var q:=c+Vector3((x+.5)/N*2.-1.,0,(z+.5)/N*2.-1.)*R;if G.world.raw(q.x,q.z)<0.:cells+=1
	return self
func at(p:Vector3)->bool:
	var x:=int((p.x-c.x+R)/(2.*R)*N);var z:=int((p.z-c.z+R)/(2.*R)*N);return x>=0 and z>=0 and x<N and z<N and till[z*N+x]>now+.6
func stamp(p:Vector3,r:float,life:=20.)->void:
	var k:=N/(2.*R);var x0:=(p.x-c.x+R)*k;var z0:=(p.z-c.z+R)*k;var q:=r*k
	for z in range(maxi(0,int(z0-q)),mini(N,int(z0+q)+2)):for x in range(maxi(0,int(x0-q)),mini(N,int(x0+q)+2)):
		var l:=Vector2(x+.5-x0,z+.5-z0).length();if l<q:till[z*N+x]=maxf(till[z*N+x],now+life-3.*l/q)
func tick(dt:float)->void:
	now+=dt;up_t-=dt;glow=maxf(0.,glow-dt);var P:=G.player
	if at(P.position) and not P.ko and not G.busy and P.dash_t<=0.:
		feet=minf(feet+dt,4.);P.drain(P.maxhp*lerpf(.05,.10,feet/4.)*dt);P.mud=.12
		if randf()<dt*16.:G.fx.rise(P.position,1,Color("9ade4a"),.4,.6)
	else:feet=maxf(0.,feet-dt*2.)
	if randf()<dt*14.:var q:=c+Vector3(randf_range(-R,R),0,randf_range(-R,R));if at(q):G.fx.rise(q,1,Color("8fd04a"),.3,.3)
	if up_t>0.:return
	up_t=.12;var D:=PackedByteArray();D.resize(N*N);var n:=0;var old:=1e9
	for i in N*N:
		var v:=till[i]-now
		if v>0.:D[i]=int(clampf(v*110.,0.,255.));n+=1;old=minf(old,till[i])
	if n>cells*.45:for i in N*N:if till[i]<old+2.5:till[i]=minf(till[i],now+.8)   # never more than half of the room: the oldest heals first
	im.set_data(N,N,false,Image.FORMAT_R8,D);tx.update(im);m.set_shader_parameter("glow",glow)
