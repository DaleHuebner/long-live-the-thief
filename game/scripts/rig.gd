class_name Rig extends Node3D
## Shared parts of every moving figure: skeleton, skin, materials and small math helpers. Works in model units.
var sk:Skeleton3D
var P:PackedVector3Array
var ix:Dictionary
var body:MeshInstance3D
var mats:Array[ShaderMaterial]=[]
var g:Array[Transform3D]=[]
var yaw:=0.0          ## where it wants to face
var shown_yaw:=0.0
var t:=0.0
func make(names:Array,pos:PackedVector3Array)->void:
	P=pos;sk=Skeleton3D.new();scale=Vector3.ONE*Bank.U;add_child(sk)
	var skin:=Skin.new()
	for i in names.size():
		sk.add_bone(str(names[i]));ix[names[i]]=i;sk.set_bone_rest(i,Transform3D(Basis(),P[i]));skin.add_bind(i,Transform3D(Basis(),-P[i]));g.append(Transform3D(Basis(),P[i]))
	body=MeshInstance3D.new();sk.add_child(body);body.skin=skin;body.skeleton=NodePath("..");body.custom_aabb=AABB(Vector3(-90,-10,-90),Vector3(180,190,180))
func push()->void:
	for i in g.size():sk.set_bone_pose(i,g[i])
func param(n:String,v)->void:
	for m in mats:
		m.set_shader_parameter(n,v)
		if m.next_pass:m.next_pass.set_shader_parameter(n,v)
static func arc(a:Vector3,b:Vector3)->Basis:
	var x:=a.normalized();var y:=b.normalized();var d:=x.dot(y)
	if d>.99999:return Basis()
	if d<-.9999:return Basis(x.cross(Vector3.RIGHT if absf(x.x)<.8 else Vector3.UP).normalized(),PI)
	return Basis(Quaternion(x,y))
static func frame(d:Vector3,n:Vector3)->Basis:   ## y along d, z toward n
	var y:=d.normalized();var z:=n-y*n.dot(y)
	if z.length()<1e-3:z=y.cross(Vector3.RIGHT if absf(y.x)<.8 else Vector3.BACK)
	z=z.normalized();return Basis(y.cross(z),y,z)
static func ik(a:Vector3,c:Vector3,l1:float,l2:float,pole:Vector3)->Vector3:   ## middle joint of two rods
	var d:=c-a;var L:=clampf(d.length(),absf(l1-l2)+.05,l1+l2-.02);var u:=d.normalized();var x:=(l1*l1-l2*l2+L*L)/(2.*L);var h:=sqrt(maxf(l1*l1-x*x,0.));var p:=pole-u*pole.dot(u)
	if p.length()<1e-3:p=u.cross(Vector3.RIGHT)
	return a+u*x+p.normalized()*h
static func damp(a:float,b:float,k:float,dt:float)->float:return lerpf(b,a,exp(-k*dt))
static func ease3(x:float)->float:x=clampf(x,0.,1.);return x*x*(3.-2.*x)
## rod bones a->b->c that keep the twist of the base
func limb(ia:int,ib:int,a:Vector3,m:Vector3,e:Vector3,base:Basis,rest_end:Vector3)->void:
	g[ia]=Transform3D(arc(base*(P[ib]-P[ia]),m-a)*base,a);g[ib]=Transform3D(arc(base*(rest_end-P[ib]),e-m)*base,m)
func turn(dt:float,k:=16.)->void:
	var s:=TAU/16.;var q:=roundf(yaw/s)*s;shown_yaw=lerp_angle(shown_yaw,q,1.-exp(-k*dt));rotation.y=shown_yaw
