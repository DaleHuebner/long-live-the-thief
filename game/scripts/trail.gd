class_name Trail extends MeshInstance3D
## The light ribbon behind a blade.
var pts:=[]
var im:=ImmediateMesh.new()
static var shader:Shader
var mat:ShaderMaterial
var color:=Color("fff2c8")
var LIFE:=.13;var stars:=0.
func _init()->void:
	mesh=im;top_level=true
	if shader==null:
		shader=Shader.new();shader.code="shader_type spatial;render_mode unshaded,cull_disabled,shadows_disabled,world_vertex_coords;\n#include \"res://shaders/world.gdshaderinc\"\nuniform vec4 c:source_color=vec4(1.);uniform float stars=0.;void vertex(){}void fragment(){float a=UV.x*(.25+.75*UV.y);if(a<bayer(FRAGCOORD.xy)*.95+.04)discard;vec3 k=mix(c.rgb,vec3(1.),step(.8,UV.y)*step(.55,UV.x));if(stars>.5){k=mix(c.rgb*.35+vec3(.02,.01,.10),c.rgb,smoothstep(.25,.95,UV.x*.6+UV.y*.5));vec2 q=vec2(UV.x*9.+time_s*2.,UV.y*5.);vec2 i=floor(q);vec2 f=abs(fract(q)-.5)*2.;float s=1.-(pow(f.x,.6)+pow(f.y,.6));if(hash2(i)>.45&&s>.0)k=vec3(1.,.97,.86);if(UV.y>.93)k=vec3(1.,.95,1.);}ALBEDO=k;}"
	mat=ShaderMaterial.new();mat.shader=shader;material_override=mat;custom_aabb=AABB(Vector3(-500,-50,-500),Vector3(1000,100,1000))
func add(a:Vector3,b:Vector3,on:bool,dt:float)->void:
	for p in pts:p[2]-=dt/LIFE
	while not pts.is_empty() and pts[0][2]<=0.:pts.pop_front()
	if on:
		if not pts.is_empty():   # fill in between frames so that the ribbon stays round
			var q:Array=pts[-1];var n:=clampi(int(q[1].distance_to(b)/.18),1,8)
			for i in range(1,n):var u:=float(i)/n;pts.append([q[0].lerp(a,u),q[1].lerp(b,u),lerpf(q[2],1.,u)])
		pts.append([a,b,1.])
	im.clear_surfaces()
	if pts.size()<2:return
	mat.set_shader_parameter("c",color);mat.set_shader_parameter("stars",stars);im.surface_begin(Mesh.PRIMITIVE_TRIANGLE_STRIP)
	for p in pts:
		im.surface_set_uv(Vector2(p[2],0));im.surface_add_vertex(p[0]);im.surface_set_uv(Vector2(p[2],1));im.surface_add_vertex(p[1])
	im.surface_end()
