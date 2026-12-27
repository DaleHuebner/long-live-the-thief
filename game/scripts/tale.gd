class_name Tale extends RefCounted
## What the story files share.
var q:Quest
const NIGHT:=Color(.52,.57,.92);const DUSK:=Color(.96,.80,.86);const DREAM:=Color(.86,.74,1.);const PALE:=Color(.80,.86,.96)
func walkable(p,r:=.45)->Vector3:return G.world.slide(q.pos(p),Vector2(.01,0),r)
func hunter(at:Vector3,L:Array)->void:   ## the pale figure, far off
	at=walkable(at,.5);var h=q.npc("pale-hunter","pale",at,0.);h.rig.param("ghost",1.);q.scene_on();q.cam(at,3.);G.audio.play("notice",-4.);await q.wait(1.5);await q.say(L);var t:=0.
	while t<.8:t+=q.dt();h.rig.param("gone",minf(1.,t/.8));await q.f()
	q.bye(h);q.scene_off()
func memory(id:String,at,L:Array,slug:="folk",yaw:=0.,hold:=false)->Npc:   ## somebody who was here long ago
	var n=q.npc(slug,id,walkable(at),yaw);n.face_you=false;n.rig.param("ghost",1.45);n.rig.param("gone",1.);G.audio.play("enchant",-6.);var t:=0.
	while t<.7:t+=q.dt();n.rig.param("gone",1.-t/.7);await q.f()
	n.rig.param("gone",0.);await q.say(L)
	if hold:return n
	await q.fade_npc(n);return null
func rocks(on:Array,gap:=1.5,o:={})->void:   ## stones that fall around you for as long as on[0] is true
	var r=q.run;var W=G.world
	while on[0]:
		await q.wait(gap)
		if r!=q.run or not on[0]:return
		if G.busy:continue
		var P:=G.player
		for i in int(o.get("n",2)):
			var p:=P.position+P.vel*randf_range(.2,.9)+(Vector3.ZERO if i==0 else Vector3(randf_range(-4,4),0,randf_range(-4,4)))
			if W.raw(p.x,p.z)>.2 or W.clear(p.x,p.z)<.4:continue
			Haz.new({"k":"circ","w":1.25,"rad":1.5,"pos":Vector3(p.x,0,p.z),"fall":"fallrock","spark":"c0c8d0","sound":"boom","shake":.08,"info":{"d":DB.at(DB.ND,maxi(1,G.lv())),"c":"ranged","m":1.1,"src":null},"land":func():
				if not o.get("stay",true) or W!=G.world or p.distance_to(G.player.position)<1.2:return
				var s=W.prop("fallrock",p.x,p.z,randf()*360.,1.,true);G.get_tree().create_timer(9.,false).timeout.connect(func():if is_instance_valid(s):G.fx.puff(s.position,8,Color("a8b0b8"));W.drop_prop(s))})
func carry(thing:MeshInstance3D,to,label:String,back:String)->void:   ## pick a thing up and bring it somewhere. You put it down when something jumps you
	var P:=G.player;var there=q.pos(to)
	while true:
		if P.carry!=thing:
			q.mk=thing;var t:={"label":back,"r":1.9,"h":1.4,"node":thing,"cb":func():
				if thing.has_meta("solid"):G.world.unsolid(thing.get_meta("solid"));thing.remove_meta("solid")
				P.carry=thing}
			G.things.append(t);q.things_.append(t)
			while P.carry!=thing:await q.f()
			G.things.erase(t);q.things_.erase(t)
		q.mk=to
		while P.carry==thing:
			if Vector2(there.x-P.position.x,there.z-P.position.z).length()<2.1:
				var hit:=[false];var u:={"label":label,"r":2.3,"h":2.1,"pos":there,"cb":func():hit[0]=true};G.things.append(u);q.things_.append(u)
				while not hit[0] and P.carry==thing and Vector2(there.x-P.position.x,there.z-P.position.z).length()<2.6:await q.f()
				G.things.erase(u);q.things_.erase(u)
				if hit[0]:P.carry=null;return
			if P.carry==thing:await q.f()
		thing.position.y=0.;await q.wait(.3)
func break_seal(p:Vector3,el:String,L:Array)->void:
	var P:=G.player;q.scene_on();q.cam(p);P.face(p-P.position);P.rig.play("free_reach",2.);G.audio.play("cast");await q.wait(.9);G.audio.play("break");G.stage.shake=.3;G.fx.puff(p,40,Color("b080ff"))
	for i in 34:G.fx.rise(p,7,Color("ffe9a0") if i%3 else G.glow_color(),2.4,3.);G.stage.shake=maxf(G.stage.shake,.06);await q.wait(.05)
	await q.say(L);gain(el);await q.wait(2.8)
func gain(el:String)->void:
	if not G.S.elems.has(el):G.S.elems.append(el)
	G.S.elem=el;G.audio.play("element");G.fx.rise(G.player.position,50,Color.html(DB.ELEM[el][2]),.6,2.);G.ui.banner(DB.ELEM[el][0]+" for your weapon",DB.ELEM[el][1])
func gather(L:Array,c:Vector3)->Array:   ## people standing together: [slug, id, x, z]
	var N:=[]
	for a in L:N.append(q.npc(a[0],a[1],G.world.slide(c+Vector3(a[2],0,a[3]),Vector2(.01,0),.5),0.))
	return N
func cheer(N:Array,s:=3.)->void:
	var t:=0.
	while t<s:
		t+=q.dt()
		for n in N:
			if is_instance_valid(n):
				n.talk=.6+.4*sin(t*7.+n.position.x)
				if q.luck(.10):G.fx.rise(n.position,2,Color("ffe9a0"),.4,1.8)
		await q.f()
	for n in N:if is_instance_valid(n):n.talk=0.
func strikes(n:Npc,s:="slam")->void:if is_instance_valid(n) and n.rig is MobRig:n.rig.strike(s,.35,.12,.35)
## they run away along the ground, to one place or from one to the next, each a little beside the others, and are gone once you cannot see them any more
func run_off(N:Array,to,v:=5.4)->void:
	var W=G.world;var t:=0.;var T:Array=to if to is Array else [to]
	for i in N.size():
		var n:Npc=N[i]
		if not is_instance_valid(n):continue
		n.face_you=false;var L:=[];for p in T:L.append_array(Sneaker.route(n.position if L.is_empty() else L[-1],walkable(p,.9)))
		var o:=(i-(N.size()-1)*.5)*.55
		for k in L.size():
			var d:Vector3=L[k]-(L[k-1] if k>0 else n.position);d=Vector3(-d.z,0,d.x).normalized()*o
			if W.clear(L[k].x+d.x,L[k].z+d.z)>.35:L[k]+=d
		q.walk(n,L,v*randf_range(.96,1.04),false)
	while t<14. and N.any(func(n):return is_instance_valid(n)):
		t+=q.dt()
		for n in N:
			if not is_instance_valid(n):continue
			var s:=G.stage.screen(n.position+Vector3(0,.8,0));var z:Vector2=G.get_window().size;var m:=90.*z.y/540.
			if s.x<-m or s.y<-m or s.x>z.x+m or s.y>z.y+m:q.bye(n)
			elif n.path.is_empty():q.fade_npc(n) if not n.has_meta("off") else null;n.set_meta("off",true)
		await q.f()
	for n in N:
		if is_instance_valid(n):q.bye(n)
