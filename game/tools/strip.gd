extends Node
## Test view: film strip of the hero's moves, seen from the game's camera.
var a:Dictionary
func setup(x:Dictionary)->Node:a=x;return self
func _ready()->void:
	var rows:Array=Array(str(a.strip).split(";"))   # each row: weapon,tier,cls,action,seconds
	var n:=int(a.get("n","10"));var cw:=int(a.get("cw","100"));var ch:=int(a.get("ch","110"));var S:=float(a.get("scale","1.5"));var z:=int(a.get("zoom","1"));var yaw:=float(a.get("yaw","0"));var pitch:=float(a.get("pitch","36"))
	var vp:=SubViewport.new();vp.size=Vector2i(cw,ch);vp.render_target_update_mode=SubViewport.UPDATE_ALWAYS;vp.own_world_3d=true;add_child(vp)
	var env:=WorldEnvironment.new();env.environment=Environment.new();env.environment.background_mode=Environment.BG_COLOR;env.environment.background_color=Color(.36,.47,.36);vp.add_child(env)
	var cam:=Camera3D.new();cam.projection=Camera3D.PROJECTION_ORTHOGONAL;cam.size=ch/S*Bank.U;cam.rotation_degrees=Vector3(-pitch,0,0);cam.far=200;vp.add_child(cam)
	RenderingServer.global_shader_parameter_set("px_m",Bank.U/S)
	var sun:=DirectionalLight3D.new();vp.add_child(sun);sun.look_at_from_position(Vector3(-.45,.85,.42),Vector3.ZERO);sun.shadow_enabled=true;sun.shadow_bias=.03;sun.shadow_normal_bias=.8;sun.directional_shadow_mode=DirectionalLight3D.SHADOW_ORTHOGONAL;sun.directional_shadow_max_distance=60
	var fl:=MeshInstance3D.new();fl.mesh=PlaneMesh.new();fl.mesh.size=Vector2(40,40);var m:=StandardMaterial3D.new();m.albedo_color=Color(.36,.47,.36);m.roughness=1.;fl.material_override=m;vp.add_child(fl)
	var out:=Image.create(cw*n,ch*rows.size(),false,Image.FORMAT_RGB8);var worst:={}
	if a.has("flow"):HeroRig.flow=float(a.flow)
	for r in rows.size():
		var q:PackedStringArray=str(rows[r]).split(",");var cls:=q[2];var tier:=int(q[1]);var gear:={}
		if tier>0:
			for s in["helm","chest","legs","gloves","boots","shield"]:if not a.has("helmonly") or s=="helm" or (s=="chest" and a.has("chest")):gear[s]=[cls,mini(tier,6)] if s!="chest" or not a.has("chest") else [cls,int(a.chest)]
		var h:=HeroRig.new();vp.add_child(h);h.dress({"weapon":"" if q[0]=="none" else q[0],"wtier":maxi(tier,1),"gear":gear,"cape":clampi(tier,0,6),"cloth":{"melee":"red","ranged":"green","magic":"purple"}.get(cls,"red"),"beard":"full" if cls=="melee" else "none","style":a.get("style","messy"),"hide_helm":a.has("nohelm")})
		var act:=q[3];var sec:=float(q[4]);h.yaw=deg_to_rad(yaw);h.shown_yaw=h.yaw;var pos:=Vector3.ZERO;var dt:=1./60.
		var mix:=act.begins_with("run+");var mv:=act.trim_prefix("run+")   # a move in the middle of a run
		if mix:act="run"
		var run:=act=="run" or act=="dash" or act=="sneak" or act=="strafe"
		if run:h.vel=Vector3(0,0,(3.6 if act=="sneak" else 5.6)).rotated(Vector3.UP,h.yaw+(PI*.5 if act=="strafe" else 0.));h.want_sneak=act=="sneak"
		if act=="block":h.want_block=true
		if act=="kneel":h.want_kneel=true
		for i in (45 if act!="kneel" else 1):h.position+=h.vel*dt;h.tick(dt)
		if act=="dash":h.dash("roll",sec)
		elif not run and not act in["idle","block","kneel"]:h.play(act,sec)
		if mix:h.play(mv,sec*.6)
		var acc:=0.
		for f in n:
			var sub:=maxi(1,roundi(sec/n/dt));var d2:=sec/n/sub
			for s in sub:h.position+=h.vel*d2;h.tick(d2);check(h,q[0]+":"+act,worst)
			cam.position=h.position+Vector3(0,.9,0)+cam.basis.z*40;fl.position=Vector3(h.position.x,0,h.position.z)
			await RenderingServer.frame_post_draw
			await RenderingServer.frame_post_draw
			out.blit_rect(vp.get_texture().get_image().get_region(Rect2i(0,0,cw,ch)) if vp.get_texture().get_image().get_format()==Image.FORMAT_RGB8 else _rgb(vp.get_texture().get_image()),Rect2i(0,0,cw,ch),Vector2i(f*cw,r*ch))
		h.queue_free();await get_tree().process_frame
	out.resize(out.get_width()*z,out.get_height()*z,Image.INTERPOLATE_NEAREST);out.save_png(str(a.get("out","/tmp/strip.png")));print(worst);print("saved ",out.get_size());get_tree().quit()
func _rgb(i:Image)->Image:i.convert(Image.FORMAT_RGB8);return i
## smallest gap between the weapon and head, body, legs
func check(h:HeroRig,n:String,w:Dictionary)->void:
	if h.wr.mesh==null or h.hide_w<.5:return
	var fw:float=(h.g[h.ix.chest].basis.inverse()*h.wr.transform.basis.y.normalized()).z;var fa:=(h.g[h.ix.handR].origin-h.g[h.ix.foreR].origin).normalized();var an:=rad_to_deg(acos(clampf(fa.dot(h.wr.transform.basis.y.normalized()),-1.,1.)))
	var K:String=n+" wrist";if not w.has(K):w[K]=[9.,-9.,999.,-999.]
	w[K]=[snappedf(minf(w[K][0],fw),.01),snappedf(maxf(w[K][1],fw),.01),roundf(minf(w[K][2],an)),roundf(maxf(w[K][3],an))]   # how far the weapon points ahead, and its angle with the forearm
	var T:=h.wr.transform;var lo:=float(Bank.model("weapon/%s_%d"%[h.weapon,int(h.look.wtier)]).lo[1]);var best:=99.;var who:=""
	var head:=h.g[h.ix.head]*Vector3(0,8,0);var cb:=h.g[h.ix.chest]*Vector3(0,3,0);var hp:=h.g[h.ix.hips].origin
	for i in 24:
		var y:=lerpf(lo,h.tip,i/23.)
		if absf(y)<5.:continue
		var p:=T*Vector3(0,y,0)
		for q in[[head,7.6,"head"],[cb,5.2,"chest"],[hp,4.6,"hips"],[h.g[h.ix.shinR].origin,2.4,"kneeR"],[h.g[h.ix.shinL].origin,2.4,"kneeL"]]:
			var d:float=p.distance_to(q[0])-q[1]
			if d<best:best=d;who=q[2]
		if p.y<0. and -p.y>0. and p.y<best:best=p.y;who="ground"
	if not w.has(n) or best<w[n][0]:w[n]=[snappedf(best,.1),who]
