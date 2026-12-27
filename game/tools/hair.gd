extends Node
## Test view: every hair style (or weapon, armor, move) on one figure from several sides. --hair=style,style --cls= --beard= --out=
var a:Dictionary
func setup(x:Dictionary)->Node:a=x;return self
func _ready()->void:
	var L:Array=Array(str(a.hair).split(",")) if a.hair!="all" else Array(Bank.info.styles);var Y:=[35.,0.,90.,180.,-90.,215.] if not a.has("yaw") else Array(str(a.yaw).split(",")).map(func(v):return float(v))
	var cw:=int(a.get("cw","110"));var ch:=int(a.get("ch","110"));var S:=float(a.get("scale","3.2"));var vp:=SubViewport.new();vp.size=Vector2i(cw*L.size(),ch*Y.size());vp.render_target_update_mode=SubViewport.UPDATE_ALWAYS;vp.own_world_3d=true;add_child(vp)
	var env:=WorldEnvironment.new();env.environment=Environment.new();env.environment.background_mode=Environment.BG_COLOR;env.environment.background_color=Color(.52,.54,.59);vp.add_child(env)
	var cam:=Camera3D.new();cam.projection=Camera3D.PROJECTION_ORTHOGONAL;cam.size=vp.size.y/S*Bank.U;cam.rotation.x=-.20;cam.far=400;vp.add_child(cam);cam.position=cam.basis.z*100;RenderingServer.global_shader_parameter_set("px_m",Bank.U/S)
	var sun:=DirectionalLight3D.new();vp.add_child(sun);sun.look_at_from_position(Vector3(-.4,.8,.7),Vector3.ZERO);sun.shadow_enabled=true;sun.shadow_bias=.02;sun.shadow_normal_bias=.6;sun.directional_shadow_mode=DirectionalLight3D.SHADOW_ORTHOGONAL;sun.directional_shadow_max_distance=200
	var hc:Array=Bank.info.hair.keys();var sk:Array=Bank.info.skin.keys();var hs:=[]
	for i in L.size():
		for r in Y.size():
			var h:=HeroRig.new();vp.add_child(h);var g:={};var cl:String=a.get("cls","melee")
			if a.has("tier") or a.has("tiers"):for s in["chest","legs","gloves","boots"]:g[s]=["glv" if s=="gloves" and str(a.get("weapon",""))=="gloves" else cl,int(a.tier) if a.has("tier") else int(str(a.tiers).split(",")[i%str(a.tiers).split(",").size()])]
			if a.has("helm"):g["helm"]=[cl,int(str(a.helm).split(",")[i%str(a.helm).split(",").size()])]
			h.dress({"body":str(a.get("bodies","neither")).split(",")[i%str(a.get("bodies","neither")).split(",").size()],"cls":cl,"weapon":str(a.get("weapon","")).split(",")[i%str(a.get("weapon","")).split(",").size()],"wtier":int(str(a.get("wtier","1")).split(",")[i%str(a.get("wtier","1")).split(",").size()]),"gear":g,"cape":int(str(a.get("cape","0")).split(",")[i%str(a.get("cape","0")).split(",").size()]),"cloth":"red","beard":str(a.beards).split(",")[i%str(a.beards).split(",").size()] if a.has("beards") else a.get("beard","none"),"style":L[i],"hair":str(a.colors).split(",")[i%str(a.colors).split(",").size()] if a.has("colors") else a.get("color",hc[(i*3+1)%hc.size()]),"skin":str(a.skins).split(",")[i%str(a.skins).split(",").size()] if a.has("skins") else sk[(i*5+1)%sk.size()],"eyes":"blue"})
			h.yaw=deg_to_rad(Y[r]);h.shown_yaw=h.yaw;h.trail.visible=false;h.position=cam.basis.x*((i+.5)*cw-vp.size.x*.5)/S*Bank.U+cam.basis.y*(vp.size.y*.5-(r+1)*ch+float(a.get("foot","-52")))/S*Bank.U;h.set_meta("p",h.position);hs.append(h)
	var run:=float(a.get("run","0"));var trn:=float(a.get("turn","0"))   # --run=3 : walks at that speed, --turn=90 : turns that far while it goes on, --act=ak --at=0,.1,.3 : a move, stopped at these points
	for k in int(a.get("ticks","30")):
		for h in hs:h.vel=Vector3(sin(h.yaw),0,cos(h.yaw))*run;h.tick(1./60.);h.vel=Vector3.ZERO if run==0. else h.vel
	if trn!=0.:
		for k in int(a.get("after","6")):
			for h in hs:
				if k==0:h.yaw+=deg_to_rad(trn)
				h.tick(1./60.)
	if a.has("act"):
		var T:=str(a.get("at",".3")).split(",")
		for j in hs.size():
			var h:HeroRig=hs[j];if a.act=="roll":h.dash("roll",.38)
			else:h.play(a.act,1.)
			var to:=float(T[(j/Y.size())%T.size()]);for k in int(to*60.):h.tick(1./60.)
	for i in 4:await RenderingServer.frame_post_draw
	var im:=vp.get_texture().get_image();im.save_png(str(a.get("out","/tmp/hair.png")));print("saved ",im.get_size());get_tree().quit()
