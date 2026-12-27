extends Node
## Test view: draws models from several sides into a picture.
var a:Dictionary
func setup(x:Dictionary)->Node:a=x;return self
func _ready()->void:
	var list:Array=[]   # "player/melee_1:helm+chest,..."
	for s in str(a.view).split(","):list.append(s)
	var yaws:Array=Array(str(a.get("yaw","-35,0,90,180")).split(",")).map(func(q):return float(q));var S:=float(a.get("scale","1.5"));var cw:=int(a.get("cw","110"));var ch:=int(a.get("ch","130"));var pitch:=float(a.get("pitch","40"))
	var vp:=SubViewport.new();vp.size=Vector2i(cw*yaws.size(),ch*list.size());vp.render_target_update_mode=SubViewport.UPDATE_ALWAYS;vp.own_world_3d=true;add_child(vp)
	var env:=WorldEnvironment.new();env.environment=Environment.new();env.environment.background_mode=Environment.BG_COLOR;env.environment.background_color=Color(.48,.5,.54);vp.add_child(env)
	var cam:=Camera3D.new();cam.projection=Camera3D.PROJECTION_ORTHOGONAL;cam.size=vp.size.y/S*Bank.U;cam.rotation_degrees=Vector3(-pitch,0,0);cam.far=400;vp.add_child(cam);cam.position=cam.basis.z*100
	RenderingServer.global_shader_parameter_set("px_m",Bank.U/S)
	var sun:=DirectionalLight3D.new();vp.add_child(sun);sun.look_at_from_position(Vector3(-.45,.85,.42),Vector3.ZERO);sun.shadow_enabled=a.get("shadow","1")=="1";sun.shadow_bias=.02;sun.shadow_normal_bias=.6;sun.directional_shadow_mode=DirectionalLight3D.SHADOW_ORTHOGONAL;sun.directional_shadow_max_distance=220
	var up:=cam.basis.y;var rt:=cam.basis.x
	for r in list.size():
		var q:PackedStringArray=str(list[r]).split(":");var h:Dictionary=Bank.model(q[0]);var parts:Array=[]
		for p in (h.parts.keys() if q.size()<2 else Array(q[1].split("+"))):
			var mn:=q[0];var pn:=str(p)
			if "@" in pn:mn=pn.split("@")[1];pn=pn.split("@")[0]
			parts.append([mn,pn])
		var ms:=Bank.mesh(parts,false);var mat:=Bank.material()
		for c in yaws.size():
			var mi:=MeshInstance3D.new();mi.mesh=ms;mi.material_override=mat;mi.scale=Vector3.ONE*Bank.U;mi.rotation_degrees.y=yaws[c];vp.add_child(mi)
			mi.position=rt*((c+.5)*cw-vp.size.x*.5)/S*Bank.U+up*(vp.size.y*.5-(r+1)*ch+float(a.get("foot","26")))/S*Bank.U
	for i in 4:await RenderingServer.frame_post_draw
	var im:=vp.get_texture().get_image();var z:=int(a.get("zoom","3"));im.resize(im.get_width()*z,im.get_height()*z,Image.INTERPOLATE_NEAREST);im.save_png(str(a.get("out","/tmp/v.png")));print("saved ",im.get_size());get_tree().quit()
