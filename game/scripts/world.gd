class_name World extends Node3D
## One place of the game: ground, edges, plants, houses, and where you can walk.
static var places:Dictionary
static var atlas_c:={}
const MZ:=.58779   ## the pictures of the places are seen the way the game is: this much of a step to the south shows (sine of 36 degrees)
var id:=""
var j:Dictionary
var look:Dictionary
var gw:float;var gh:float;var nx:int;var nz:int
var sd:PackedByteArray
var solids:Array=[]          ## {x,z,hx,hz,c,s,r}
var hash_c:={}
var prop_mat:ShaderMaterial
var prop_mat2:ShaderMaterial
var glow_sh:Shader
var spots:Dictionary
var stage:Stage
var mini:Texture2D
var props:=[]
static func areas()->Dictionary:
	if places.is_empty():places=JSON.parse_string(FileAccess.get_file_as_string("res://data/areas.json"))
	return places
static func tex(path:String)->ImageTexture:
	if atlas_c.has(path):return atlas_c[path]
	var im:=Image.new();var by:=FileAccess.get_file_as_bytes(path)
	if by.is_empty():push_warning("no picture "+path);im=Image.create_empty(2,2,false,Image.FORMAT_RGBA8)
	else:im.load_png_from_buffer(by)
	var t:=ImageTexture.create_from_image(im);atlas_c[path]=t;return t
func setup(map:String,st:Stage)->World:
	id=map;stage=st;j=JSON.parse_string(FileAccess.get_file_as_string("res://data/maps/%s.json"%map));gw=j.gw;gh=j.gh;nx=int(j.nx);nz=int(j.nz);spots=j.spots
	sd=FileAccess.get_file_as_bytes("res://data/maps/%s.sdf"%map)
	var A:=areas();var ar:=int(j.area);var key:=str(ar)
	if map.begins_with("d"):if map.length()==2:key=map
	if j.kind=="inside":key="i%d"%ar
	if A.has(map):key=map
	look=A[key];mini=Ui.map_tex(map)
	var open:bool=j.kind in["wild","town"];st.fogged=open
	var RS:=RenderingServer;var hz:=Color.html(look.haze);RS.global_shader_parameter_set("sun_tint",Color.html(look.sun));RS.global_shader_parameter_set("shade_tint",Color.html(look.shade));RS.global_shader_parameter_set("fog_col",hz);st.haze=.4 if ar==2 else .2
	var sm:=st.sky_mat;sm.set_shader_parameter("noisel",tex("res://art/ground.png"));sm.set_shader_parameter("void_c",Color.html(look.void));sm.set_shader_parameter("void_2",Color.html(look.p[3]) if ar==2 and open else Color.html(look.g[3]));sm.set_shader_parameter("sky",1. if open else 0.);sm.set_shader_parameter("kind",(1. if ar==2 and open else 2. if ar==6 else 0.));sm.set_shader_parameter("hz",float(look.hz));sm.set_shader_parameter("tex",tex("res://art/sky/sky%d.png"%ar))
	prop_mat=Bank.material();prop_mat.set_shader_parameter("see",1.);prop_mat.next_pass.set_shader_parameter("see",1.);prop_mat2=Bank.material();glow_sh=load("res://shaders/glow.gdshader")
	ground(open);edges();plants()
	for p in j.props:var at:=ashore(p[0],Vector2(p[1],p[2]));prop(look_(p[0],at.x,at.y,p[4]),at.x,at.y,p[3],p[4])
	for b in j.get("boxes",[]):solid_box(b[0],b[1],b[2],b[3])
	for l in j.get("leafs",[]):leaf(l[0],l[1],l[2],l[3],l[4],l[5],float(l[7]),G.quest!=null and G.quest.past(l[6]) or G.S.has("flags") and G.S.flags.has("leaf_%s_%s"%[id,l[0]]))
	for l in j.lights:glow(l[0],l[1],l[2],Color.html({"1ffd070":"ffe070","2ffd890":"ff9f58"}.get(str(int(j.area))+str(l[3]),l[3]) if j.kind in["wild","town"] else l[3]))
	return self
func ground(open:bool)->void:
	var m:=ShaderMaterial.new();m.shader=load("res://shaders/ground.gdshader");m.set_shader_parameter("mask",tex("res://data/maps/%s_mask.png"%id));var n:=tex("res://art/ground.png");m.set_shader_parameter("noise",n);m.set_shader_parameter("noisel",n);m.set_shader_parameter("deco",tex("res://art/deco.png"))
	for q in[["g_col","g"],["p_col","p"],["w_col","w"],["t_col","t"],["b_col","pb"]]:
		var a:=PackedColorArray();for c in look[q[1]]:a.append(Color.html(c))
		m.set_shader_parameter(q[0],a)
	m.set_shader_parameter("rim",Color.html(look.rim));m.set_shader_parameter("bank",Color.html(look.pb[1]));m.set_shader_parameter("shade_c",Color.html(look.shade));m.set_shader_parameter("size",Vector2(gw,gh));m.set_shader_parameter("cut",0. if j.border=="trees" and open else 1.);m.set_shader_parameter("tiles",2. if j.kind=="inside" else 1. if id in["d4","d5"] else 0.);m.set_shader_parameter("seed",float(id.hash()%17))
	if j.has("pave"):
		var a:=PackedColorArray();for c in look.s:a.append(Color.html(c))
		m.set_shader_parameter("pavem",tex("res://data/maps/%s_pave.png"%id));m.set_shader_parameter("pave",Vector4(j.get("pavek",j.area),j.pave[0],j.pave[1],j.pave[2]));m.set_shader_parameter("s_col",a);m.set_shader_parameter("s_two",Color.html(look.s2));m.set_shader_parameter("joint",Color.html(look.sj))
	var W:=gw+(30. if j.border=="trees" else 0.);var H:=gh+(30. if j.border=="trees" else 0.);var cx:=int(ceil(W/16.));var cz:=int(ceil(H/16.))
	for a in cx:
		for b in cz:
			var x0:=(a-cx/2.)*16.;var z0:=(b-cz/2.)*16.
			if j.border!="trees" or not open:
				var any:=false
				for u in 9:
					for v in 9:
						if raw(x0+u*2.,z0+v*2.)<1.5:any=true;break
					if any:break
				if not any:continue
			var v:PackedVector3Array=[];var no:PackedVector3Array=[];var ix:PackedInt32Array=[]
			for k in 9:for i in 9:v.append(Vector3(x0+i*2.,0,z0+k*2.));no.append(Vector3.UP)
			for k in 8:for i in 8:var o:=k*9+i;ix.append_array([o,o+1,o+9,o+1,o+10,o+9])
			var ar:=[];ar.resize(Mesh.ARRAY_MAX);ar[Mesh.ARRAY_VERTEX]=v;ar[Mesh.ARRAY_NORMAL]=no;ar[Mesh.ARRAY_INDEX]=ix;var am:=ArrayMesh.new();am.add_surface_from_arrays(Mesh.PRIMITIVE_TRIANGLES,ar);var mi:=MeshInstance3D.new();mi.mesh=am;mi.material_override=m;mi.cast_shadow=GeometryInstance3D.SHADOW_CASTING_SETTING_OFF;mi.extra_cull_margin=6.;add_child(mi)
func edges()->void:
	if not j.has("edge"):return
	var inside:bool=j.kind=="inside";var walls:bool=j.border=="wall";var style:=0.
	if inside:style=2.
	elif id in["d4","d5"]:style=1.
	var hw:=(2.7 if inside else 3.3) if walls else 0.;var down:=.5 if walls else 5.
	var V:PackedVector3Array=[];var U:PackedVector2Array=[];var C:PackedColorArray=[];var ix:PackedInt32Array=[]
	var quad:=func(a:Vector3,b:Vector3,c:Vector3,d:Vector3,ua:Vector2,ub:Vector2,uc:Vector2,ud:Vector2,ca:Color,cb:Color,cc:Color,cd:Color)->void:
		var o:=V.size();V.append_array([a,b,c,d]);U.append_array([ua,ub,uc,ud]);C.append_array([ca,cb,cc,cd]);ix.append_array([o,o+1,o+2,o,o+2,o+3])
	for pl in j.edge:
		var n:int=pl.size()
		if n<3:continue
		var P:PackedVector2Array=[];for q in pl:P.append(Vector2(q[0],q[1]))
		var closed:=P[0].distance_to(P[n-1])<.3;var N:=[]   # outward normal of each segment
		for i in n-1:
			var d:=P[i+1]-P[i];var nn:=Vector2(d.y,-d.x).normalized();var mid:=(P[i]+P[i+1])*.5
			if raw(mid.x+nn.x*.6,mid.y+nn.y*.6)<raw(mid.x-nn.x*.6,mid.y-nn.y*.6):nn=-nn
			N.append(nn)
		var H:=[]   # caves: how high the wall may stand at each corner before it hides floor that lies behind it
		if walls and style<.5:
			for i in n:
				var i0:=(i-1+n-1)%(n-1);var i1:=i%(n-1);var nv:Vector2=N[i1] if not closed and i==0 else N[i0] if not closed and i==n-1 else (N[i0]+N[i1]).normalized()
				var h:=hw*clampf((.02-nv.y)/.42,0.,1.);var u:=.2
				while u<h:
					if raw(P[i].x+nv.x*.45,P[i].y+nv.y*.45-u*1.376)<-.15:h=maxf(0.,u-.35);break
					u+=.2
				H.append(h)
			for r in 2:   # no sudden steps
				var K:=H.duplicate()
				for i in n:
					var a0:float=H[(i-1+n-1)%(n-1)] if closed or i>0 else H[i];var a1:float=H[(i+1)%(n-1)] if closed or i<n-1 else H[i];K[i]=minf(H[i],(a0+H[i]*2.+a1)*.25)
				H=K
		var L:=0.
		for i in n-1:
			var a:=P[i];var b:=P[i+1];var l:=a.distance_to(b)
			if l<.01:continue
			var na:Vector2=N[i];var nb:Vector2=N[i]
			if i>0 or closed:na=(N[i]+N[(i-1+n-1)%(n-1)]).normalized()
			if i<n-2 or closed:nb=(N[i]+N[(i+1)%(n-1)]).normalized()
			var nn:Vector2=N[i];var ha:=hw;var hb:=hw
			if walls:
				if style>0.:
					if nn.y>.3:ha=0.;hb=0.
					elif absf(nn.x)>.5:   # a side wall that would stand in front of floor: leave it out
						var mx:=(a.x+b.x)*.5+nn.x*.35;var mz:=minf(a.y,b.y)
						for dz in[.8,1.8,2.8]:if raw(mx,mz-dz)<-.05:ha=0.;hb=0.;break
				else:ha=H[i];hb=H[i+1]
			var li:=clampf(.5-nn.x*.5,0.,1.);var c0:=Color(li,0,0);var ks:=int(ceil(l/2.))
			for k in ks:   # short pieces
				var f0:=float(k)/ks;var f1:=float(k+1)/ks;var p:=a.lerp(b,f0);var q:=a.lerp(b,f1);var h0:=lerpf(ha,hb,f0);var h1:=lerpf(ha,hb,f1);var u0:=L+l*f0;var u1:=L+l*f1;if style>.5 and style<1.5 and h0>.4 and (_hides(p,nn,h0) or _hides(q,nn,h0) or _hides((p+q)*.5,nn,h0)):h0=.34;h1=.34
				var n0:=na.lerp(nb,f0);var n1:=na.lerp(nb,f1)
				var lp:=Color(li,0,0);quad.call(Vector3(p.x-n0.x*.6,-.03,p.y-n0.y*.6),Vector3(q.x-n1.x*.6,-.03,q.y-n1.y*.6),Vector3(q.x,-.03,q.y),Vector3(p.x,-.03,p.y),Vector2(u0,-.4),Vector2(u1,-.4),Vector2(u1,-.01),Vector2(u0,-.01),lp,lp,lp,lp)   # a lip under the rim, so no dark gap shows
				if h0>.05 or h1>.05:
					quad.call(Vector3(p.x,0,p.y),Vector3(q.x,0,q.y),Vector3(q.x,h1,q.y),Vector3(p.x,h0,p.y),Vector2(u0,0),Vector2(u1,0),Vector2(u1,h1),Vector2(u0,h0),c0,c0,c0,c0)
					var cw:=.45 if inside else 1.6;var o0:=p+n0*cw*(1. if style>.5 else clampf(h0/1.3,0.,1.));var o1:=q+n1*cw*(1. if style>.5 else clampf(h1/1.3,0.,1.));var cp:=Color(li,1,0);quad.call(Vector3(p.x,h0,p.y),Vector3(q.x,h1,q.y),Vector3(o1.x,h1,o1.y),Vector3(o0.x,h0,o0.y),Vector2(u0,0),Vector2(u1,0),Vector2(u1,1),Vector2(u0,1),cp,cp,cp,cp)
				if nn.y>-.15 and (not walls or h0<.6):
					var c1:=Color(li*.6,0,1);quad.call(Vector3(p.x,0,p.y),Vector3(q.x,0,q.y),Vector3(q.x,-down,q.y),Vector3(p.x,-down,p.y),Vector2(u0,-.01),Vector2(u1,-.01),Vector2(u1,-down),Vector2(u0,-down),c0,c0,c1,c1)
			L+=l
	if V.is_empty():return
	var ar:=[];ar.resize(Mesh.ARRAY_MAX);ar[Mesh.ARRAY_VERTEX]=V;ar[Mesh.ARRAY_TEX_UV]=U;ar[Mesh.ARRAY_COLOR]=C;ar[Mesh.ARRAY_INDEX]=ix;var am:=ArrayMesh.new();am.add_surface_from_arrays(Mesh.PRIMITIVE_TRIANGLES,ar)
	var m:=ShaderMaterial.new();m.shader=load("res://shaders/rock.gdshader");var rc:=PackedColorArray();for c in look.r:rc.append(Color.html(c))
	m.set_shader_parameter("r_col",rc);m.set_shader_parameter("noise",tex("res://art/ground.png"));m.set_shader_parameter("noisel",tex("res://art/ground.png"));m.set_shader_parameter("void_c",Color.html(look.void));m.set_shader_parameter("style",style)
	var mi:=MeshInstance3D.new();mi.mesh=am;mi.material_override=m;mi.cast_shadow=GeometryInstance3D.SHADOW_CASTING_SETTING_OFF;add_child(mi)
## would a wall here, seen from the south, stand in front of floor?
func _hides(p:Vector2,nv:Vector2,h:float)->bool:
	var u:=.3
	while u<h:
		if raw(p.x+nv.x*.45,p.y+nv.y*.45-u*1.376)<-.15:return true
		u+=.3
	return false
static func flora(ar:int)->Dictionary:   ## all plants of an area in one picture
	var key:="flora%d"%ar
	if atlas_c.has(key):return atlas_c[key]
	var inf:Dictionary=JSON.parse_string(FileAccess.get_file_as_string("res://art/flora/info%d.json"%ar));var im:=Image.create(2048,2048,false,Image.FORMAT_RGBA8);var x:=2;var y:=2;var rh:=0;var r:={}
	for n in inf:
		var i:=Image.new();i.load_png_from_buffer(FileAccess.get_file_as_bytes("res://art/flora/%s.png"%n));i.convert(Image.FORMAT_RGBA8)
		if x+i.get_width()+2>2048:x=2;y+=rh+2;rh=0
		im.blit_rect(i,Rect2i(Vector2i.ZERO,i.get_size()),Vector2i(x,y));r[n]=[x,y,int(inf[n][0]),int(inf[n][1]),int(inf[n][2]),int(inf[n][3])];x+=i.get_width()+2;rh=maxi(rh,i.get_height())
	var o:={"tex":ImageTexture.create_from_image(im),"s":r,"im":im};atlas_c[key]=o;return o
## which tree stands here: 0 to 2 the old ones, 3 young, 4 tall, 5 wide, 6 half bare. The same spot always gets the same
static func kind_(i:int,x:float,z:float,border:bool)->int:
	var h:=absi(hash(Vector3i(i,int(x*50.),int(z*50.))))%100
	if border:return h%3 if h<56 else 3 if h<66 else 4 if h<84 else 5 if h<97 else 6
	return h%3 if h<34 else 3 if h<52 else 4 if h<66 else 5 if h<84 else 6
static func add_sprite(A:Array,s:Array,x:float,z:float,flip:bool,sway:float,big:=1.)->void:
	var px:=Stage.PX*.5*big;var ca:=cos(Stage.PITCH);var sa:=sin(Stage.PITCH);var o:int=A[0].size();var l:float=-s[4]*px;var r:float=(s[2]-s[4])*px
	if flip:l=-(s[2]-s[4])*px;r=s[4]*px
	var top:float=s[5]*px/ca;var low:float=(s[3]-s[5])*px/sa;var u0:float=s[0]/2048.;var u1:float=(s[0]+s[2])/2048.
	if flip:var t:=u0;u0=u1;u1=t
	var v0:float=s[1]/2048.;var v1:float=(s[1]+s[5])/2048.;var v2:float=(s[1]+s[3])/2048.
	px=Stage.PX*.5;x=roundf(x/px)*px;z=roundf(z*sa/px)*px/sa;var hy:=.09*sa;var hz:=.09*ca   # the foot lies a little nearer to the eye than the ground, or the two would flicker
	A[0].append_array([Vector3(x+l,top,z),Vector3(x+r,top,z),Vector3(x+l,hy,z+hz),Vector3(x+r,hy,z+hz),Vector3(x+l,hy,z+low+hz),Vector3(x+r,hy,z+low+hz)])
	A[1].append_array([Vector2(u0,v0),Vector2(u1,v0),Vector2(u0,v1),Vector2(u1,v1),Vector2(u0,v2),Vector2(u1,v2)])
	for i in 6:A[2].append(Vector2(x,z));A[3].append(Color(sway if i<2 else 0.,0,0))
	A[4].append_array([o,o+1,o+3,o,o+3,o+2,o+2,o+3,o+5,o+2,o+5,o+4])
static func sprite_mesh(A:Array)->ArrayMesh:
	var ar:=[];ar.resize(Mesh.ARRAY_MAX);ar[Mesh.ARRAY_VERTEX]=PackedVector3Array(A[0]);ar[Mesh.ARRAY_TEX_UV]=PackedVector2Array(A[1]);ar[Mesh.ARRAY_TEX_UV2]=PackedVector2Array(A[2]);ar[Mesh.ARRAY_COLOR]=PackedColorArray(A[3]);ar[Mesh.ARRAY_INDEX]=PackedInt32Array(A[4]);var am:=ArrayMesh.new();am.add_surface_from_arrays(Mesh.PRIMITIVE_TRIANGLES,ar);return am
func plants()->void:
	var f:=FileAccess.get_file_as_bytes("res://data/maps/%s.trees"%id).to_float32_array()
	if f.is_empty():return
	var ar:=int(j.area);var fl:=flora(ar);var ch:={}
	for i in f.size()/4:
		var k:=int(f[i*4]);var x:=f[i*4+1];var z:=f[i*4+2];var c:=Vector2i(floori(x/22.),floori(z/16.))
		if not ch.has(c):ch[c]=[[],[],[],[],[]]
		var sp:Array=fl.s["tree%d_%d"%[ar,kind_(i,x,z,j.border=="trees")]] if k<10 else fl.s["s%d_%d"%[ar,k]];var big:=.88+.26*fposmod(sin(x*12.9+z*78.2)*437.5,1.) if k<10 else 1.
		add_sprite(ch[c],sp,x,z,f[i*4+3]>.5,1. if k<10 else .35 if k<20 else .7,big)
		if k<10 and (j.border!="trees" or raw(x,z)<-.4):solid_box(x,z,.4,.34,0.)
		cover_add(sp,x,z,f[i*4+3]>.5,big)
	var m:=ShaderMaterial.new();m.shader=load("res://shaders/sprite.gdshader");m.set_shader_parameter("tex",fl.tex)
	for c in ch:
		var mi:=MeshInstance3D.new();mi.mesh=sprite_mesh(ch[c]);mi.material_override=m;mi.cast_shadow=GeometryInstance3D.SHADOW_CASTING_SETTING_OFF;mi.extra_cull_margin=6.;add_child(mi)
## things that lie about have many shapes: the same place always gets the same one, and neighbors get different ones
var last_v:={}
func look_(n:String,x:float,z:float,sc:float)->String:
	if j.kind=="inside":return n
	var a:=int(j.area);var h:=int(absf(sin(x*12.99+z*78.23)*43758.))%97;var L:=[]
	if n.begins_with("boulder"):
		for i in 5:L.append("%s_%d"%[n,i])
		if a==2 and h%4==0:L=["cairn_0","bush_0","cairn_1","bush_1"]
		if a==6:
			L=[];for i in 4:L.append("pitrock%d"%i)
			if h%5==0:L=["starbit_0","starbit_1"]
	elif n=="snag" or n=="log":
		for i in 4:L.append("%s%d_%d"%[n,a if n=="snag" and a in[1,2,4] or a in[1,2] else 1,i])
	elif n=="post" and not is_equal_approx(sc,1.) and a==2:L=["cairn_0","bush_0","cairn_1","bush_1"]
	if L.is_empty():return n
	var i:=h%L.size();if last_v.get(n,-1)==i:i=(i+1+h%maxi(1,L.size()-1))%L.size()
	last_v[n]=i;return L[i]
func prop(n:String,x:float,z:float,yaw:=0.,sc:=1.,hit:=true,mat:ShaderMaterial=null)->MeshInstance3D:
	var mi:=MeshInstance3D.new();var h:=Bank.model("prop/"+n)
	if h.is_empty():return mi
	mi.mesh=Bank.mesh([["prop/"+n,"a"]],false);mi.material_override=mat if mat else prop_mat;mi.position=Vector3(x,.012 if n in["seal","bridge","web"] else 0.,z);mi.rotation.y=deg_to_rad(yaw);mi.scale=Vector3.ONE*sc*Bank.U*(1. if h.get("unit",1.)==1. else 1.);mi.set_meta("n",n);add_child(mi);props.append(mi);mi.extra_cull_margin=5.
	var c=h.get("col",0)
	if hit and n=="arch":   # you walk through under it: only the two trunks are solid
		var ya_:=deg_to_rad(yaw)
		for q in[-1.84,1.84]:solid_box(x+cos(ya_)*q*sc,z-sin(ya_)*q*sc,.26*sc,.24*sc,ya_)
	elif hit and n not in["bridge","seal","web"]:
		var hx:=0.;var hz:=0.
		if c is Array:hx=c[0];hz=c[1]
		else:hx=c;hz=-1.
		if hx>0.:mi.set_meta("solid",solid_box(x,z,hx*.04*sc,hz*.04*sc if hz>0. else -1.,deg_to_rad(yaw)))
	if n.begins_with("smithy"):for q in[-5.4,-1.84,1.84,5.4]:solid_box(x+q,z+2.24,.2,.2,0.)   # the posts in front
	if n=="bridge":   # nobody walks through the railing
		var ya:=deg_to_rad(yaw)
		for q in[-1.6,1.6]:solid_box(x+sin(ya)*q,z+cos(ya)*q,3.5,.16,ya)
	if FLAMES.has(n):
		var gl:=glow(0,0,2.6,Color("ffb055"),.035,.22);remove_child(gl);mi.add_child(gl);gl.scale=Vector3.ONE/Bank.U;gl.position=Vector3(0,1.,16. if n=="hearth" else 6.);gl.set_meta("k",.22)
		for f in FLAMES[n]:
			var c_:=MeshInstance3D.new();c_.mesh=Bank.mesh([["prop/flame1","a"]],false);c_.material_override=mi.material_override;c_.position=Vector3(f[0],f[1],f[2]);c_.scale=Vector3.ONE*float(f[3]);c_.extra_cull_margin=5.;mi.add_child(c_);flames.append([c_,float(f[3]),1.,gl if f==FLAMES[n][0] else null])
	return mi
## fires that are lit: the flames lick and lean a little, and their light with them
const FLAMES:={"hearth":[[0,6,3,1.8],[-6,5,4,1.1],[6,5,4,1.]],"fire":[[0,4,0,2.1],[4.6,3,1,1.2],[-4.6,3,1.4,1.3]]}
var flames:=[];var fl_t:=0.
func _process(dt:float)->void:
	fl_t+=dt
	if fl_t<.075 or flames.is_empty():return
	fl_t=0.
	for i in range(flames.size()-1,-1,-1):
		var f:Array=flames[i]
		if not is_instance_valid(f[0]) or f[0].is_queued_for_deletion():flames.remove_at(i);continue
		var n:MeshInstance3D=f[0];f[2]=lerpf(f[2],randf_range(.74,1.26),.5);n.scale=Vector3(f[1]*(1.12-(f[2]-1.)*.5),f[1]*f[2],f[1]);n.rotation.z=lerpf(n.rotation.z,randf_range(-.24,.24),.45)
		if f[3] and is_instance_valid(f[3]):
			(f[3].material_override as ShaderMaterial).set_shader_parameter("k",.22+(f[2]-1.)*.34)
			if randf()<.035*60.*get_process_delta_time() and G.fx and G.player and G.player.is_inside_tree():G.fx.rise(n.global_position+Vector3(0,.3,.1),1,Color("ffb050"),.12,.9)
## doors that swing: they stop you while they are shut
var leafs:={}
func leaf(k:String,n:String,x:float,z:float,yaw:float,sc:float,deg:float,open:=false)->MeshInstance3D:
	var mi:=prop(n,x,z,yaw,sc,false);var w:=.86*sc;var a:=deg_to_rad(yaw);var D:={"node":mi,"yaw":yaw,"deg":deg,"open":open,"mid":Vector3(x+cos(a)*w,0,z-sin(a)*w),"box":solid_box(x+cos(a)*w,z-sin(a)*w,w,.12,a)};leafs[k]=D
	if open:unsolid(D.box);mi.rotation.y=deg_to_rad(yaw+deg)
	return mi
func swing(k:String,sound:="open",t:=1.1,keep:=true)->void:
	if not leafs.has(k) or leafs[k].open:return
	var D:Dictionary=leafs[k];D.open=true;unsolid(D.box)
	if keep:G.S.flags["leaf_%s_%s"%[id,k]]=true
	if sound!="":G.audio.play(sound)
	var tw:Tween=D.node.create_tween();tw.tween_property(D.node,"rotation:y",deg_to_rad(D.yaw+D.deg),t).set_trans(Tween.TRANS_BACK).set_ease(Tween.EASE_OUT)
func drop_prop(mi:MeshInstance3D)->void:
	if mi==null or not is_instance_valid(mi):return
	if mi.has_meta("solid"):unsolid(mi.get_meta("solid"))
	props.erase(mi);mi.queue_free()
func find(n:String,x:=0.,z:=0.,far:=1e9)->MeshInstance3D:
	var b:MeshInstance3D=null
	for p in props:
		if p.get_meta("n")==n:
			var d:=Vector2(p.position.x-x,p.position.z-z).length()
			if d<far:far=d;b=p
	return b
## a glow on the ground and around a lamp
func glow(x:float,z:float,r:float,c:Color,y:=.03,k:=.42)->MeshInstance3D:
	var mi:=MeshInstance3D.new();var p:=PlaneMesh.new();p.size=Vector2(r*2,r*2);p.subdivide_width=3;p.subdivide_depth=3;mi.mesh=p;var m:=ShaderMaterial.new();m.shader=glow_sh;m.set_shader_parameter("col",c);m.set_shader_parameter("k",k);mi.material_override=m;mi.position=Vector3(x,y,z);mi.cast_shadow=GeometryInstance3D.SHADOW_CASTING_SETTING_OFF;mi.extra_cull_margin=5.;add_child(mi);return mi
# ---- walking
## where there is only air past the edge, nothing may stand on it
func ashore(n:String,p:Vector2)->Vector2:
	if j.border!="drop" and n!="tableset" or n in["bridge","post"]:return p
	var want:=-3.4 if n.begins_with("house") or n.begins_with("shop") else -1.5 if n in["tableset","stoneh"] or n.begins_with("boulder") else -.6
	if raw(p.x,p.y)<=want:return p
	for i in 50:
		if raw(p.x,p.y)<=want:break
		var g:=Vector2(raw(p.x+.6,p.y)-raw(p.x-.6,p.y),raw(p.x,p.y+.6)-raw(p.x,p.y-.6))
		if g.length()<.01:break
		p-=g.normalized()*.4
	return p
func raw(x:float,z:float)->float:   ## meters to the edge of the walkable ground, negative inside
	var fx:=clampf((x+gw/2)*2,0,nx-1.001);var fz:=clampf((z+gh/2)*2,0,nz-1.001);var ix:=int(fx);var iz:=int(fz);var tx:=fx-ix;var tz:=fz-iz;var o:=iz*nx+ix
	return (lerpf(lerpf(sd[o],sd[o+1],tx),lerpf(sd[o+nx],sd[o+nx+1],tx),tz)-128.)/16.
func solid_box(x:float,z:float,hx:float,hz:float,yaw:=0.)->Dictionary:
	var s:={"x":x,"z":z,"hx":hx,"hz":hz,"c":cos(yaw),"s":sin(yaw),"on":true};solids.append(s);var r:=(hx if hz<0. else Vector2(hx,hz).length())+.8
	for a in range(floori((x-r)/4.),floori((x+r)/4.)+1):
		for b in range(floori((z-r)/4.),floori((z+r)/4.)+1):
			var k:=Vector2i(a,b)
			if not hash_c.has(k):hash_c[k]=[]
			hash_c[k].append(s)   # on a line of its own: every object counts, not only the first of its square
	_renet(s);return s
func unsolid(s:Dictionary)->void:s.on=false;_renet(s)
# ---- can you still be seen? Only when nothing of you shows do the things in front of you open up
var leaves:={}              ## pictures of plants that could stand in front of you, by the square they stand in
var hide_k:=0.;var hide_t:=0.;var hidden:=false
func cover_add(s:Array,x:float,z:float,flip:bool,big:=1.)->Dictionary:
	var e:={"s":s,"x":x,"z":z,"f":flip,"b":big};var k:=Vector2i(floori(x/6.),floori(z/6.))
	if not leaves.has(k):leaves[k]=[]
	leaves[k].append(e);return e
func cover_drop(e:Dictionary)->void:
	var k:=Vector2i(floori(e.x/6.),floori(e.z/6.));if leaves.has(k):leaves[k].erase(e)
func _covered(p:Vector3,L:Array,M:Array,im:Image)->bool:   ## does something lie between this point and the eye
	var sa:=sin(Stage.PITCH);var ca:=cos(Stage.PITCH);
	for e in L:
		var px:float=Stage.PX*.5*e.get("b",1.);var s:Array=e.s;var up:float=(e.z-p.z)/ca
		if up<=0.:continue
		var h:float=p.y+up*sa;var top:float=s[5]*px/ca
		if h>=top or h<0.:continue
		var u:float=(p.x-e.x)/px+(s[4] if not e.f else s[2]-s[4])
		if u<0. or u>=s[2]:continue
		if e.f:u=s[2]-1.-u
		if im.get_pixel(int(s[0]+u),int(s[1]+(1.-h/top)*s[5])).a>.5:return true
	for m in M:
		var iv:Transform3D=m[1];if m[0].intersect_ray(iv*p,(iv.basis*stage.back).normalized()):return true
	return false
func look_for(p:Vector3,dt:float)->void:
	hide_t-=dt
	if hide_t<=0.:
		hide_t=.07;var L:=[];var M:=[];var c:=Vector2i(floori(p.x/6.),floori(p.z/6.))
		for a in range(-1,2):for b in range(0,3):L.append_array(leaves.get(c+Vector2i(a,b),[]))
		for q in props:
			if not is_instance_valid(q) or q.position.z<=p.z+.35 or q.position.z>p.z+14. or q.mesh==null:continue
			var bb:AABB=q.global_transform*q.mesh.get_aabb()
			if bb.intersects_ray(p+Vector3(0,.9,0),stage.back) or bb.grow(.5).intersects_ray(p+Vector3(0,.4,0),stage.back):
				if not tri_c.has(q.mesh):tri_c[q.mesh]=q.mesh.generate_triangle_mesh()
				if tri_c[q.mesh]:M.append([tri_c[q.mesh],q.global_transform.affine_inverse()])
		var seen_n:=0
		if L.is_empty() and M.is_empty():seen_n=9
		else:
			var im:Image=flora(int(j.area)).im
			for y in[.2,.85,1.55]:for x in[-.2,0.,.2]:if not _covered(p+Vector3(x,y,0),L,M,im):seen_n+=1
		hidden=seen_n==0 or hidden and seen_n<=1
	hide_k=move_toward(hide_k,1. if hidden else 0.,dt*5.);RenderingServer.global_shader_parameter_set("hide_k",hide_k)
static var tri_c:={}
## distance to the nearest solid object and the way out of it
func near_solid(x:float,z:float,r:float)->Array:
	var best:=1e9;var out:=Vector2.ZERO
	for s in hash_c.get(Vector2i(floori(x/4.),floori(z/4.)),[]):
		if not s.on:continue
		var dx:float=x-s.x;var dz:float=z-s.z;var d:float;var n:Vector2
		if s.hz<0.:var l:=maxf(Vector2(dx,dz).length(),1e-4);d=l-s.hx;n=Vector2(dx,dz)/l
		else:
			var lx:float=dx*s.c-dz*s.s;var lz:float=dx*s.s+dz*s.c;var qx:float=absf(lx)-s.hx;var qz:float=absf(lz)-s.hz
			if qx<=0. and qz<=0.:
				if qx>qz:d=qx;n=Vector2(signf(lx),0)
				else:d=qz;n=Vector2(0,signf(lz))
			else:var v:=Vector2(maxf(qx,0.)*signf(lx),maxf(qz,0.)*signf(lz));d=v.length();n=v/maxf(d,1e-5)
			n=Vector2(n.x*s.c+n.y*s.s,-n.x*s.s+n.y*s.c)
		if d<best:best=d;out=n
	return [best,out]
func clear(x:float,z:float)->float:return minf(-raw(x,z),near_solid(x,z,0.)[0])
## moves a round body and lets it slide along walls and objects
func slide(p:Vector3,d:Vector2,r:float)->Vector3:
	var n:=maxi(1,int(ceil(d.length()/.25)));var x:=p.x;var z:=p.z
	for i in n:
		x+=d.x/n;z+=d.y/n
		for k in 3:
			var q:=near_solid(x,z,r);var hit:=false
			if q[0]<r:x+=q[1].x*(r-q[0]);z+=q[1].y*(r-q[0]);hit=true
			var e:=raw(x,z)
			if e>-r:
				var g:=Vector2(raw(x+.25,z)-raw(x-.25,z),raw(x,z+.25)-raw(x,z-.25));var gl:=g.length()
				if gl>.001:g/=gl;x-=g.x*(e+r);z-=g.y*(e+r);hit=true
			if not hit:break
	if raw(x,z)>.6:return p
	return Vector3(x,p.y,z)
func sees(a:Vector3,b:Vector3)->bool:   ## a straight free line
	var d:=Vector2(b.x-a.x,b.z-a.z);var l:=d.length();var n:=int(l/.45)+1
	for i in range(1,n):var t:=float(i)/n;if clear(a.x+d.x*t,a.z+d.y*t)<.05:return false
	return true
func spot(n:String)->Vector3:
	if spots.has(n):return Vector3(spots[n][0],0,spots[n][1])
	push_warning("no spot %s in %s"%[n,id]);return Vector3.ZERO
# ---- finding a way around corners. Three nets of points, one meter apart: for small bodies, for wide ones, and for
# ---- people who walk with you or ahead of you: those keep to the paths where there are any
var nets:={};var room_:PackedFloat32Array=[];var nw:=0;var nh:=0
## a straight line that is free for a body of this size, not only for a glance
func roomy(a:Vector3,b:Vector3,r:=.4)->bool:
	var d:=Vector2(b.x-a.x,b.z-a.z);var l:=d.length()
	if l<.05:return true
	var need:=minf(r,maxf(.05,minf(clear(a.x,a.z),clear(b.x,b.z))-.02));var n:=int(l/.4)+1
	for i in range(1,n):var t:=float(i)/n;if clear(a.x+d.x*t,a.z+d.y*t)<need:return false
	return true
func _room()->void:
	nw=int(gw)+2;nh=int(gh)+2;room_.resize(nw*nh)
	for y in nh:for x in nw:var p:=_np(Vector2i(x,y));room_[y*nw+x]=clear(p.x,p.y)
func _np(c:Vector2i)->Vector2:return Vector2(c.x-1-gw*.5+.5,c.y-1-gh*.5+.5)
func _nc(p:Vector3)->Vector2i:return Vector2i(clampi(roundi(p.x+gw*.5+.5),0,nw-1),clampi(roundi(p.z+gh*.5+.5),0,nh-1))
func net(k:String)->AStarGrid2D:
	if nets.has(k):return nets[k]
	if room_.is_empty():_room()
	var A:=AStarGrid2D.new();A.region=Rect2i(0,0,nw,nh);A.diagonal_mode=AStarGrid2D.DIAGONAL_MODE_ONLY_IF_NO_OBSTACLES;A.update();nets[k]=A;var r:float={"thin":.38,"wide":.82,"folk":.46}[k];var near_path:={}
	if k=="folk":
		for pl in j.get("paths",[]):
			for i in range(1,pl.size()):
				var a:=Vector2(pl[i-1][0],pl[i-1][1]);var b:=Vector2(pl[i][0],pl[i][1]);var n:=int(a.distance_to(b)/.5)+1
				for u in n+1:var q:=a.lerp(b,float(u)/n);var c:=_nc(Vector3(q.x,0,q.y));for dx in[-1,0,1]:for dy in[-1,0,1]:if absi(dx)+absi(dy)<2:near_path[c+Vector2i(dx,dy)]=true
	for y in nh:
		for x in nw:
			var c:=Vector2i(x,y);var v:=room_[y*nw+x]
			if v<r:A.set_point_solid(c)
			else:A.set_point_weight_scale(c,(1. if near_path.has(c) else 3.2) if not near_path.is_empty() else 1.+maxf(0.,r+.5-v)*1.2)   # a little away from the walls is better
	return A
func _renet(s:Dictionary)->void:   ## something was put down or taken away: look at the points around it again
	if room_.is_empty():return
	var r:float=(s.hx if s.hz<0. else Vector2(s.hx,s.hz).length())+1.6;var a:=_nc(Vector3(s.x-r,0,s.z-r));var b:=_nc(Vector3(s.x+r,0,s.z+r))
	for y in range(a.y,b.y+1):
		for x in range(a.x,b.x+1):
			var p:=_np(Vector2i(x,y));var v:=clear(p.x,p.y);room_[y*nw+x]=v
			for k in nets:nets[k].set_point_solid(Vector2i(x,y),v<{"thin":.38,"wide":.82,"folk":.46}[k])
func _open(A:AStarGrid2D,p:Vector3)->Vector2i:   ## the nearest free point of the net
	var c:=_nc(p);var b:=Vector2i(-1,-1);var bd:=1e9
	for r in[0,1,2,4]:
		for x in range(-r,r+1):
			for y in range(-r,r+1):
				var q:=c+Vector2i(x,y)
				if A.is_in_boundsv(q) and not A.is_point_solid(q):var w:=_np(q);var d:=Vector2(w.x-p.x,w.y-p.z).length();if d<bd and (r<2 or d<1.5 or sees(p,Vector3(w.x,0,w.y))):bd=d;b=q
		if b.x>=0:return b
	return b
## the way from a to b in short straight lines, or nothing. kind: how wide you are, and whether you like the paths
func route(a:Vector3,b:Vector3,r:=.4,folk:=false)->Array:
	var o:=[]
	for k in (["folk","thin"] if folk else ["wide","thin"] if r>.6 else ["thin"]):
		var A:=net(k);var s:=_open(A,a);var e:=_open(A,b)
		if s.x<0 or e.x<0:continue
		var P:=A.get_id_path(s,e,true)   # as near as you can get, when the last step is taken
		if P.is_empty():continue
		var L:=[]
		for c in P:var w:=_np(c);L.append(Vector3(w.x,0,w.y))
		var to:=b;if raw(b.x,b.z)<=0. and clear(b.x,b.z)>.05 or L.is_empty():L.append(to)
		# pull it straight, but on a path only over short pieces, so that the path stays under the feet
		var rr:float={"thin":.34,"wide":.72,"folk":.42}[k];var at:=a;var i:=0;var far:=5 if k=="folk" and not j.get("paths",[]).is_empty() else 14
		while i<L.size():
			var n:=i
			for q in range(mini(L.size()-1,i+far),i,-1):if roomy(at,L[q],rr):n=q;break
			at=L[n];o.append(at);i=n+1
		return o
	return o
var ways:={}
## which way to walk now to get to b. who: remembers its way until b has moved
func path_dir(a:Vector3,b:Vector3,around:=false,who:Object=null,r:=.4)->Vector3:
	var d:=b-a;d.y=0
	if d.length()<.3:return Vector3.ZERO
	if not around and roomy(a,b,minf(r,.4)):return d.normalized()
	var k:=who.get_instance_id() if who else hash(_nc(a) if room_.size()>0 else a);var w:Dictionary=ways.get(k,{})
	if w.is_empty() or w.b.distance_to(b)>1.5 or G.now-w.t>1.6 or w.L.is_empty():
		if ways.size()>80:ways.clear()
		w={"b":b,"t":G.now,"L":route(a,b,r,who is Npc)};ways[k]=w
	while w.L.size()>1 and (Vector2(w.L[0].x-a.x,w.L[0].z-a.z).length()<.55 or roomy(a,w.L[1],r*.85)):w.L.pop_front()
	if w.L.is_empty():return d.normalized()
	var v:Vector3=w.L[0]-a;v.y=0.;return v.normalized() if v.length()>.05 else d.normalized()
