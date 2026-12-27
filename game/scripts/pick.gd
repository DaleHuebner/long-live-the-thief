extends RefCounted
## What enemies leave on the ground: parts for the sockets, the one-of-a-kind parts of minibosses, and halves of keys. You walk up and pick it up.
static var L:=[]
static func pic(d:Dictionary)->String:return "res://art/ui/icons/%s-%s.png"%[d.kind,d.id]
static func title(d:Dictionary)->String:return DB.PART[d.id][1] if d.kind=="part" else DB.RARE[d.id][0] if d.kind=="rare" else "Half of a black key"
static func color(d:Dictionary)->Color:return Color("9af0b0") if d.kind=="part" else Color("ffd76a") if d.kind=="rare" else Color("a8b8ff")
static func drop(d:Dictionary,from:Vector3,to:=Vector3.INF)->Dictionary:
	var W=G.world;var P:=G.player
	if to==Vector3.INF:
		var v:=P.position-from;v.y=0;v=v.normalized() if v.length()>.1 else Vector3(0,0,1);to=from+v.rotated(Vector3.UP,randf_range(-.7,.7))*1.3
	to=W.slide(Vector3(from.x,0,from.z),Vector2(to.x-from.x,to.z-from.z),.5)
	var n:=Item.new();n.setup(d,Vector3(from.x,.9,from.z),to);W.add_child(n);d.node=n;d.at=to;L.append(d)
	d.thing=Fill.use(to,"Pick up: "+title(d),func():take(d),1.9,func():return n.t>.7 and (G.quest.can() or G.quest.running and not G.busy) and not P.ko,1.5);G.audio.play("find",-10.);return d
static func take(d:Dictionary)->void:
	if not L.has(d):return
	L.erase(d);G.things.erase(d.thing);G.near={};G.player.rig.play("free_reach",.7);G.audio.play("find");G.fx.rise(d.at,22,color(d),.4,1.6);give(d);if is_instance_valid(d.node):d.node.queue_free()
	if d.has("cb"):d.cb.call()
static func give(d:Dictionary)->void:
	match d.kind:
		"part":G.S.flags["part1"]=true;G.S.parts.append(DB.PART[d.id][0]);G.ui.toast(("You have a part now: %s. It fits into a socket."%title(d)) if G.open_to("ench") else "It's something strange: %s. Somebody will know what it's for."%title(d))
		"rare":if not G.S.rare.has(d.id):G.S.rare.append(d.id);G.ui.banner(title(d),"There is only one of these. The forge can work it into your gear")
	G.save()
static func collect()->void:   ## you leave: what still lies here comes along
	for d in L.duplicate():if d.kind!="key":give(d)
	L.clear()
class Item extends Node3D:
	var t:=0.;var a:Vector3;var b:Vector3;var s:Sprite3D;var o:MeshInstance3D;var c:Color
	func setup(d:Dictionary,from:Vector3,to:Vector3)->void:
		a=from;b=to;c=preload("res://scripts/pick.gd").color(d);position=a
		o=G.fx.orb(c,.42);o.reparent(self,false) if o.get_parent() else add_child(o)
		s=Sprite3D.new();s.texture=World.tex(preload("res://scripts/pick.gd").pic(d));s.pixel_size=.62/maxf(1.,s.texture.get_height());s.billboard=BaseMaterial3D.BILLBOARD_ENABLED;s.shaded=false;s.texture_filter=BaseMaterial3D.TEXTURE_FILTER_LINEAR_WITH_MIPMAPS;s.render_priority=6;s.position=Vector3(0,.12,.12);add_child(s)
		var g=G.world.glow(to.x,to.z,1.5,c,.04,.5);tree_exiting.connect(func():if is_instance_valid(g):g.queue_free())
	func _process(dt:float)->void:
		t+=minf(dt,.05);var u:=minf(1.,t/.6);var y:=lerpf(a.y,.42,u)+sin(u*PI)*.9+(sin(t*2.6)*.06 if u>=1. else 0.);position=Vector3(lerpf(a.x,b.x,u),y,lerpf(a.z,b.z,u));o.position=Vector3.ZERO
		if randf()<dt*6.:G.fx.rise(Vector3(b.x,0,b.z),1,c,.35,1.2)
