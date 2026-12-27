extends Node
var a:Dictionary
func setup(x:Dictionary)->Node:a=x;return self
func _ready()->void:
	if a.has("spiders"):G.S={"opt":{"spiders":int(a.spiders)}}
	var rows:Array=Array(str(a.mobs).split(";"))   # slug,action,seconds[,speed]
	var n:=int(a.get("n","10"));var cw:=int(a.get("cw","150"));var ch:=int(a.get("ch","130"));var Z:=float(a.get("scale","1.5"));var yaw:=float(a.get("yaw","30"));var pitch:=float(a.get("pitch","36"))
	var vp:=SubViewport.new();vp.size=Vector2i(cw,ch);vp.render_target_update_mode=SubViewport.UPDATE_ALWAYS;vp.own_world_3d=true;add_child(vp)
	var env:=WorldEnvironment.new();env.environment=Environment.new();env.environment.background_mode=Environment.BG_COLOR;env.environment.background_color=Color(.36,.47,.36);vp.add_child(env)
	var cam:=Camera3D.new();cam.projection=Camera3D.PROJECTION_ORTHOGONAL;cam.size=ch/Z*Bank.U;cam.rotation_degrees=Vector3(-pitch,0,0);cam.far=200;vp.add_child(cam)
	RenderingServer.global_shader_parameter_set("px_m",Bank.U/Z)
	var sun:=DirectionalLight3D.new();vp.add_child(sun);sun.look_at_from_position(Vector3(-.45,.85,.42),Vector3.ZERO);sun.shadow_enabled=true;sun.shadow_bias=.03;sun.shadow_normal_bias=.8;sun.directional_shadow_mode=DirectionalLight3D.SHADOW_ORTHOGONAL;sun.directional_shadow_max_distance=60
	var fl:=MeshInstance3D.new();fl.mesh=PlaneMesh.new();fl.mesh.size=Vector2(40,40);var m:=StandardMaterial3D.new();m.albedo_color=Color(.36,.47,.36);m.roughness=1.;fl.material_override=m;vp.add_child(fl)
	var out:=Image.create(cw*n,ch*rows.size(),false,Image.FORMAT_RGB8)
	for r in rows.size():
		var q:PackedStringArray=str(rows[r]).split(",");var h:=MobRig.new();vp.add_child(h);h.setup(q[0]);var act:=q[1];var sec:=float(q[2]);h.yaw=deg_to_rad(yaw);h.shown_yaw=h.yaw;h.last_yaw=h.yaw;var dt:=1./60.
		if act in["walk","run"]:h.vel=Vector3(0,0,float(q[3]) if q.size()>3 else (4.2 if act=="walk" else 9.)).rotated(Vector3.UP,h.yaw)
		if a.has("ghost"):h.param("ghost",1.)
		for i in 40:h.position+=h.vel*dt;h.tick(dt)
		if act=="lie":h.want_down=true
		if act=="seat":h.seat=11.
		if not act in["walk","run","idle","down","lie","seat"]:h.strike(act,sec*.42,sec*.18,sec*.4)
		if act=="down":h.want_down=true
		for f in n:
			var sub:=maxi(1,roundi(sec/n/dt));var d2:=sec/n/sub
			for s in sub:h.position+=h.vel*d2;h.tick(d2)
			if act=="down":h.param("gone",float(f)/n)
			if act=="lie" and f==n-1:print("low %s body %.2f head %.2f neck %.2f"%[q[0],h._low("body"),h._low("head"),h._low("neck")])
			cam.position=h.position+Vector3(0,maxf(.9,h.hi.y*Bank.U*.42),0)+cam.basis.z*40;fl.position=Vector3(h.position.x,0,h.position.z)
			await RenderingServer.frame_post_draw
			await RenderingServer.frame_post_draw
			var im:=vp.get_texture().get_image();im.convert(Image.FORMAT_RGB8);out.blit_rect(im,Rect2i(0,0,cw,ch),Vector2i(f*cw,r*ch))
		h.queue_free();await get_tree().process_frame
	out.save_png(str(a.get("out","/tmp/mstrip.png")));print("saved ",out.get_size());get_tree().quit()
