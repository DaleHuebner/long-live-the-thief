class_name Stage extends Node
## Draws the 3D world at the size of the screen with smooth edges. The switch "Big pixels" in the settings draws it small and shows it larger.
const PITCH:=deg_to_rad(36.)
const PX:=.04/1.5   ## one point of the old look, all sizes in the game are counted in these
var px:=PX          ## one point as it is drawn now
var rz:=1           ## how many points of the screen one drawn point covers
var pixels:=false:
	set(v):
		if v!=pixels:pixels=v;fit()
var vp:SubViewport
var cam:Camera3D
var sun:DirectionalLight3D
var show:TextureRect
var layer:CanvasLayer
var sky:MeshInstance3D
var sky_mat:ShaderMaterial
var focus:=Vector3.ZERO      ## where the camera looks, on the ground
var zoom_f:=2
const NEAR:=.85;const FAR:=1.4;const VIEW:=1.15   ## how much of the land is seen: 1 is what it was up to version 1.7
var view:=VIEW;var view_to:=VIEW
var gfx:=2:   ## 0 low, 1 medium, 2 high
	set(v):
		if v!=gfx:gfx=v;plain=0;slow=0.;fit()
var aa:=1:   ## anti-aliasing: 0 off, 1 normal, 2 best
	set(v):
		if v!=aa:aa=v;plain=0;slow=0.;fit()
var fogged:=true
var haze:=.2   ## how much the far ground fades when it is flat
var shake:=0.;var calm:=1.
var up:=Vector3(0,cos(PITCH),-sin(PITCH))
var back:=Vector3(0,sin(PITCH),cos(PITCH))
var t:=0.
var full:=true   ## the look with lamps, shine and bumps: Medium and High, as long as the computer keeps up
var post:MeshInstance3D;var ao:MeshInstance3D;var post_m:ShaderMaterial;var ao_m:ShaderMaterial;var grade_m:ShaderMaterial
var lift:=.7
var base:=540
func _init()->void:
	vp=SubViewport.new();vp.render_target_update_mode=SubViewport.UPDATE_ALWAYS;vp.msaa_3d=Viewport.MSAA_DISABLED;vp.handle_input_locally=false;vp.own_world_3d=true;add_child(vp)
	cam=Camera3D.new();cam.projection=Camera3D.PROJECTION_ORTHOGONAL;cam.keep_aspect=Camera3D.KEEP_HEIGHT;cam.near=4.;cam.far=70.;cam.rotation=Vector3(-PITCH,0,0);vp.add_child(cam)
	sun=DirectionalLight3D.new();sun.shadow_enabled=true;sun.directional_shadow_mode=DirectionalLight3D.SHADOW_ORTHOGONAL;sun.directional_shadow_max_distance=62.;sun.light_energy=1.;sun.shadow_bias=.06;sun.shadow_normal_bias=1.2;sun.light_angular_distance=0.;sun.shadow_blur=0.
	sun.look_at_from_position(Vector3(-.40,.80,.52),Vector3.ZERO);vp.add_child(sun)
	var we:=WorldEnvironment.new();var e:=Environment.new();e.background_mode=Environment.BG_COLOR;e.background_color=Color(.04,.04,.08);e.ambient_light_source=Environment.AMBIENT_SOURCE_DISABLED;we.environment=e;vp.add_child(we)
	sky=MeshInstance3D.new();var q:=QuadMesh.new();q.size=Vector2(1,1);sky.mesh=q;sky.extra_cull_margin=16384.;sky_mat=ShaderMaterial.new();sky_mat.shader=load("res://shaders/sky.gdshader");sky.material_override=sky_mat;sky_mat.render_priority=-100;cam.add_child(sky);sky.position=Vector3(0,0,-30)
	post=MeshInstance3D.new();var pq:=QuadMesh.new();pq.size=Vector2(1,1);post.mesh=pq;post.extra_cull_margin=16384.;post_m=ShaderMaterial.new();post_m.shader=load("res://shaders/post.gdshader");post_m.render_priority=127;post.material_override=post_m;post.cast_shadow=GeometryInstance3D.SHADOW_CASTING_SETTING_OFF;cam.add_child(post);post.position=Vector3(0,0,-6)
	ao=post.duplicate();ao_m=ShaderMaterial.new();ao_m.shader=load("res://shaders/ao.gdshader");ao_m.render_priority=-90;ao.material_override=ao_m;cam.add_child(ao);ao.position=Vector3(0,0,-60)
	layer=CanvasLayer.new();layer.layer=0;add_child(layer);show=TextureRect.new();show.texture_filter=CanvasItem.TEXTURE_FILTER_NEAREST;show.stretch_mode=TextureRect.STRETCH_SCALE;show.expand_mode=TextureRect.EXPAND_IGNORE_SIZE;layer.add_child(show);grade_m=ShaderMaterial.new();grade_m.shader=load("res://shaders/grade.gdshader");show.material=grade_m
func _ready()->void:
	show.texture=vp.get_texture();get_window().size_changed.connect(fit);fit()
func fit()->void:
	var w:Vector2=get_window().size;zoom_f=maxi(1,int(round(w.y/base)));rz=zoom_f if pixels else 1 if aa>0 and gfx>1 and plain==0 else maxi(1,roundi(w.y/1250.));if (plain>3 or gfx==0) and not pixels:rz=mini(rz*2,zoom_f)
	px=PX*rz/zoom_f*view;full=gfx>0 and plain<2 and not pixels
	var s:=Vector2i(ceili(w.x/rz)+4,ceili(w.y/rz)+4);vp.size=s;cam.size=s.y*px;vp.msaa_3d=Viewport.MSAA_DISABLED if pixels or plain>2 or gfx==0 or aa==0 else Viewport.MSAA_2X if gfx==1 else Viewport.MSAA_4X;sun.shadow_enabled=gfx>0
	show.texture_filter=CanvasItem.TEXTURE_FILTER_LINEAR if (rz>1 or aa>0) and not pixels else CanvasItem.TEXTURE_FILTER_NEAREST;sun.shadow_blur=0. if pixels else 1.
	vp.scaling_3d_scale=clampf((3240. if aa>1 else 2164.)/s.y,1.,2.) if gfx>1 and plain==0 and not pixels and aa>0 else 1.   # High draws at up to twice the size, Normal never more points than 4K has
	if aa==1 and vp.scaling_3d_scale>1.4:vp.msaa_3d=Viewport.MSAA_2X
	grade_m.set_shader_parameter("aa",1. if aa>0 and not pixels and plain<2 else 0.)
	post.visible=full;ao.visible=full;show.material=grade_m if full else null
	RenderingServer.directional_soft_shadow_filter_set_quality(RenderingServer.SHADOW_QUALITY_HARD if pixels or gfx<2 else RenderingServer.SHADOW_QUALITY_SOFT_LOW)
	RenderingServer.global_shader_parameter_set("px_m",PX);RenderingServer.global_shader_parameter_set("px_k",float(rz)/zoom_f*view);RenderingServer.global_shader_parameter_set("soft",0. if pixels else 1.);RenderingServer.global_shader_parameter_set("hq",1. if full else 0.)
func _scale()->void:px=PX*rz/zoom_f*view;cam.size=vp.size.y*px;RenderingServer.global_shader_parameter_set("px_k",float(rz)/zoom_f*view)
func screen(p:Vector3)->Vector2:   ## window position of a world point
	var d:=p-center;var s:Vector2=vp.size;return (Vector2(d.x/px,-d.dot(up)/px)+s*.5)*rz+show.position
var center:=Vector3.ZERO
func ground_at(m:Vector2)->Vector3:   ## ground point under a window position
	var s:Vector2=vp.size;var q:=(m-show.position)/rz-s*.5;var u:=center.dot(up)-q.y*px;var z:=-u/sin(PITCH)
	return Vector3(center.x+q.x*px,0,z)
func place(dt:float)->void:
	ao_m.set_shader_parameter("px",px/vp.scaling_3d_scale)
	t+=dt
	if absf(view-view_to)>.0005:view=lerpf(view,view_to,1.-exp(-dt*9.));_scale()
	elif view!=view_to:view=view_to;_scale()
	var c:=focus+up*lift
	if shake>.001:c+=(Vector3(sin(t*71.)*shake,0,0)+up*sin(t*57.+1.)*shake)*calm;shake=maxf(0.,shake-dt*maxf(shake*7.,.12))
	var u:=c.x/px;var v:=c.dot(up)/px;var iu:=floorf(u);var iv:=floorf(v)
	center=Vector3(iu*px,0,0)+up*(iv*px);cam.position=center+back*34.+back*(c.dot(back))
	show.size=Vector2(vp.size)*rz;show.position=(Vector2(get_window().size)-show.size)*.5+Vector2(-(u-iu),(v-iv))*rz;show.position=show.position.round()
	var RS:=RenderingServer;RS.global_shader_parameter_set("fog_z",focus.z);RS.global_shader_parameter_set("fog_a",Vector4.ZERO if not fogged else Vector4(7.*view,16.*view,haze,0));RS.global_shader_parameter_set("time_s",fmod(t,1000.))
	var hz:=2.*sin(PITCH)+pow(sin(PITCH),2.)/(.0004*cos(PITCH));var k:=px/PX;var top:=(Vector3(0,0,focus.z).dot(up)+hz-iv*px)/PX
	sky_mat.set_shader_parameter("line_y",floorf(vp.size.y*k*.5-top)+1.);sky_mat.set_shader_parameter("scroll",Vector2(iu*k,-iv*k));_lamps();_watch(dt)
## the six nearest lamps and the colors of the place, for the shine on everything
func _lamps()->void:
	if not full:return
	grade_m.set_shader_parameter("night",show.modulate)
	var W=G.world;if W==null or not is_instance_valid(W) or W.look.is_empty():return
	var RS:=RenderingServer;var L:=[];RS.global_shader_parameter_set("cam_w",cam.global_position)
	for l in W.j.lights:
		var d:=Vector2(l[0]-focus.x,l[1]-focus.z).length()
		if d<22.*view:L.append([d,l])
	L.sort_custom(func(p,q):return p[0]<q[0])
	var s:Color=show.modulate;var dark:=clampf(1.25-s.get_luminance(),.30,1.) if fogged else .85   # at night the whole picture is tinted blue, the lamps are not
	for i in 6:
		if i>=L.size():RS.global_shader_parameter_set("lampc%d"%i,Vector4.ZERO);continue
		var l:Array=L[i][1];var c:=Color.html(str(l[3])).srgb_to_linear().lerp(Color.html(str(l[3])),.35);var far:=clampf((22.*view-L[i][0])/4.,0.,1.)
		RS.global_shader_parameter_set("lamp%d"%i,Vector4(l[0],1.35,l[1]+.35,float(l[2])*1.25+1.));RS.global_shader_parameter_set("lampc%d"%i,Vector4(c.r/maxf(s.r,.45),c.g/maxf(s.g,.45),c.b/maxf(s.b,.45),dark*far))
	if W==env_of:return
	env_of=W;var k:Dictionary=W.look;var open:bool=fogged;var lo:=Color.html(k.g[0]).darkened(.25);var ho:=Color.html(k.haze).lerp(Color.html(k.sun),.45) if open else Color.html(k.r[3]);var hi:=Color.html(k.shade).lerp(Color.html(k.sun),.15) if open else Color.html(k.r[1]).lerp(Color.html(k.shade),.35)
	RS.global_shader_parameter_set("env_lo",lo);RS.global_shader_parameter_set("env_ho",ho);RS.global_shader_parameter_set("env_hi",hi)
	var ms:=Color.html(k.g[3]).lerp(Color.html(k.g[1]),.35);ms.a={1:.75,2:.45,3:.35,4:.2,5:.35,6:.15}.get(int(W.j.area),.2) if W.j.kind!="inside" else 0.;RS.global_shader_parameter_set("moss_c",ms)
	grade_m.set_shader_parameter("cool",Color.html(k.shade));grade_m.set_shader_parameter("warm",Color.html(k.sun).lerp(Color(1,.9,.7),.5))
var env_of:World
var plain:=0;var slow:=0.   ## a computer that cannot keep up: 1 without the double size, 2 without the full look, 3 without edge smoothing, 4 with half the points
func _watch(dt:float)->void:
	if pixels or plain>3 or gfx==0 or t<8.:return
	if plain==0 and gfx<2:plain=1
	var most:=Engine.max_fps if Engine.max_fps>0 else 999
	slow=maxf(0.,slow+(dt if Engine.get_frames_per_second()<minf(45. if plain<3 else 32.,most*.75) else -dt*2.))
	if slow>4.:
		plain+=1;slow=0.;fit()
		if plain==1 and aa>0 and gfx>1 and G.in_game:G.ui.toast("The game was running slowly, so the anti-aliasing went down a step. You can choose it in the settings.")
		if plain==2 and G.in_game:G.ui.toast("The game was running slowly, so some light effects are off now. You can choose the graphics in the settings.")
