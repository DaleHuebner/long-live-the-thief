class_name Smoke extends MultiMeshInstance3D
## Round painted smoke: all clouds of one moment are one draw call. FX ticks it and frees it when the last ball is gone.
const N:=130
var B:=[]   # where, speed, age, life, size, seed, tone
static func of(fx:Node)->Smoke:   ## the smoke that is in the air now, or new smoke
	for l in fx.looks:if is_instance_valid(l) and l is Smoke:return l
	var s:=Smoke.new();fx.add_child(s);fx.looks.append(s);return s
func _init()->void:
	var q:=SphereMesh.new();q.radius=1.;q.height=2.;q.radial_segments=14;q.rings=7
	multimesh=MultiMesh.new();multimesh.transform_format=MultiMesh.TRANSFORM_3D;multimesh.use_custom_data=true;multimesh.mesh=q;multimesh.instance_count=N;multimesh.visible_instance_count=0
	var m:=ShaderMaterial.new();m.shader=preload("res://shaders/smoke.gdshader");material_override=m;cast_shadow=GeometryInstance3D.SHADOW_CASTING_SETTING_OFF;custom_aabb=AABB(Vector3(-500,-5,-500),Vector3(1000,50,1000))
func cloud(p:Vector3,n:int,r:float,size:float,life:float,push:=Vector3.ZERO)->void:   ## n balls that burst out to about r around p
	for i in n:
		if B.size()>=N:return
		var a:=TAU*(i+randf()*.7)/n;var d:=sqrt(randf_range(.1,1.));var out:=Vector3(cos(a)*d,0,sin(a)*d)
		B.append([p+out*r*.25+Vector3(0,randf_range(.2,1.3),0),out*r*4.2+Vector3(0,randf_range(.3,1.1),0)+push*randf_range(.5,1.),0.,life*randf_range(.7,1.15),size*randf_range(.7,1.2),randf(),randf_range(-.12,.12)])
func wrap(p:Vector3,dir:Vector3,spd:float)->void:   ## smoke all around a roll that travels with it: high behind, as seen from the camera, and low in front, so the roll shows
	for q in[[-.45,.95,-.45,.56],[.30,.80,-.50,.54],[-.70,.45,-.05,.50],[.55,.22,.10,.34],[-.15,.10,.50,.36],[.25,.08,.42,.30]]:
		if B.size()>=N:return
		var j:=Vector3(randf_range(-.12,.12),randf_range(-.06,.10),randf_range(-.08,.08))
		B.append([p+dir*q[0]+Vector3(0,q[1],q[2])+j,dir*spd*randf_range(.75,1.05)+Vector3(0,.3,0),0.,randf_range(.42,.62),q[3]*randf_range(.85,1.15),randf(),randf_range(-.12,.12)])
func tick(dt:float)->bool:
	var i:=0
	while i<B.size():
		var b:Array=B[i];b[2]+=dt
		if b[2]>=b[3]:B[i]=B[-1];B.pop_back();continue
		b[1]=b[1].lerp(Vector3(0,.5,0),1.-exp(-6.5*dt));b[0]+=b[1]*dt
		var u:float=b[2]/b[3];var z:float=b[4]*(1.-pow(1.-minf(1.,u/.16),3.))*(1.+u*.25);z=maxf(z,.02)
		multimesh.set_instance_transform(i,Transform3D(Basis.IDENTITY.scaled(Vector3(z,z*.9,z)),b[0]));multimesh.set_instance_custom_data(i,Color(clampf((u-.42)/.58,0.,1.),b[5],b[6],0.));i+=1
	multimesh.visible_instance_count=B.size();return B.is_empty()
