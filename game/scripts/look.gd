class_name Look extends Node3D
## What an attack really is: roots, thorns, stones, fire, light, silk or wind, in the shape of its warning. It peeks out of the ground
## shortly before it lands, shoots up the moment it hits, and sinks again. It never decides who is hurt: that is the zone (haz.gd).
const BY:={"old-briarback":["root","8a6a44"],"thistle-queen":["thorn","5a8a3a"],"hollow-stag":["root","7a8a5a","light","9ff0b0"],"mossback-toad":["root","7a8a4a"],"briar-boar":["thorn","6a7a3a"],"thorn-slinger":["thorn","5a8a3a"],
	"cragjaw":["rock","a8968a"],"gravelmane":["rock","a0968c"],"mist-widow":["flame","a8d0ff"],"fog-caller":["wind","d8e8ff"],"candle-wisp":["flame","ff6a40"],"ridge-bear":["rock","a0968c"],"bloodmane-wolf":["rock","a8968a"],
	"loom-mother":["silk","e8f4ff"],"silkweaver":["silk","e8f4ff"],"tungsten-warden":["rock","8fa0b0"],"tungsten-golem":["rock","8fa0b0"],"skyrend":["flame","ff7a28"],"cave-wyvern":["wind","9fe0ff"],"twinfang-serpent":["rock","6f8a98"],
	"captain-nullblade":["light","b48aff"],"voidsteel-knight":["light","b48aff"],"pale-hunter":["light","a8e8ff"],"void-regent":["flame","9a58ff"],"ghostwood-witch":["flame","a060ff"],"soul-leech":["shard","7a50c0"],"shadow-stalker":["shard","7a50c0"],
	"sunspear":["light","ffe08a"],"emberweaver":["flame","ff7a28"],"ember-oracle":["flame","ff7a28"],"dawn-phoenix":["flame","ffa038"],"sunscale-drake":["flame","ff8a28"],"solmarch":["shard","ffc850","light","ffc040"],"aether-sentinel":["shard","ffe08a","light","ffe08a"],"glowbark-titan":["root","c0a060"],
	"star-eater":["shard","c060ff"],"fallen-titan":["rock","7080b0"],"himothy":["shard","ffe9a0","light","fff0a0"],"starmetal-colossus":["rock","7888c0"],"nebula-seer":["shard","c060ff"],"supernova-hawk":["shard","ffd070"],"starscale-wyrm":["wind","b8c0ff"],"comet-archer":["shard","a0c0ff"]}
const SIZE:={"root":1.35,"thorn":1.6,"rock":1.05,"flame":1.55,"shard":1.25,"silk":1.1,"wind":1.5}
var h:Haz;var o:Dictionary;var st:="";var c:Color;var mi:MultiMeshInstance3D;var mm:MultiMesh;var m:ShaderMaterial;var P:=[];var beam:MeshInstance3D;var g:=0.;var out:=-1.;var t_l:=0.;var puffs:=0.
## picks what the zone h looks like, or null when the ground shape alone says it all
static func of(h_:Haz)->Look:
	var o_:=h_.o;var s:=""
	if o_.has("src") and is_instance_valid(o_.src) and "slug" in o_.src:s=o_.src.slug
	if s=="" and not o_.has("look"):return null
	if o_.info.is_empty() and not o_.has("stay") and not o_.has("look"):return null
	var B:Array=BY.get(s,["rock","a8968a"]);var k:String=B[0];var col_:String=B[1]
	if o_.k in["line","beam"] and B.size()>2:k=B[2];col_=B[3]
	if o_.k=="wave" and k in["light","silk"]:k="rock";col_="9098a8"
	if o_.k in["circ","in","ring","out"] and k=="light":k="shard"
	if o_.k=="out":k="flame" if k in["rock","light","wind"] else k
	if o_.has("look"):k=o_.look[0];col_=o_.look[1]
	if o_.get("go",false):k="dust"
	if o_.k=="beam" and s!="sunscale-drake" and not o_.has("look"):k="light";if B.size()<3 and not o_.has("look"):col_=o_.get("col",col_)
	if o_.k=="cone":k="swipe" if not o_.has("claws") else "claws"
	if k=="none":return null
	if o_.has("stay") and not k in["silk","pool","shard"]:k="flame"
	var L:=Look.new();L.h=h_;L.o=o_;L.st=k;L.c=Color.html(col_ if not o_.has("stay") else o_.get("col",col_));L._make();return L
func _solid()->bool:return st in["root","thorn","rock","shard","silk"]
func _make()->void:
	if st in["dust","swipe","claws","zap","pool"]:return
	if st=="light":_beam();return
	var Q:=_places();if Q.is_empty():return
	mm=MultiMesh.new();mm.transform_format=MultiMesh.TRANSFORM_3D;mm.use_custom_data=true;mm.use_colors=true;mm.mesh=_mesh(st,c);mm.instance_count=Q.size();P=Q
	for i in Q.size():_put(i,Q[i][0]);mm.set_instance_color(i,Color.WHITE);mm.set_instance_custom_data(i,Color(Q[i][2],randf(),0,0))
	mi=MultiMeshInstance3D.new();mi.multimesh=mm;m=ShaderMaterial.new();m.shader=load("res://shaders/look.gdshader" if _solid() else "res://shaders/lookglow.gdshader")
	if not _solid():m.set_shader_parameter("mode",1 if st=="wind" else 0);m.set_shader_parameter("col",c);m.render_priority=3
	mi.material_override=m;mi.cast_shadow=GeometryInstance3D.SHADOW_CASTING_SETTING_OFF;mi.custom_aabb=AABB(Vector3(-40,-1,-40),Vector3(80,8,80));mi.visible=false;add_child(mi)
func _put(i:int,p:Vector3)->void:
	var q:Array=P[i] if i<P.size() else [];var s:float=q[1];mm.set_instance_transform(i,Transform3D(Basis(Vector3.UP,q[3]).scaled(Vector3(s,s*q[4],s)),p))
## [place seen from the middle, size, how late it comes 0..1, turn, height] for every piece
func _places()->Array:
	var L:=[];var sz:float=SIZE[st]*(1.35 if o.has("tall") else .62 if o.has("stay") else 1.)
	match o.k:
		"circ","in","ring":
			var r0:float=o.get("r0",0.) if o.k=="ring" else 0.;var R:float=o.rad*(.92 if o.k!="ring" else 1.);var A:=PI*(R*R-r0*r0);var n:=clampi(int(A/.42),7,64 if not o.has("stay") else 14);var s:=clampf(sqrt(A/n)*1.25,.55,2.3)
			for i in n:
				var r:=sqrt(lerpf(r0*r0,R*R,(i+.5)/n));var a:=i*2.39996+randf()*.3;var p:=Vector3(cos(a)*r,0,sin(a)*r)
				if _floor(o.pos+p):L.append([p,s*sz*randf_range(.75,1.1),.55*r/maxf(R,.1)*randf_range(.6,1.),(-a+PI*.5) if st in["root","thorn","rock"] else randf()*TAU,randf_range(.7,1.25)*lerpf(1.15,.8,r/R)])
		"line":
			var n:=clampi(int(o.len/.36),10,64);var s:=clampf(o.wid*.62,.6,1.5)
			for i in n:
				var l:float=(i+.5)/n;var b:float=(-1. if i%2 else 1.)*o.wid*randf_range(.08,.38);var d:Vector3=o.dir;var p=d*o.len*l+Vector3(d.z,0,-d.x)*b
				if _floor(o.pos+p):L.append([p,s*sz*randf_range(.75,1.1),l*.75,atan2(d.x,d.z)+randf_range(-.9,.9),randf_range(.75,1.25)])
		"beam":   # a wall of fire that turns with the drake
			for i in 56:
				var l:float=(i+.5)/56.;L.append([Vector3((-1. if i%2 else 1.)*o.wid*randf_range(.02,.34),0,o.len*l),1.35*randf_range(.8,1.15)*lerpf(.75,1.25,l),l*.5,randf()*TAU,randf_range(1.,1.55)])
		"wave":
			for i in 44:L.append([Vector3.ZERO,1.,0.,PI*.5-TAU*i/44.,randf_range(.7,1.2)])
		"out":
			for r in 3:for i in 34+r*6:var a:=TAU*(i+.5*(r%2))/(34.+r*6);L.append([Vector3(cos(a),0,sin(a)),(.85+r*.18)*sz,.1*r+randf()*.15,randf()*TAU,randf_range(.75,1.25),r*1.5+.45])
	return L
func _floor(p:Vector3)->bool:return G.world!=null and G.world.raw(p.x,p.z)<.25
func _beam()->void:
	beam=MeshInstance3D.new();var am:=ArrayMesh.new();var v:PackedVector3Array=[];var u:PackedVector2Array=[];var n:PackedInt32Array=[];var w:float=o.wid*.62;var l:float=o.len
	for q in[[Vector3(-w,0,0),Vector3(w,0,0)],[Vector3(0,-w,0),Vector3(0,w,0)],[Vector3(-w,w,0)*.7,Vector3(w,-w,0)*.7]]:
		var b:=v.size();v.append_array([q[0],q[1],q[1]+Vector3(0,0,l),q[0]+Vector3(0,0,l)]);u.append_array([Vector2(0,0),Vector2(1,0),Vector2(1,1),Vector2(0,1)]);n.append_array([b,b+1,b+2,b,b+2,b+3])
	var A:=[];A.resize(Mesh.ARRAY_MAX);A[Mesh.ARRAY_VERTEX]=v;A[Mesh.ARRAY_TEX_UV]=u;A[Mesh.ARRAY_INDEX]=n;am.add_surface_from_arrays(Mesh.PRIMITIVE_TRIANGLES,A);beam.mesh=am
	m=ShaderMaterial.new();m.shader=load("res://shaders/lookglow.gdshader");m.set_shader_parameter("mode",2);m.set_shader_parameter("col",c);m.render_priority=4;beam.material_override=m;beam.cast_shadow=GeometryInstance3D.SHADOW_CASTING_SETTING_OFF;beam.visible=false;beam.position.y=maxf(.75,w*.9);add_child(beam)
func sink()->void:if out<0.:out=0.
func tick(dt:float)->bool:   ## true when it is over
	position=Vector3(o.pos.x,0,o.pos.z);var w:float=o.w;var t:=h.t
	if h.dead or not h in G.fx.haz:
		if t_l<=0. and out<0.:return true   # called off before it landed: nothing ever came
		if out<0. and (h.dead or t_l>.32 or o.k in["wave","beam"]):out=0.
	if t>=w:t_l+=dt
	if st=="dust":
		puffs+=dt*40.
		while puffs>1.:puffs-=1.;if t>=w and t_l<.5:var l:=clampf(t_l/.3,0.,1.)*float(o.len);G.fx.puff(o.pos+Vector3(o.dir)*l+Vector3(randf_range(-.5,.5),0,randf_range(-.5,.5)),2,Color("d8c8a8"))
		return t_l>.5
	if st=="swipe":
		if t_l>0.:G.fx.slash(o.pos,atan2(o.dir.x,o.dir.z),o.rad,o.ang,c.lightened(.25),Color.WHITE,.30,false,.45);return true
		return false
	if st=="claws":   # three claws tear through the air, and leave their marks in the ground
		if t_l<=0.:return false
		G.fx.claws(o.pos,atan2(o.dir.x,o.dir.z),o.rad,signf(o.claws));return true
	if st=="zap":   # straight out of the sky
		if t_l<=0.:return false
		puffs+=1.;if int(puffs)%3==1:var top=o.pos+Vector3(randf_range(-1.,1.),5.5,-1.);G.fx.bolt(top,o.pos,c);G.fx.bolt(top,o.pos+Vector3(randf_range(-.5,.5),0,randf_range(-.4,.4)),c.lightened(.3))
		if puffs<2.:G.fx.wave_ring(o.pos,c,float(o.rad)*.8);G.fx.spark(o.pos+Vector3(0,.2,0),16,c,4.,.4)
		return puffs>9.
	if st=="pool":   # bubbles in poison
		if t>=w and randf()<dt*9.:var a:=randf()*TAU;G.fx.rise(o.pos+Vector3(cos(a),0,sin(a))*sqrt(randf())*float(o.rad)*.85,1,c,.05,.15)
		return h.dead or not h in G.fx.haz
	if o.k=="line" or o.k=="beam":if st=="light":rotation.y=atan2(o.dir.x,o.dir.z)
	if out>=0.:
		out+=dt*(3.2 if not st in["light"] else 6.);if out>=1.:return true
		if m:m.set_shader_parameter("gone",out)
		if mi:m.set_shader_parameter("g",g*(1.-out*.8))
		return false
	if st=="light":
		beam.visible=t>=w-.02 or t>w*.6
		if t<w:g=.10*clampf((t/w-.6)/.4,0.,1.)
		else:g=minf(1.,g+dt*12.);if o.k=="line" and t_l>.22:out=0.
		m.set_shader_parameter("g",g);beam.scale=Vector3(1.+.08*sin(t*50.),1.+.08*sin(t*50.),1.);if t>=w and randf()<dt*40.:var l:=randf()*float(o.len);G.fx.spark(o.pos+Vector3(o.dir)*l+Vector3(0,.8,0),1,c,2.,.35,Vector3.ZERO,2.4,0.)
		return false
	if mi==null:return t_l>.2
	if o.k=="wave":
		mi.visible=t>=w;g=1.;var r:float=(t-w)*o.spd+.35;var s=clampf(r*TAU/44.*2.1,.35,1.5)*SIZE[st]
		for i in P.size():
			var a:=TAU*i/P.size();P[i][1]=s*(.9+.2*sin(i*7.+t*9.));var p:=Vector3(cos(a)*r,0,sin(a)*r);if not _floor(o.pos+p):P[i][1]=.001
			_put(i,p)
	elif o.k=="beam":
		mi.visible=t>=w*.6;g=.14*clampf((t/w-.6)/.4,0.,1.) if t<w else minf(1.,g+dt*8.);var b:=Basis(Vector3.UP,atan2(o.dir.x,o.dir.z))
		for i in P.size():var p:=b*Vector3(P[i][0]);_put(i,p if _floor(o.pos+p) else Vector3(0,-50,0))
	elif o.k=="out":
		mi.visible=true;g=clampf(t/w*1.2,.12,.45) if t<w else minf(1.,g+dt*9.);if o.has("hold"):g=minf(1.,t*1.5)
		elif t_l>.35:out=0.
		for i in P.size():var p:Vector3=P[i][0]*(float(o.rad)+float(P[i][5]));_put(i,p if _floor(o.pos+p) else Vector3(0,-50,0))
	else:
		var hint:=0. if o.has("fall") or o.has("stay") else clampf((t/w-.62)/.38,0.,1.);mi.visible=t>=w or hint>0.
		if t<w:g=.17*hint+(.02*sin(t*60.) if hint>.3 else 0.)
		else:g=minf(1.,g+dt*10.)
		if o.has("stay"):
			if t>w+float(o.stay)-.3:out=0.
		elif t_l>.34:out=0.
	m.set_shader_parameter("g",g);return false
# ---- the pieces, each made once for every color
static var made:={}
static func _mesh(k:String,c_:Color)->ArrayMesh:
	var key:=k+c_.to_html() if k in["root","thorn","rock","shard","silk"] else "quads"
	if made.has(key):return made[key]
	var V:PackedVector3Array=[];var N:PackedVector3Array=[];var C:PackedColorArray=[];var U:PackedVector2Array=[]
	var tri:=func(a:Vector3,b:Vector3,d:Vector3,ca:Color,cb:Color,cd:Color)->void:var n:=(d-a).cross(b-a).normalized();V.append_array([a,b,d]);N.append_array([n,n,n]);C.append_array([ca,cb,cd]);U.append_array([Vector2.ZERO,Vector2.ZERO,Vector2.ZERO])
	var tube:=func(L:Array,R:Array,sd:int,c0:Color,c1:Color)->void:
		var ring:=[]
		for i in L.size():
			var d:Vector3=(L[mini(i+1,L.size()-1)]-L[maxi(i-1,0)]).normalized();var x:=d.cross(Vector3(.3,.1,1.)).normalized();var y:=d.cross(x);var q:=[];for j in sd:var a:=TAU*j/sd;q.append(L[i]+(x*cos(a)+y*sin(a))*R[i])
			ring.append(q)
		for i in L.size()-1:for j in sd:
			var e:=(j+1)%sd;var u0:=c0.lerp(c1,i/float(L.size()-1));var u1:=c0.lerp(c1,(i+1)/float(L.size()-1));tri.call(ring[i][j],ring[i+1][j],ring[i+1][e],u0,u1,u1);tri.call(ring[i][j],ring[i+1][e],ring[i][e],u0,u1,u0)
	match k:
		"root":
			var a:=Color(c_.darkened(.35),0.);var b:=Color(c_.lightened(.12),0.);var gr:=Color(c_.lerp(Color("9ccc62"),.6),.15)
			tube.call([Vector3(0,-.1,0),Vector3(.04,.22,.05),Vector3(.10,.50,.16),Vector3(.04,.78,.34),Vector3(-.10,.96,.52),Vector3(-.16,.92,.66)],[.17,.145,.115,.08,.045,.01],6,a,b)
			tube.call([Vector3(-.1,-.1,-.1),Vector3(-.2,.2,-.1),Vector3(-.24,.44,.02),Vector3(-.16,.60,.14)],[.10,.08,.05,.01],5,a,gr);tube.call([Vector3(.14,-.1,-.06),Vector3(.26,.16,-.02),Vector3(.34,.32,.12)],[.08,.06,.01],5,a,b)
		"thorn":
			var a:=Color(c_.darkened(.45),0.);var b:=Color(c_,0.);var tp:=Color(.86,.30,.30,.25);var L:=[Vector3(0,-.1,0),Vector3(.08,.25,.03),Vector3(-.02,.52,.12),Vector3(.10,.78,.22),Vector3(0,1.,.40)];tube.call(L,[.09,.08,.065,.045,.01],5,a,b)
			for q in[[1,Vector3(1,.35,0)],[1,Vector3(-.8,.5,.5)],[2,Vector3(.7,.4,-.7)],[2,Vector3(-1,.3,0)],[3,Vector3(1,.5,.2)],[3,Vector3(-.5,.4,1.)]]:tube.call([L[q[0]],L[q[0]]+Vector3(q[1]).normalized()*.24],[.05,.002],4,b,tp)
			tube.call([Vector3(.1,-.1,-.1),Vector3(.3,.2,-.12),Vector3(.44,.24,.06),Vector3(.5,.06,.2)],[.06,.05,.035,.01],4,a,b)
		"rock","shard":
			var S:=[[Vector3(0,0,0),.27,1.,Vector3(.05,0,.20)],[Vector3(.27,0,.05),.19,.62,Vector3(.20,0,.06)],[Vector3(-.25,0,.10),.17,.52,Vector3(-.20,0,.16)],[Vector3(.02,0,-.24),.15,.40,Vector3(0,0,-.14)]]
			for q in S:
				var a:=Color(c_.darkened(.25),0.) if k=="rock" else Color(c_.darkened(.35),.75);var b:=Color(c_,0.) if k=="rock" else Color(c_.lightened(.55),1.);var n:=5;var lo:=[];var md:=[];var tp:Vector3=q[0]+q[3]+Vector3(0,q[2],0);var kk:float=.80 if k=="rock" else .62
				for j in n:var an=TAU*j/n+q[1]*9.;var rr:float=q[1]*(1.+.22*sin(j*2.7+q[1]*30.));lo.append(q[0]+Vector3(cos(an)*rr,-.1,sin(an)*rr));md.append(q[0]+q[3]*.55+Vector3(cos(an)*rr*kk,q[2]*(.56+.10*sin(j*3.1)),sin(an)*rr*kk))
				for j in n:var e:=(j+1)%n;tri.call(lo[j],md[j],md[e],a,b,b);tri.call(lo[j],md[e],lo[e],a,b,a);tri.call(md[j],tp,md[e],b,Color(b.lightened(.25),b.a),b)
		"silk":
			var a:=Color(c_.darkened(.25),.5);var b:=Color(c_,.9)
			for q in[[0.,.42,1.],[1.1,.34,.74],[2.2,.38,.55]]:
				var L:=[];for i in 9:var an:=PI*i/8.;L.append(Vector3(cos(q[0])*cos(an)*q[1],sin(an)*q[2]*(1.+.06*sin(i*5.)),sin(q[0])*cos(an)*q[1]))
				tube.call(L,[.03,.026,.024,.022,.022,.022,.024,.026,.03],4,a,b)
		_:
			for i in 3:
				var a:=PI*i/3.;var x:=Vector3(cos(a),0,sin(a))*.42;var A:=[-x,x,x+Vector3.UP,-x+Vector3.UP];var T:=[Vector2(0,1),Vector2(1,1),Vector2(1,0),Vector2(0,0)];for j in[0,1,2,0,2,3]:V.append(A[j]);N.append(Vector3.UP);C.append(Color.WHITE);U.append(T[j])
	var am:=ArrayMesh.new();var R_:=[];R_.resize(Mesh.ARRAY_MAX);R_[Mesh.ARRAY_VERTEX]=V;R_[Mesh.ARRAY_NORMAL]=N;R_[Mesh.ARRAY_COLOR]=C;R_[Mesh.ARRAY_TEX_UV]=U;am.add_surface_from_arrays(Mesh.PRIMITIVE_TRIANGLES,R_);made[key]=am;return am
