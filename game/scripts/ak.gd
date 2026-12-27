class_name Ak
## The dev weapon: in your hands while its box in the settings is ticked, in the real story and in dev mode. It is never part of your gear:
## only the tick is saved with the story (S.ak), and the weapon itself is made up on the spot each time.
const W:={"n":"DEV","c":"ak","m":"m","s":"w","d":[0,0,0,0,0,1800,1800],"v":9.,"r":9.,"th":true,"sp":"Lights Out","spd":"Three, two, one, and everybody on this map takes a nap. You are fine.","tr":"Hold the button. It does not stop.","sk":0}
## what the forge can make of it: 500 Ghostwood, or a Hot Pursuit cape. Both fire twice as fast. S.ak_has: what is made, S.ak_v: what is in hand
const KIND:={"":{"n":"DEV","shot":"ffd070","muzzle":"ffe08a","icon":"ak","tier":1,"pitch":1.},
	"ghost":{"n":"GH0ST","shot":"9a2cff","muzzle":"c890ff","icon":"ak-ghost","tier":2,"pitch":1.10},
	"pac":{"n":"PAC","shot":"ff5a00","muzzle":"ff9040","icon":"ak-pac","tier":3,"pitch":.92}}
static func has(v:String)->bool:return v=="" or G.S.get("ak_has",{}).has(v)
static func now()->String:var v:=str(G.S.get("ak_v",""));return v if KIND.has(v) and has(v) else ""
static func nm()->String:return KIND[now()].n
static func fast()->bool:return now()!=""
static func take_(v:String)->void:   ## in your hands from now on
	G.S["ak"]=true;G.S["ak_v"]=v;G.player.atk="";G.player.refresh()
static func make(v:String)->void:
	if not G.S.has("ak_has"):G.S["ak_has"]={}
	G.S.ak_has[v]=true;take_(v)
static func next_()->void:   ## the next one of those you made, for the settings
	var L:=KIND.keys().filter(func(v):return has(v));G.S["ak_v"]=L[(L.find(now())+1)%L.size()];G.player.atk="";G.player.refresh()
## the cape that would burn: a plain one from the bag before the one you wear
static func cape():
	var best=null;var p:=-1.
	for i in G.S.inv+[G.S.wear.get("cape")]:
		if i and i.k=="cape" and int(i.t)==5:
			var q:=(2. if not is_same(i,G.S.wear.get("cape")) else 0.)+(1. if not i.has("en") and int(i.get("tm",0))==0 else 0.)
			if q>p:best=i;p=q
	return best
static func burn(c)->void:
	if is_same(c,G.S.wear.get("cape")):G.S.wear["cape"]=null;return
	for i in G.S.inv.size():if is_same(G.S.inv[i],c):G.S.inv.remove_at(i);return
static var id_:=0;static var off:=false   ## off: while a menu looks at your real gear
static func on()->bool:return not off and G.S.get("ak",false) and not G.S.flags.has("dream")
static func item()->Dictionary:return {"k":"weapon","c":G.S.cls,"w":"ak","t":6,"tm":0,"id":-77}
static func open_()->bool:return G.game.opt.get("akopen",false) or G.dev() or G.S.get("ak",false)   ## who beat the Starless Himothy, or uses it for testing
static func toggle()->void:
	G.S["ak"]=not G.S.get("ak",false);G.player.atk="";G.player.refresh()
static func model()->String:return "ak" if FileAccess.file_exists("res://data/mesh/weapon/ak_1.msh") else "crossbow"
static func tier()->int:return int(KIND[now()].tier) if model()=="ak" else 6
static func icon()->String:return pic(now())
static func pic(v:String)->String:return "res://art/ui/icons/%s.png"%KIND[v].icon
static func fire(P:Player,dir:Vector3)->void:
	var K:Dictionary=KIND[now()];G.audio.gun(K.pitch);dir=dir.rotated(Vector3.UP,randf_range(-.035,.035));var at:=P.position+Vector3(0,.95,0)+dir*.95;var from:=P.position
	G.fx.spark(at,4,Color(K.muzzle),2.6,.12,dir*5.,3.,0.);G.stage.shake=maxf(G.stage.shake,.016)
	var s:Dictionary=G.fx.shoot({"pos":at,"dir":dir,"spd":36.,"sz":.34 if fast() else .17,"col":K.shot,"shape":1,"life":reach(at,dir),"far":true,"done":func(e,_q):hit(e,from)})
	if fast():s.node.material_override.set_shader_parameter("pure",1.)
## how far it is from here to the edge of the screen, and a little more
static func reach(at:Vector3,dir:Vector3)->float:
	var r:=Rect2(Vector2.ZERO,G.stage.get_window().size).grow(30.);var l:=4.
	while l<70. and r.has_point(G.stage.screen(at+dir*l)):l+=1.
	return l+1.5
## normal enemies fall in one shot, unique ones in three. A boss lasts some seconds, and all its rules still count
static func hit(e,from:Vector3)->void:
	if not is_instance_valid(e) or not e.alive():return
	G.player.fight();var v:float=e.maxhp*(.026 if e.d.has("mech") else .44 if e.d.u else 1.1);var got:float=e.take(v,from,{"push":.12,"sure":true})
	if got>0.:G.audio.play("hit",-9.,randf_range(.95,1.15));G.fx.spark(e.position+Vector3(0,minf(e.d.h*.5,1.4),0),4,Color(KIND[now()].shot),3.)
# ---- three, two, one
static var n:=0;static var n_t:=0.;static var white:=0.;static var busy_:=false
static func wait(s:float,me:int)->bool:   ## false when the map is gone
	var e:=G.now+s
	while G.now<e:
		await G.get_tree().process_frame
		if me!=id_ or not G.in_game or not on():return false
	return true
static func nuke()->void:
	if busy_:return
	id_+=1;var me:=id_;var map:=G.map_id;busy_=true;G.audio.play("siren",1.);G.audio.hush=G.audio.clock+6.;var ok:=true
	for i in[3,2,1]:
		n=i;n_t=G.now;G.stage.shake=maxf(G.stage.shake,.03)
		if i==1:G.audio.play("whistle",-8.)
		if not await wait(1.,me):ok=false;break
	n=0
	while ok and G.busy and G.map_id==map:await G.get_tree().process_frame;ok=G.in_game and on()   # never in the middle of a scene
	if not ok or G.map_id!=map or G.player.ko:busy_=false;G.audio.hush=-1.;return
	G.audio.play("nuke",2.);white=1.;G.stage.shake=.45;G.player.ghost=maxf(G.player.ghost,2.5);G.player.hold_t=0.
	var c:=G.player.position+Vector3(0,0,-4.4);cloud(c,map)
	for h in G.fx.haz:h.cancel()
	for s in G.fx.shots:if s.get("foe",false):s.gone=999.
	for e in G.enemies.duplicate():_down(e,c)
	busy_=false
static func _down(e,c:Vector3)->void:   ## the wave reaches everybody a moment later
	var map:=G.map_id;await G.get_tree().create_timer(.15+minf(1.2,Vector2(e.position.x-c.x,e.position.z-c.z).length()*.035),false).timeout
	if not is_instance_valid(e) or not G.in_game or G.map_id!=map or not e.alive():return
	if e is Boss and (e.fake_of or e.immune or e.st=="wait"):return
	e.atk={} if e.st!="act" else e.atk
	for i in 2:if is_instance_valid(e) and e.alive():e.loose(e.hp+1.)   # some get up once more
static func cloud(c:Vector3,map:String)->void:
	var L:=[];var sh:=load("res://shaders/cloud.gdshader");var ball:=SphereMesh.new();ball.radius=1.;ball.height=2.;ball.radial_segments=20;ball.rings=10
	var add:=func(k:String,a:float,r:float,o:float)->void:
		var m:=MeshInstance3D.new();m.mesh=ball;var M:=ShaderMaterial.new();M.shader=sh;m.material_override=M;m.cast_shadow=GeometryInstance3D.SHADOW_CASTING_SETTING_OFF;m.scale=Vector3.ONE*.001;G.stage.vp.add_child(m);L.append([m,M,k,a,r,o])
	for i in 11:add.call("stem",i/10.,.78,randf()*TAU)
	for i in 11:add.call("rim",TAU*i/11.,1.15,randf())
	for i in 6:add.call("top",TAU*i/6.,1.28,randf())
	add.call("mid",0.,2.05,0.)
	for i in 14:add.call("foot",TAU*i/14.,.55,randf())
	var t0:=G.now;var ring:=0.
	while G.in_game and G.map_id==map:
		var t:=G.now-t0
		if t>6.4:break
		if t>=ring and t<.9:ring+=.16;G.fx.wave_ring(c,Color("fff0b0"),2.+t*9.)
		white=maxf(0.,1.-t/.9);var up:=1.-exp(-t*1.5);var heat:=clampf(1.25-t*.42,0.,1.);var gone:=clampf((t-4.6)/1.7,0.,1.);var H:=.8+up*4.7;var R:=(.4+up*2.1)
		for q in L:
			var m:MeshInstance3D=q[0];if not is_instance_valid(m):continue
			var a:float=q[3];var r:float=q[4];var o:float=q[5];var s:=minf(1.,t*5.)
			match q[2]:
				"stem":m.position=c+Vector3(sin(t*1.7+o)*.08,a*H,cos(t*1.3+o)*.08);s*=r*(1.25-.55*sin(a*PI))*(.55+.45*up)
				"rim":var roll:=t*1.1+o*TAU;m.position=c+Vector3(cos(a)*R,H+.15+sin(roll)*.16,sin(a)*R*.8);s*=r*(.5+.5*up)*(1.+.10*sin(roll))
				"top":m.position=c+Vector3(cos(a+.4)*R*.55,H+1.*up+.12*sin(t*1.3+o*6.),sin(a+.4)*R*.42);s*=r*(.45+.6*up)
				"mid":m.position=c+Vector3(0,H+.55*up,0);s*=r*(.4+.6*up)
				"foot":m.position=c+Vector3(cos(a)*(1.+up*2.3),.12,sin(a)*(1.+up*2.3)*.9);s*=r*(1.-.55*clampf(t/4.,0.,1.))*(.8+.4*o)
			m.scale=Vector3.ONE*maxf(.001,s);q[1].set_shader_parameter("heat",heat*(1. if q[2]!="foot" else .6));q[1].set_shader_parameter("gone",gone)
		if t<2.4 and randf()<.5:G.fx.rise(c+Vector3(0,H*randf(),0),1,Color("ffb050"),R,1.)
		await G.get_tree().process_frame
	white=0.
	for q in L:if is_instance_valid(q[0]):q[0].queue_free()
static func draw(u:Ui)->void:   ## the numbers and the flash, over everything else
	if not on():return
	if n>0:
		var k:=clampf(G.now-n_t,0.,1.);var fs:=int(120.+70.*pow(1.-k,3.));var a:=clampf((1.-k)*4.,0.,1.);var p:=Vector2(u.sz.x*.5,u.sz.y*.11)
		for o in[Vector2(3,3),Vector2(-3,3),Vector2(3,-3),Vector2(-3,-3)]:u.txt(p+o,str(n),fs,Color(.12,.02,.04,a),1)
		u.txt(p,str(n),fs,Color("ff5a3c").lerp(Color("ffe08a"),1.-k)*Color(1,1,1,a),1)
	if white>0.:u.C.draw_rect(Rect2(Vector2.ZERO,u.sz),Color(1,1,.96,white*(.95 if G.stage.calm>.9 else .38)))
