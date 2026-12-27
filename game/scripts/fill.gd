class_name Fill extends RefCounted
## Puts people, enemies and things to use into a map.
static func map(id:String)->void:
	var W=G.world;var S:=G.S;var a:=int(W.j.area);var k:String=W.j.kind;var Q:Quest=G.quest;var o:Dictionary=Q.map_opts(id)
	if not o.get("empty",false):
		for n in W.j.npcs:
			if Q.gone(n[4]):continue
			people(n[0],n[4],Vector3(n[1],0,n[2]),deg_to_rad(n[3]))
	if id=="in_heal" and not o.get("empty",false) and not Q.gone("remy"):people("remy","remy",W.spot("lamp")+Vector3(1.6,0,-.6),-.3)
	doors(id,a,k)
	if W.spots.has("board") and k=="town":use(W.spot("board"),"Notice board",func():G.ui.open("board"),2.,func():return S.towns.has(str(a)) and Q.can()).box=around("board",1.6,1.1,.25)
	if W.spots.has("cart") and k=="town":G.town_gather();cart_(a)
	if W.spots.has("cart") and k=="town":use(W.spot("cart"),"Town cart",func():G.ui.open("cart"),2.3,func():return S.towns.has(str(a)) and Q.can()).box=around("cart",1.8,1.5,1.05)
	if W.spots.has("stall") and k=="town":use(W.spot("stall")+Vector3(0,0,1.2),"Trade",func():G.ui.open("trade"),2.2,func():return S.towns.has(str(a)) and Q.can())
	if W.spots.has("work"):use(W.spot("work"),"Work table",func():G.ui.sc.sel={};G.ui.open("craft"),1.9,func():return (k=="town" and S.towns.has(str(a)) or id=="in_home" and S.house.has("1") or S.flags.get("table",false)) and Q.can()).box=around("work",1.5,1.25,.55)
	if W.spots.has("work") and (k=="town" or id=="in_home" and S.house.has("1")):benches(id,a,k)
	if W.spots.has("fire") and k in["dungeon","town"]:use(W.spot("fire"),"Rest by the fire",func():Q.rest(),2.1,func():return Q.can())
	if k=="inside" and W.j.border=="wall" and id!="in_library":windows(a)
	if id=="in_home":home()
	if W.spots.has("door_home"):   # yours is the one with the round tower, in the colors you picked
		var d=W.spot("door_home");var h=W.find("house1",d.x,d.z-3.,5.)
		if h and (G.dev() or Q.past("q5")):var p=h.position;var y:=rad_to_deg(h.rotation.y);W.drop_prop(h);W.prop("myhouse",p.x,p.z,y,1.,true,load("res://scripts/screens.gd").house_mat())
	if id=="broken_pit":pit_ways()
	if id=="rockfall" and not Q.is_done("l3") and not G.dev() and W.spots.has("rockw"):var rw=W.spot("rockw");W.prop("rockwall0",rw.x,rw.z,0.,1.,true)   # nobody gets through until the golem comes
	if id=="cliff_nest" and Q.is_done("r4"):   # you carried the stones away
		for p in W.props.duplicate():if is_instance_valid(p) and str(p.get_meta("n")).begins_with("holdst"):W.drop_prop(p)
	if k=="dungeon" and W.spots.has("Z") and a!=5:way_out(id,a)
	if id=="in_heal":heal_life(o.get("empty",false))
	if id=="in_heal":use(W.spot("b4"),"Rest",func():Q.rest(),1.7,func():return Q.can())
	if k in["wild","town","dungeon"]:
		for i in W.j.gather.size():gather(id,i,W.j.gather[i],a)
	if not o.get("quiet",false):foes(W.j.groups,a,o)
	var gl_=W.find("greatloom") if id=="great_loom" else null
	if gl_:W.set_meta("gate",gl_.position+Vector3(0,0,4.))   # look up at it
	if W.spots.has("chest"):chest("chest"+id,W.spot("chest"),a,true)
	if W.spots.has("secret"):chest("secret"+id,W.spot("secret"),a,false)
	if S.flags.has("poster") and id=="starbrook":W.drop_prop(W.find("poster",W.spot("poster").x,W.spot("poster").z,4.))
	if S.flags.has("wellb") and id=="starbrook":
		var w=W.find("well",W.spot("plaza").x,W.spot("plaza").z,9.)
		if w:var p=w.position;W.drop_prop(w);W.prop("wellb",p.x,p.z,0.,1.,true)
	Q.jobs_here()
	for g in S.graves.duplicate():if g.map==id:grave(g)
	for h in Q.holders:if h.has_method("here"):h.here(id)
const TALL:={"hearth":1.35,"wmirror":.8,"closet":1.05,"bookcase0":.95,"bookcase1":.95,"rack":1.05,"shelf":1.3,"hearthk":2.5,"shelfk":1.25,"loom":1.6}   ## what stands so high at the wall that no window fits behind it
const DAY:=["ffe9b8","ffe2a8","cfe2ff","a8e4ff","c9a0ff","ffdf90","dcc8ff"]
static func windows(a:int)->void:   ## windows in the back wall, wherever there is room, and their light on the floor
	var W=G.world;var j:Dictionary=W.j;var zw:=1e9;var x0:=1e9;var x1:=-1e9
	for l in j.edge:for q in l:zw=minf(zw,q[1]);x0=minf(x0,q[0]);x1=maxf(x1,q[0])
	var busy:=[]   # what is built into this room without being on the map: [x, half width]
	if G.map_id=="in_home":
		if W.spots.has("forge") and G.S.house.has("1"):busy.append([W.spot("forge").x,1.25])
		if G.S.house.has("5"):busy.append([2.95,1.5])
		if G.S.house.has("6"):busy.append([-4.4,1.3])
	var take:=[];var hw:=[0.,1.05,.95,1.2,.8,1.1,1.1][a] as float;var x:=x0+hw+.35;var free:=[]
	while x<x1-hw-.3:
		var ok:=true
		for p in j.props:if TALL.has(p[0]) and p[2]<zw+1.9 and absf(p[1]-x)<TALL[p[0]]+hw+.08:ok=false
		for q in busy:if absf(q[0]-x)<q[1]+hw+.05:ok=false
		if ok:free.append(x)
		x+=.1
	for want in([-4.4,3.,6.2,10.8] if G.map_id=="in_home" else [-6.6,-2.,2.,6.6] if x1-x0>15. else [-3.3,.3,3.3]):   # spread along the wall
		var b:=1e9;var bx:=0.
		for f in free:if absf(f-want)<b and take.all(func(t):return absf(t-f)>hw*2.+.5):b=absf(f-want);bx=f
		if b<2.4:take.append(bx)
	if G.map_id=="in_home" and G.S.house.has("6"):var q=W.prop("starwin",-4.4,zw+.09,0.,.92,false);q.position.y=1.56;pane(-4.4,zw+.7,1.15,Color("b8b0ff"))
	for t in take:
		var n=W.prop("win%d"%a,t,zw+.07,0.,1.,false);n.position.y=1.62;pane(t,zw+.7,hw,Color(DAY[a]))
static func pane(x:float,z:float,w:float,c:Color)->void:
	var mi:=MeshInstance3D.new();var am:=ArrayMesh.new();var v:PackedVector3Array=[];var uv:PackedVector2Array=[]
	for q in[[0,0],[1,0],[1,1],[0,0],[1,1],[0,1]]:v.append(Vector3(x+(q[0]-.5)*w*(1.5+.5*q[1])+q[1]*.9,.035,z+q[1]*2.5));uv.append(Vector2(q[0],q[1]))
	var ar:=[];ar.resize(Mesh.ARRAY_MAX);ar[Mesh.ARRAY_VERTEX]=v;ar[Mesh.ARRAY_TEX_UV]=uv;am.add_surface_from_arrays(Mesh.PRIMITIVE_TRIANGLES,ar);mi.mesh=am;var m:=ShaderMaterial.new();m.shader=load("res://shaders/pane.gdshader");m.set_shader_parameter("col",c);m.set_shader_parameter("k",.34);mi.material_override=m;mi.cast_shadow=GeometryInstance3D.SHADOW_CASTING_SETTING_OFF;G.world.add_child(mi)
## the town cart: empty, half full or full to the brim
static func cart_(a:int)->void:
	var W=G.world
	if not W.spots.has("cart"):return
	var T=G.S.towns.get(str(a));var n:=float(G.cart_most(str(a))) if T!=null else 0.;var want:="cart0" if n<20. else "carth%d"%a if n<200. else "cart%d"%a;var c=W.spot("cart")
	for k in["cart0","carth%d"%a,"cart%d"%a]:
		var o=W.find(k,c.x,c.z-1.8,2.)
		if o and k!=want:var p=o.position;W.drop_prop(o);W.prop(want,p.x,p.z);return
static func benches(id:String,a:int,k:String)->void:   ## the forge and the enchanting table stand in every town, and at home next to your own work table
	var W=G.world;var Q:Quest=G.quest;var F:Vector3=W.spot("forge")+Vector3(0,0,-1.5);var E:Vector3=W.spot("ench")+Vector3(0,0,-1.6)
	var on:=func()->bool:return (k!="town" or G.S.towns.has(str(a)) or G.S.flags.get("table",false)) and Q.can()
	W.prop("forge%d"%a if a>0 else "forge",F.x,F.z,0.);W.glow(F.x+.1,F.z+.5,2.4,Color("ff9a40"),.04,.42);use(W.spot("forge"),"Forge",func():G.ui.sc.sel={};G.ui.sc.ftab=1 if G.tool_due("hatchet") or G.tool_due("pickaxe") else 0;G.ui.open("forge"),1.7,func():return on.call() and (G.open_to("temper") or G.S.flags.has("tools0")))
	if G.open_to("ench") and not Q.map_opts(id).get("quiet",false):
		for n in["crate","barrel"]:   # until now this place was full of boxes
			var c=W.find(n,E.x,E.z,1.3)
			while c:W.drop_prop(c);c=W.find(n,E.x,E.z,1.3)
		W.prop("ench",E.x,E.z);W.glow(E.x,E.z+.4,2.6,Color("b47aff"),.04,.45);use(W.spot("ench"),"Enchanting table",func():G.ui.sc.sel={};G.ui.open("ench"),1.7,on)
static func grave(g:Dictionary)->void:
	var W=G.world;var p=W.slide(Vector3(g.x,0,g.z),Vector2(.01,0),.5);g.x=p.x;g.z=p.z;var s=W.prop("graveme",p.x,p.z,0.,1.1,true);var o:=G.fx.orb(Color("8fe4ff"),.16);o.reparent(W);o.position=p+Vector3(0,1.75,0);var l=W.glow(p.x,p.z,1.7,Color("7fd8ff"),.04,.5);var t:=[]
	t.append(use(p+Vector3(0,0,.5),"Take your things back",func():
		G.S.graves.erase(g);G.things.erase(t[0]);G.near={};W.drop_prop(s);l.queue_free();o.queue_free();G.audio.play("find");G.fx.rise(p,40,Color("a8e8ff"),.5,2.);G.player.rig.play("free_hold",1.)
		for k in g.things:G.give(k,int(g.things[k]))
		G.save(),1.9))
static func foes(L:Array,_a:int,_o:Dictionary)->void:
	for g in L:
		var grp:=[]
		for i in g[2].size():G.spawn(g[2][i],G.ring_at(Vector3(g[0],0,g[1]),i,g[2].size()),{"group":grp})
static func around(s:String,back:float,w:float,d:float)->Array:var c:Vector3=G.world.spot(s);return [c.x,c.z-back,w,d]   # the thing itself stands behind its spot
static func use(p:Vector3,label:String,cb:Callable,r:=1.8,on:=Callable(),h:=2.1)->Dictionary:
	var t:={"pos":p,"label":label,"cb":cb,"r":r,"h":h}
	if on.is_valid():t.on=on
	G.things.append(t);return t
## the healing house at rest: some sleep, one warms their hands at the fire, one reads
static func heal_life(scene:bool)->void:
	for q in[["hale",-1.8,true],["oona",4.4,true]]:
		var n=G.quest.npc("folk",q[0],Vector3(q[1],0,-3.));n.roam=false;n.lay(Vector3(q[1],0,-3.),q[2],1)
	if G.quest.map_opts("in_heal").get("alone",false):return
	var w:Npc;var h:Npc
	if scene:w=G.quest.npc("folk","wat",Vector3(2.45,0,-3.15),PI+.55);h=G.quest.npc("folk","hettie",Vector3(-3.1,0,-3.65),.2)
	else:w=people("folk","wat",Vector3(2.45,0,-3.15),PI+.55);h=people("folk","hettie",Vector3(-3.1,0,-3.65),.2)
	w.roam=false;h.roam=false;w.sit=true;w.face_you=false;h.read_();h.face_you=false
static func people(slug:String,id:String,p:Vector3,yaw:=0.)->Npc:
	if not Ui.WHO.has(id) or Ui.WHO[id][1]=="folk":slug="folk"
	var n:=Npc.new().setup(slug,id,G.world.slide(p,Vector2(.01,0),.3),yaw);G.stage.vp.add_child(n);G.npcs.append(n);n.tick(.02);n.roam=G.world.j.kind in["town","inside"] and G.world.j.area>0
	n.set_meta("solid",G.world.solid_box(n.position.x,n.position.z,.34,-1.))
	G.things.append({"node":n,"label":"Talk to "+G.ui.who(id)[0],"r":2.,"h":2.3,"cb":func():G.quest.chat(n),"on":func():return G.quest.can() and not n.has_meta("mute")});return n
## at every road that leaves a place: a signpost, and soft light over the way
static func ways(k:String)->void:
	var W=G.world
	if not k in["town","wild"]:return
	for e in W.j.exits:
		if e.has("spawn"):continue
		var d:=Vector3(e.dx,0,e.dz).normalized();var p:=Vector3(e.x,0,e.z);var g:Dictionary=G.quest.graph.get(e.to,{});var c:=Color(["ffd070","c8f0a0","d0e4f4","a0e0ff","d0b0ff","ffe090","b8c8ff"][clampi(int(g.get("area",1)),0,6)]);W.glow(p.x-d.x*1.2,p.z-d.z*1.2,3.,c,.035,.34)
		for s in[1.,-1.]:
			var q=p-d*2.4+d.cross(Vector3.UP)*s*2.7;var z:Vector3=W.slide(q,Vector2(.001,0),.45)   # where there is room beside the road
			if z.distance_to(q)<.12 or s<0.:W.prop("sign",z.x,z.z,0.,1.,false);W.solid_box(z.x,z.z,.16,-1.);break
static func doors(id:String,a:int,k:String)->void:
	ways(k)
	var W=G.world;var free:=func():return G.quest.can()
	if k=="town":
		pass
	if k in["town","wild"]:
		for d in["heal","home","shop","a","b","c","keep","lib","tower"]:
			if W.spots.has("door_"+d):
				var to:String={"heal":"in_heal","home":"in_home","shop":"in_shop1","keep":"in_keep","lib":"in_library","tower":"in_tower"}.get(d,"in%d_%s"%[a,d]);use(W.spot("door_"+d),"Go in",func():
					var why:String=G.quest.blocked(to)
					if why!="":G.ui.toast(why)
					elif to=="in_home" and not G.home_open():G.ui.toast("The door is locked. Nobody lives here right now.");G.audio.play("no")
					else:G.go(to,"in"),1.5,func():return G.quest.can() and not (G.quest.running and G.quest.step().has("stay") and to!=G.quest.step().map),2.6)
	if W.spots.has("door"):
		var to:="d%d"%a;Gate.setup(a)
		use(W.spot("door"),"The boss lair",func():_lair(to,a),2.4,free,3.)
const Gate:=preload("res://scripts/gate.gd")
static func _lair(to:String,a:int)->void:
	var K:=str(a)
	if G.S.starless and G.S.night:
		if G.S.sl_keys.has(K+"l") and G.S.sl_keys.has(K+"r"):
			if a==6 and not G.quest.night2.owns() and not G.dev():G.ui.toast("Only a Starless weapon can hurt Himothy tonight. You have %d of its 5 pieces."%G.quest.night2.pieces());G.audio.play("no");return
			G.go(to,"")
		else:G.ui.toast("The way is closed tonight. You need both halves of a Starless key.");G.audio.play("no")
		return
	if G.S.flags.has("open"+to):G.go(to,"");return
	var l:bool=G.S.keys.has(K+"l");var r:bool=G.S.keys.has(K+"r");var need:=[1,8,18,28,38,45,50][a] as int
	if not (l and r):G.ui.toast("The lock takes a key in two halves. You have %s."%("one of them" if l or r else "neither"));G.audio.play("no");return
	if G.lv()<need:G.ui.toast("You should be level %d before you go in."%need);return
	G.S.flags["open"+to]=true;await Gate.open(a)
	G.ui.toast("The two halves fit together, and the way is open.");G.save()
static func chest(key:String,p:Vector3,a:int,big:bool)->void:
	if G.S.chests.has(key):
		if big:G.world.prop("chesto%d"%a,p.x,p.z,0.,1.,true)
		return
	var W=G.world
	if big:
		W.prop("chest%d"%a,p.x,p.z,0.,1.,true);use(p+Vector3(0,0,.7),"Open",func():
			if G.S.chests.has(key):return
			G.S.chests.append(key);var c=W.find("chest%d"%a,p.x,p.z,2.);if c:W.drop_prop(c)
			W.prop("chesto%d"%a,p.x,p.z,0.,1.,true);G.audio.play("find");G.fx.rise(p,40,Color("ffe9a0"),.5,1.5);for k in "mhcw":G.give(k+str(a),10,p)
			G.give("sparks",5,p);G.save(),1.7,func():return not G.S.chests.has(key),1.5)
	else:
		var o:=G.fx.orb(Color("ffe9a0"),.22);o.reparent(W);o.position=p+Vector3(0,.5,0);W.glow(p.x,p.z,1.,Color("ffe9a0"));use(p,"Take the lost light",func():
			if G.S.chests.has(key):return
			G.S.chests.append(key);o.queue_free();G.audio.play("find");G.fx.rise(p,30,Color("ffe9a0"),.4,1.5);G.give("sparks",5,p);G.S.found.append(key);G.save(),1.5,func():return not G.S.chests.has(key),1.3)
static func gather(id:String,i:int,g:Array,a:int)->void:
	var W=G.world;var tree:bool=g[0]=="tree";var key:="%s#%d"%[id,i];var fl=World.flora(a);var p:=Vector3(g[1],0,g[2]);var kind:int=i%(3 if tree else 2)
	var full_:="cut%d"%a if tree else "rock%d_%d"%[a,kind];var cut:="stump%d"%a if tree else "empty%d"%a;var n:=Gatherable.new();n.setup(fl,full_,cut,p,key,tree,a);W.add_child(n);W.solid_box(p.x,p.z,.45 if tree else 1.05,-1.);G.hitables.append({"node":n,"r":.6 if tree else 1.2,"hit":n.bump})
	var t:=use(p,"Chop the tree" if tree else "Mine the rock",func():G.player.gather(n),1.55 if tree else 2.15,func():return n.here and G.player.job==null and G.nearest(G.player.position,6.)==null,2.4);t.late=true;t.need=["hatchet" if tree else "pickaxe",a]
	if tree:n.tag="w%d"%a
	else:n.tag="m%d"%a
## the light that brought you home stays open: through it you see the place you came from
static func portal(b:Dictionary)->void:
	var g:Dictionary=G.quest.graph.get(b.map,{});light_door(b.map,Vector3(-4.3,0,1.1),"Go back to %s"%g.get("name","where you were"),func():G.go_home(),func():return G.quest.can() and not G.S.get("back",{}).is_empty())
## once the boss of a lair is beaten, nobody has to walk back through the empty halls
static func way_out(id:String,a:int)->void:
	var W=G.world;var to:String=G.quest.graph[id].ex[0][0];var tw:Tween=W.create_tween().set_loops();var done:=[false];tw.tween_interval(1.);tw.tween_callback(func():
		if done[0] or not G.S.beaten.has("b%d"%a) or G.S.get("night",false) or not G.quest.can() or G.quest.running or is_instance_valid(G.boss) or G.world!=W:return
		done[0]=true;tw.kill();var z:Vector3=W.spot("Z");var p:Vector3=W.slide(z+Vector3(5.4,0,-3.),Vector2(.01,0),1.2);light_door(to,p,"Back out to %s"%G.quest.graph[to].name,func():G.go(to,"door"),func():return G.quest.can()))
static func light_door(map:String,p:Vector3,label:String,cb:Callable,on:Callable)->void:
	var W=G.world;var g:Dictionary=G.quest.graph.get(map,{});var ar:=clampi(int(g.get("area",1)),0,6);var c:=Color(["ffd070","8fe070","b8d8f0","70d8ff","b880ff","ffd060","9ab0ff"][ar])
	var mi:=MeshInstance3D.new();var q:=QuadMesh.new();q.size=Vector2(2.1,2.7);mi.mesh=q;var m:=ShaderMaterial.new();m.shader=load("res://shaders/portal.gdshader");m.set_shader_parameter("col",c)
	var f:="res://art/maps/%s.webp"%map
	var im:=Image.new()
	if FileAccess.file_exists(f) and im.load_webp_from_buffer(FileAccess.get_file_as_bytes(f))==OK:m.set_shader_parameter("pic",ImageTexture.create_from_image(im));m.set_shader_parameter("has",1.)
	mi.material_override=m;mi.cast_shadow=GeometryInstance3D.SHADOW_CASTING_SETTING_OFF;W.add_child(mi);mi.position=p+Vector3(0,1.42,0);mi.rotation.x=-.18;mi.scale=Vector3(.02,.02,1.);var tw:=mi.create_tween();tw.tween_interval(.5);tw.tween_property(mi,"scale",Vector3.ONE,.7).set_trans(Tween.TRANS_BACK).set_ease(Tween.EASE_OUT)
	W.glow(p.x,p.z+.3,2.3,c,.04,.6);G.fx.rise(p,24,c,.8,2.);use(p+Vector3(0,0,.4),label,cb,1.7,on,3.)
static func home()->void:
	var W=G.world;var S:=G.S;var fr:=func():return G.quest.can()
	use(W.spot("mirror"),"Look in the mirror",func():G.ui.open("mirror"),2.,fr);use(W.spot("bed"),"Rest",func():G.quest.rest(),2.2,fr);use(W.spot("trophy"),"Make the house better",func():G.ui.open("house"),2.2,fr)
	if not S.get("back",{}).is_empty() and S.back.map!="in_home":portal(S.back)
	if S.house.has("2"):W.prop("chest1",-11.4,-.4,90.);use(Vector3(-6.62,0,-3.7),"Open the closet",func():G.ui.open("closet"),1.6,fr)
	if S.house.has("3"):for x in[-4.4,4.4]:W.prop("lamp3",x,4.8,180. if x>0. else 0.);W.glow(x+(-.4 if x>0. else .4),5.,2.6,Color("70d8ff"),.04,.5)
	if S.house.has("4"):
		W.prop("planterw",7.2,4.5);W.glow(7.2,4.7,1.8,Color("8fe4ff"),.04,.45)
		for i in 4:var o:=G.fx.orb(Color("a8ecff"),.07);o.reparent(W);var y:=.95+.22*(i%3);o.position=Vector3(6.4+i*.55,y,4.35+.2*(i%2));var tw:=o.create_tween().set_loops();tw.tween_property(o,"position:y",y+.22,1.3+i*.23).set_trans(Tween.TRANS_SINE);tw.tween_property(o,"position:y",y,1.3+i*.23).set_trans(Tween.TRANS_SINE)
	if S.house.has("5"):
		W.prop("trophyw",2.95,-4.75)
		for i in 6:if S.beaten.has("b%d"%(i+1)):var q=W.prop("plaque%d"%(i+1),2.95+(i%3-1)*.82,-4.93,0.,1.12,false);q.position.y=2.34-.8*(i/3)
	if S.house.has("4"):use(W.spot("garden"),"The garden of lost wisps",func():G.quest.garden(),2.,fr)
	if S.house.has("6"):use(W.spot("window"),"Look at the stars",func():G.quest.stars(),2.,fr)

## once you have crossed the pit, you know how: from every edge you can fly to the next island and back
static func pit_ways()->void:
	var W=G.world
	if not G.S.done.has("p2"):return
	for k in 4:
		var a:Vector3=W.spot("i%d"%k);var b:Vector3=W.spot("i%d"%(k+1));var A:=_rim(a,b);var B:=_rim(b,a)
		for q in[[A,B],[B,A]]:W.glow(q[0].x,q[0].z,1.3,Color("b48aff"));use(q[0],"Fly to the next island",func():_hop(q[1]),1.9,func():return G.quest.can() and not G.fighting())
static func _rim(a:Vector3,b:Vector3)->Vector3:
	var d:=b-a;d.y=0;var n:=d.normalized();var p:=a;var last:=a
	while (p-a).length()<d.length():
		p+=n*.3
		if G.world.clear(p.x,p.z)>.7:last=p
		elif (p-a).length()>3. and G.world.raw(p.x,p.z)>0.:break
	return last
static func _hop(to:Vector3)->void:
	var P:=G.player;var W=G.world;var from:=P.position;var d:=to-from;P.locked=true;P.carried=true;P.vel=Vector3.ZERO;P.yaw=atan2(d.x,d.z);P.rig.yaw=P.yaw;P.rig.play("free_fly",1.2,true);G.audio.play("whoosh");G.fx.puff(from,10,Color("c0a8f0"));var t:=0.;var T:=.9+d.length()*.05
	while t<T:
		await G.get_tree().process_frame
		if not is_instance_valid(W) or G.world!=W:break
		t+=minf(G.get_process_delta_time(),.05);var u:=minf(1.,t/T);P.position=from.lerp(to,u*u*(3.-2.*u));P.position.y=1.7*sin(u*PI);P.rig.rotation.x=1.3*smoothstep(0.,.2,u)*(1.-smoothstep(.82,1.,u))
	P.carried=false;P.locked=false;P.position.y=0.;P.rig.rotation.x=0.;P.rig.stop();G.fx.puff(P.position,12,Color("c0a8f0"));G.audio.play("thud",-4.)
static func pit_way(p:Vector3)->Vector3:   ## where to fly from, on the way to a place on another island
	var W=G.world;var me:=0;var it:=0
	for k in 5:
		var c:Vector3=W.spot("i%d"%k)
		if c.distance_to(G.player.position)<W.spot("i%d"%me).distance_to(G.player.position):me=k
		if c.distance_to(p)<W.spot("i%d"%it).distance_to(p):it=k
	return p if me==it else _rim(W.spot("i%d"%me),W.spot("i%d"%(me+signi(it-me))))
