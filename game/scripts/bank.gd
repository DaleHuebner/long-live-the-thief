extends Node
## Loads the baked models and hands out materials.
var pal_img:Image
var pal_tex:ImageTexture
var prop_tex:ImageTexture
var info:Dictionary
var col:Dictionary
var cache:={}
var mesh_cache:={}
var toon:Shader
var line:Shader
const U:=0.04   ## meters per model unit
func _enter_tree()->void:
	toon=load("res://shaders/toon.gdshader");line=load("res://shaders/line.gdshader")
	pal_img=Image.new();pal_img.load_png_from_buffer(FileAccess.get_file_as_bytes("res://data/palette.png"))
	info=JSON.parse_string(FileAccess.get_file_as_string("res://data/palette.json"));col=info.pal
	for k in col:var x:=int(col[k]);var c:=pal_img.get_pixel(x,7);c.r8+=grain(k);pal_img.set_pixel(x,7,c)
	pal_tex=ImageTexture.create_from_image(pal_img);prop_tex=pal_tex
## How rough a material looks, 0 to 15: skin, hair, eyes and lights stay clean
const CLEAN:=["skin","face","lip","stub","hair","tache","beard","eye","white","lash","iris","shine","glow","g_","star","smile","blush","ink","brow","xhair","fade","buzz","gem","crystal","gal","nebula","glass","fog","ghost","veil","water","vshard","sky","sun","string","plantskin","maw","sap","fl0","fl1","fl2","fl3","lf0","lf1","lf2","bannerR","bannerG"]
const METAL:=["copper","gold","steel","dam","tung","vsteel","starm","tcube","brass","iron","aeth","dfrost","ember"]
static func grain(k:String)->int:
	if k.begins_with("starm"):return 7
	for q in CLEAN:if k.begins_with(q):return 0
	for q in METAL:if k.begins_with(q):return 7
	return 15 if k.contains("stone") or k.contains("wood") or k.contains("bark") or k.contains("roof") or k.contains("plank") or k.contains("thatch") or k.begins_with("slate") or k.begins_with("dirt") or k.begins_with("plaster") or k.begins_with("fur") or k.begins_with("hide") or k.begins_with("moss") else 6
func model(name:String)->Dictionary:
	if cache.has(name):return cache[name]
	var f:=FileAccess.open("res://data/mesh/"+name+".msh",FileAccess.READ)
	if f==null:push_error("no model "+name);return {}
	var h:Dictionary=JSON.parse_string(f.get_buffer(f.get_32()).get_string_from_utf8());h.base=f.get_position();h.file="res://data/mesh/"+name+".msh";h.arr={}
	var ps:PackedVector3Array=[];for p in h.bones.pos:ps.append(Vector3(p[0],p[1],p[2]))
	h.pos=ps;h.idx={}
	for i in h.bones.names.size():h.idx[h.bones.names[i]]=i
	cache[name]=h;return h
func part(name:String,p:String)->Array:
	var h:=model(name)
	if h.is_empty() or not h.parts.has(p):return []
	if h.arr.has(p):return h.arr[p]
	var d:Dictionary=h.parts[p];var f:=FileAccess.open(h.file,FileAccess.READ);f.seek(int(h.base)+int(d.off))
	var raw:=f.get_buffer(int(d.len)).decompress(int(d.raw),FileAccess.COMPRESSION_DEFLATE);var nv:=int(d.nv);var ni:=int(d.ni);var o:=0
	var v:=raw.slice(o,o+nv*12).to_vector3_array();o+=nv*12
	var n:=raw.slice(o,o+nv*12).to_vector3_array();o+=nv*12
	var uv:=raw.slice(o,o+nv*8).to_vector2_array();o+=nv*8
	var b:=raw.slice(o,o+nv*16).to_int32_array();o+=nv*16
	var w:=raw.slice(o,o+nv*16).to_float32_array();o+=nv*16
	var ix:=raw.slice(o,o+ni*4).to_int32_array()
	var a:=[v,n,uv,b,w,ix];h.arr[p]=a;return a
## Hair under a mage's hat, 1 to 6: what is above the brim goes away, and the rest is pulled in where the hat sits, so that it comes out from under it
const TIGHT:=[0.,7.0,7.25,7.0,7.0,7.0,7.0]   # how wide the hair may be right at the edge of the hat
var hatted:={}
func under_hat(name:String,p:String,a:Array,hat:int)->Array:
	var key:="%s%s%d"%[name,p,hat]
	if hatted.has(key):return hatted[key]
	var h:Array=model("player/heads").H;var H:=Vector3(h[0],h[1],h[2]);var v:PackedVector3Array=a[0].duplicate();var ix:PackedInt32Array=a[5];var up:=PackedByteArray();up.resize(v.size());var o:PackedInt32Array=[];var rin:float=TIGHT[hat];var flat:=hat==2 or hat==5
	var T:=Basis.IDENTITY if flat else Basis(Vector3.RIGHT,deg_to_rad(-10.))*Basis(Vector3.BACK,deg_to_rad(4.));var B:=T.inverse();var hb:=H+(Vector3(0,(.44 if hat==2 else .50)*7.5,-.2) if flat else Vector3(0,3.75,-.2))
	var rr:float={1:1.86,3:1.80,4:1.84,6:1.86}.get(hat,1.84)*7.3;var wv:float={1:.30,3:.24,4:.26,6:.24}.get(hat,.24)
	for i in v.size():
		var q:=B*(v[i]-hb);var r2:=q.x*q.x+q.z*q.z;var r:=sqrt(r2);var lift:=0. if flat else wv*cos(2.*atan2(q.z,q.x))*r2/(rr*rr)*4.-.0095*r2-.25
		var d:=lift-q.y;var y:=v[i].y-H.y;var skin:=6.45*sqrt(maxf(.06,1.-y*y/56.))   # d: how far below the hat, skin: how wide the head is here
		var w:=maxf(rin+maxf(d,0.)*.62-skin,.35);var k:=r-skin
		if k>0.:var s:=(skin+w*(1.-exp(-k/w)))/r;s=lerpf(s,1.,smoothstep(3.,9.,d));q.x*=s;q.z*=s;v[i]=hb+T*q
		up[i]=1 if d<-.9 else 0
	for i in range(0,ix.size(),3):
		if up[ix[i]]+up[ix[i+1]]+up[ix[i+2]]<1:o.append(ix[i]);o.append(ix[i+1]);o.append(ix[i+2])
	var b:=a.duplicate();b[0]=v;b[5]=o;hatted[key]=b;return b
var gone_:={}
func _gone(m:String,p:String)->void:   ## a part that a model should have: said once, so that a head can never go missing in silence again
	if gone_.has(m+":"+p) or model(m).is_empty():return
	gone_[m+":"+p]=true;push_error("no part %s in %s"%[p,m])
## One mesh out of several parts: list of [model, part]
func mesh(list:Array,skinned:=true)->ArrayMesh:
	var key:=str(list)+str(skinned)
	if mesh_cache.has(key):return mesh_cache[key]
	var v:PackedVector3Array=[];var n:PackedVector3Array=[];var uv:PackedVector2Array=[];var b:PackedInt32Array=[];var w:PackedFloat32Array=[];var ix:PackedInt32Array=[]
	var ls:=list.duplicate();var big:=func(q:Array)->int:return int(model(q[0]).parts[q[1]].ni) if model(q[0]).parts.has(q[1]) else 0
	ls.sort_custom(func(x,y):return big.call(x)>big.call(y))   # the largest part first: its triangles can be taken over as they are
	for q in ls:
		var a:=part(q[0],q[1])
		if a.is_empty():_gone(q[0],q[1]);continue
		if q.size()>2:a=under_hat(q[0],q[1],a,int(q[2]))
		var o:=v.size();v.append_array(a[0]);n.append_array(a[1]);uv.append_array(a[2])
		if skinned:b.append_array(a[3]);w.append_array(a[4])
		if o==0:ix=a[5].duplicate()
		else:
			var src:PackedInt32Array=a[5];var m:=ix.size();ix.resize(m+src.size())
			for i in src.size():ix[m+i]=src[i]+o
	if v.is_empty():return null
	var arr:=[];arr.resize(Mesh.ARRAY_MAX);arr[Mesh.ARRAY_VERTEX]=v;arr[Mesh.ARRAY_NORMAL]=n;arr[Mesh.ARRAY_TEX_UV]=uv;arr[Mesh.ARRAY_INDEX]=ix
	if skinned:arr[Mesh.ARRAY_BONES]=b;arr[Mesh.ARRAY_WEIGHTS]=w
	arr[Mesh.ARRAY_CUSTOM0]=v.to_byte_array().to_float32_array()   # where each point sits when the thing stands still, for the roughness
	var am:=ArrayMesh.new();am.add_surface_from_arrays(Mesh.PRIMITIVE_TRIANGLES,arr,[],{},Mesh.ARRAY_CUSTOM_RGB_FLOAT<<Mesh.ARRAY_FORMAT_CUSTOM0_SHIFT);mesh_cache[key]=am;return am
func material(pal:Texture2D=null,outline:=true)->ShaderMaterial:
	var m:=ShaderMaterial.new();m.shader=toon;m.set_shader_parameter("pal",pal if pal else pal_tex);m.set_shader_parameter("prop",prop_tex);m.set_shader_parameter("kinds",World.tex("res://data/kinds.png"))
	if outline:
		var l:=ShaderMaterial.new();l.shader=line;l.set_shader_parameter("pal",pal if pal else pal_tex);l.set_shader_parameter("prop",prop_tex);m.next_pass=l
	return m
## Copy of the color table with some ramps changed: {name: [5 colors]}
func palette(ch:Dictionary)->ImageTexture:
	var im:Image=pal_img.duplicate()
	for n in ch:
		if not col.has(n):continue
		var x:=int(col[n]);var r:Array=ch[n]
		for i in 7:
			var t:=i/6.*(r.size()-1);var k:=mini(int(t),maxi(r.size()-2,0));var c:Color=Color.html(r[k])
			if r.size()>1:c=c.lerp(Color.html(r[k+1]),t-k)
			im.set_pixel(x,i,c)
		im.set_pixel(x,8,Color.html(r[0]).lerp(Color.html("17111f"),.7))
	return ImageTexture.create_from_image(im)
