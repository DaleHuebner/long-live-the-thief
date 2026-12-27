class_name Haz extends RefCounted
## One warned attack: shows its shape, waits, lands, and hurts whoever stands in it.
var o:Dictionary       ## k, w, dur, info, pos, dir, sizes, follow ...
var t:=0.
var meshes:=[]
var landed:=false
var hit:=[]
var dead:=false
var f:Fx
func _init(opt:Dictionary)->void:
	o=opt;f=G.fx;var c:=Color.html(o.get("col","ff5a28"))
	match o.k:
		"circ","in":_add(0,Vector4(o.rad,0,0,0),c)
		"out":_add(4,Vector4(o.rad,0,0,0),c)
		"ring":_add(1,Vector4(o.r0,o.rad,0,0),c)
		"line":_add(2,Vector4(o.len,o.wid,0,0),c)
		"cone":_add(3,Vector4(o.rad,deg_to_rad(o.ang)*.5,0,0),c)
		"wave":_add(1,Vector4(.2,.9,0,0),c)
		"beam":_add(2,Vector4(o.len,o.wid,0,0),c);_add(2,Vector4(o.len,o.wid*.42,0,0),Color("fff8d8"));Fx.setp(meshes[1],"k",0.);meshes[1].material_override.render_priority=2
	match o.k:   # what moves shows where it goes
		"beam":_arrows(10)
		"wave":_arrows(14)
		"out":_arrows(12)
		"line":if o.get("go",false):_arrows(4)
		"circ":if o.get("drag",false) or o.has("from"):_arrows(12 if o.get("drag",false) else 4)
	f.haz.append(self);place();_march();var L:=Look.of(self);if L:f.add_child(L);f.looks.append(L)
var arr:=[]
func _arrows(n:int)->void:for i in n:arr.append(f.arrow())
func _arrow(i:int,p:Vector3,yaw:float,al:float,sz:=1.)->void:
	var m:MeshInstance3D=arr[i];m.visible=al>.03;m.position=Vector3(p.x,.07,p.z);m.rotation.y=yaw;m.scale=Vector3.ONE*sz;m.set_instance_shader_parameter("al",clampf(al,0.,1.))
func _march()->void:   ## the arrows on the ground: around with a beam, outward with a wave, inward with a circle that closes or a pull, ahead with a charge
	if arr.is_empty():return
	var n:=arr.size();var w:float=o.w;var P:=Vector3(o.pos.x,0,o.pos.z);var fr:=fposmod(t*1.7,1.)
	match o.k:
		"beam":
			var a0:float=o.a0;var a1:float=o.a1;var u:=clampf((t-w)/o.dur,0.,1.);var a:=a0+(a1-a0)*u;var sg:=signf(a1-a0);var left_:=absf(a1-a)
			for i in n:
				var off:=.26+(i/2+fr)*.27;var b:=a+sg*off;_arrow(i,P+Vector3(sin(b),0,cos(b))*(2.9 if i%2==0 else 5.6),atan2(cos(b)*sg,-sin(b)*sg),(1.-off/1.75)*1.5 if off<left_ else 0.,1. if i%2==0 else 1.35)
		"wave":
			var r:float=(t-w)*o.spd+1.5 if t>=w else 1.+fr*1.4
			for i in n:var b:=i*TAU/n;_arrow(i,P+Vector3(sin(b),0,cos(b))*r,b,(1. if t>=w else 1.-fr) if r<o.rad else 0.,.9+r*.04)
		"out":
			var r:float=o.rad+1.7-fr*1.5
			for i in n:var b:=i*TAU/n;_arrow(i,P+Vector3(sin(b),0,cos(b))*r,b+PI,sin(fr*PI)*1.3 if t<w else 0.)
		"line":
			for i in n:var g:=(i+fr)/n;_arrow(i,P+Vector3(o.dir)*float(o.len)*g,atan2(o.dir.x,o.dir.z),minf(1.,minf(g,1.-g)*7.) if t<w else 0.,1.2)
		"circ":
			if o.has("from"):
				var v:=P-Vector3(o.from.x,0,o.from.z);var l:=v.length()-float(o.rad)
				for i in n:var g:=(i+fr)/n;_arrow(i,Vector3(o.from.x,0,o.from.z)+v.normalized()*l*g,atan2(v.x,v.z),minf(1.,minf(g,1.-g)*7.) if t<w and l>1.6 else 0.,1.1)
			else:
				for i in n:var b:=(i/2*2+(i%2)*1.)*TAU/n;var r:float=lerpf(float(o.rad)*1.25,1.6,fposmod(fr+(i%2)*.5,1.));_arrow(i,P+Vector3(sin(b),0,cos(b))*r,b+PI,sin(fposmod(fr+(i%2)*.5,1.)*PI)*1.3 if t<w else 0.)
func _add(k:int,a:Vector4,c:Color)->void:meshes.append(f.tele(k,a,c))
func place()->void:
	if o.has("src") and is_instance_valid(o.src) and o.get("stick",false):o.pos=o.src.position
	for m in meshes:m.position=Vector3(o.pos.x,.035,o.pos.z);if o.has("dir"):m.rotation.y=atan2(o.dir.x,o.dir.z)
func free_all()->void:
	for m in meshes:if is_instance_valid(m):m.queue_free()
	for m in arr:if is_instance_valid(m):m.queue_free()
	arr.clear()
	if o.has("prop") and is_instance_valid(o.prop):o.prop.queue_free()
	meshes.clear()
func cancel()->void:dead=true
func inside(p:Vector3,r:float)->bool:
	var d:=Vector2(p.x-o.pos.x,p.z-o.pos.z);var l:=d.length()
	match o.k:
		"circ","in":return l<o.rad+r*.45
		"out":return l>o.rad-r*.2
		"ring":return l>o.r0-r*.3 and l<o.rad+r*.3
		"line","beam":var a:float=d.x*o.dir.x+d.y*o.dir.z;var b:float=absf(d.x*o.dir.z-d.y*o.dir.x);return a>-r*.4 and a<o.len+r*.4 and b<o.wid*.5+r*.5
		"cone":return l<o.rad+r*.6 and (l<r or absf(angle_difference(atan2(d.x,d.y),atan2(o.dir.x,o.dir.z)))<deg_to_rad(o.ang)*.5+r*.35/maxf(l,.4))
	return false
func tick(dt:float)->bool:
	if dead:return true
	if o.has("src") and (not is_instance_valid(o.src) or not o.src.alive()):return true
	t+=dt;var w:float=o.w;_march()
	if t<w:
		if o.has("track"):var q:Vector3=o.track.position;o.pos=Vector3(o.pos).lerp(q,minf(1.,dt*4.)) if t<w-.55 else o.pos
		place();for m in meshes:Fx.setp(m,"p",t/w)
		if o.has("grow"):for m in meshes:Fx.setp(m,"a",Vector4(o.rad*minf(1.,t/w*1.6+.15),0,0,0))
		if o.has("fall"):
			if not o.has("prop"):o.prop=f.model(o.fall,1.2)
			o.prop.visible=t>w-.6;o.prop.position=Vector3(o.pos.x,maxf(0.,(w-t)*16.),o.pos.z);o.prop.rotation.y=t*3.
		return false
	if o.k=="wave":
		var r:float=(t-w)*o.spd+.6
		for m in meshes:Fx.setp(m,"a",Vector4(maxf(r-.75,.01),r,0,0));Fx.setp(m,"p",1.);m.mesh.custom_aabb=AABB(Vector3(-40,-1,-40),Vector3(80,2,80))
		if not landed:
			landed=true
			for m in meshes:m.queue_free()
			meshes.clear();_add(1,Vector4(maxf(o.rad,1.),maxf(o.rad,1.),0,0),Color.html(o.get("col","ff5a28")));place()
		for x in G.targets():
			var l:=Vector2(x.position.x-o.pos.x,x.position.z-o.pos.z).length()
			if l>r-.75 and l<r+.05 and not hit.has(x):
				if x.take(o.info if o.info.is_empty() else o.info.merged({"wave":true}),o.pos)!="":hit.append(x)
		return r>o.rad
	if o.k=="beam":
		var u:=clampf((t-w)/o.dur,0.,1.);var a:float=o.a0+(o.a1-o.a0)*u;o.dir=Vector3(sin(a),0,cos(a));place()
		for m in meshes:Fx.setp(m,"p",1.);Fx.setp(m,"flash",.75)
		Fx.setp(meshes[0],"k",2.);Fx.setp(meshes[1],"k",2.6+.5*sin(t*30.));Fx.setp(meshes[1],"flash",1.)
		if o.has("sound") and not landed:G.audio.play(o.sound)
		landed=true
		for x in G.targets():
			if inside(x.position,x.rad) and not hit.has(x) and not (o.has("cover") and o.cover.call(x.position)):if x.take(o.info,o.pos)!="dodge":hit.append(x)
		return u>=1.
	if not landed:
		landed=true
		for m in meshes:Fx.setp(m,"flash",.95);Fx.setp(m,"p",1.)
		if o.get("shake",0.)>0.:G.stage.shake=maxf(G.stage.shake,o.shake)
		if o.has("sound"):G.audio.play(o.sound,-2.)
		var c:=Color.html(o.get("spark","ffd890"))
		match o.k:
			"circ","in":
				f.puff(o.pos,8,c.darkened(.2))
				for i in 14:var a:=i*TAU/14;f.spark(o.pos+Vector3(cos(a)*o.rad*.8,.1,sin(a)*o.rad*.8),1,c,2.,.4)
			"line":if not o.has("quiet"):for i in 10:f.spark(o.pos+o.dir*(o.len*i/10.),2,c,2.,.4)
			"cone":for i in 8:var a:=atan2(o.dir.x,o.dir.z)+deg_to_rad(o.ang)*(i/7.-.5);f.spark(o.pos+Vector3(sin(a),.3,cos(a))*o.rad*.8,1,c,2.,.3)
		if o.has("land"):o.land.call()
		for x in G.targets():
			if inside(x.position,x.rad):x.take(o.info,o.pos)
	if o.has("stay"):
		for m in meshes:Fx.setp(m,"flash",0.);Fx.setp(m,"k",.8)
		if float(o.dps)>0. or o.has("ill") or o.has("slow"):for x in G.targets():if inside(x.position,x.rad):
			if float(o.dps)>0.:x.drain(float(o.dps)*dt)
			if o.has("ill") and x==G.player:x.afflict(o.ill[0],o.ill[1],o.ill[2])
			if o.has("slow") and x==G.player and x.dash_t<=0.:x.mud=maxf(x.mud,.15)
		return t>w+o.stay
	for m in meshes:Fx.setp(m,"flash",clampf(.95-(t-w)*6.,0.,1.));Fx.setp(m,"k",clampf(1.-(t-w)*5.,0.,1.))
	return t>w+.22
