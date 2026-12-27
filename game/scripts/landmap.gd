class_name LandMap extends RefCounted
## The page "The land" of the map: the whole land with one sign and one number for each area, and each area from near with all its places
var sc;var u                    ## Screens, Ui
var a:=0                        ## the area that is looked at from near, 0: the whole land
var cc:=Vector2.ZERO;var ck:=0. ## middle of the picture, points of the screen for each point of the map
var pan:=Vector2.ZERO;var more:=1.
var grab:=false;var last:=Vector2.ZERO
var vp:SubViewport;var mat:ShaderMaterial
var show_at:=Vector2.INF;var show_t:=0.
var opened:=0                   ## when the page was drawn last, to begin with the whole land each time it opens
var used:Array[Rect2]=[]
const KEYW:=112.
const BOX:=[Rect2(),Rect2(0,765,800,730),Rect2(40,20,840,740),Rect2(805,765,770,730),Rect2(885,20,770,740),Rect2(1660,20,720,715),Rect2(1580,765,800,730)]
const FALL:=[[],["6fae3e","b8c84a","8fd05a"],["ffffff","e6f0ff","ffffff"],["63e0ff","8af0ff","5aa8ff"],["b48aff","d8c0ff","8a6ae0"],["ffcc48","ff9a40","ffe08a"],["ffffff","e8a8ff","ffe9a0"]]
const INK:=Color("181222");const PAPER:=Color("fff4d6")
# ---- what you know
func area_of(m:String)->int:return int(G.quest.graph[m].area) if G.quest.graph.has(m) else 0
func known(i:int)->bool:   ## have you set foot in this area?
	if G.dev() or i==1 or G.S.towns.has(str(i)) or area_of(G.map_id)==i:return true
	for m in G.S.wakes:if area_of(m)==i:return true
	for id in Land.PIN:if Land.PIN[id][0]==i and G.quest.is_done(id):return true
	return false
func met(id:String)->bool:   ## do you know who waits there? Yes, once you have been at that lair. Older saves are known by what they have done
	var n:Array=Land.PIN[id]
	if not n[2] in["m","b"] or G.dev() or G.S.flags.has("met_"+id):return true
	var ok:bool=G.quest.is_done(id)
	if n[2]=="b":ok=ok or G.S.wakes.has("d%d"%n[0]) or G.map_id=="d%d"%n[0] or G.S.beaten.has("b%d"%n[0])
	elif not ok and G.S.q<G.quest.list.size() and G.quest.list[G.S.q].id==id:
		var st:Array=G.quest.list[G.S.q].steps;var m:=str(st[-1].get("map",""));ok=int(G.S.step)>=st.size()-1 and (G.S.wakes.has(m) or G.map_id==m)
	if ok:G.S.flags["met_"+id]=true
	return ok
func name_of(id:String)->String:   ## town, miniboss or boss
	var n:Array=Land.PIN[id];var i:=0
	for q in Land.PIN:
		if q==id:break
		if Land.PIN[q][0]==n[0] and Land.PIN[q][2]==n[2]:i+=1
	for q in Land.NAME:
		if q[0]==n[0] and q[1]==n[2]:
			if i==0:return q[4]
			i-=1
	return ""
func left(i:int)->int:
	var n:=0
	for id in Land.PIN:if Land.PIN[id][0]==i and not G.quest.is_done(id):n+=1
	return n
func goal()->Vector2:   ## where your story goes on, or the job you follow
	var j:Dictionary=G.quest.job_now()
	if not j.is_empty():return sc.on_land(j.map) if j.has("map") and G.quest.graph.has(j.map) else Vector2.INF
	var id:String=G.quest.cur().get("id","")
	if Land.PIN.has(id):return Vector2(Land.PIN[id][3],Land.PIN[id][4])
	var st:Dictionary=G.quest.step();return sc.on_land(st.map) if st.has("map") and G.quest.graph.has(st.map) else Vector2.INF
# ---- the picture
static func _tex(n:String,mip:=false)->ImageTexture:
	var im:=Image.new();im.load_webp_from_buffer(FileAccess.get_file_as_bytes("res://art/maps/%s.webp"%n))
	if mip:im.generate_mipmaps()
	return ImageTexture.create_from_image(im)
func _picture(q:Rect2)->void:
	if vp==null or not is_instance_valid(vp):
		vp=SubViewport.new();vp.disable_3d=true;vp.gui_disable_input=true;vp.render_target_update_mode=SubViewport.UPDATE_ONCE;u.add_child(vp);var r:=ColorRect.new();r.name="r";vp.add_child(r);mat=ShaderMaterial.new();mat.shader=load("res://shaders/land.gdshader");r.material=mat
		mat.set_shader_parameter("mask",_tex("land_mask"));mat.set_shader_parameter("cloud",_tex("land_cloud",true))
	var s:=Vector2i((q.size*u.z).round())
	if vp.size!=s:vp.size=s
	(vp.get_node("r") as ColorRect).size=Vector2(s);var h:=q.size*.5/ck;var o:=(cc-h)/Land.SIZE;var w:=h*2./Land.SIZE;var kn:=[];var li:=[];var mi:Array[Vector4]=[]
	for i in 7:kn.append(1. if i>0 and known(i) else 0.);li.append(1. if i>0 and (i==a or i==over_) else 0.)
	for id in Land.PIN:
		var n:Array=Land.PIN[id]
		if n[2] in["m","b"] and kn[n[0]]>0. and not met(id):
			var y:float=n[4]+62.;var r:=88. if n[2]=="b" else 52.
			if id=="p7":y+=14.;r=104.
			elif n[2]=="m":y=n[4]+34.
			mi.append(Vector4(n[3]/Land.SIZE.x,y/Land.SIZE.y,r/Land.SIZE.x,0.))
	var m:=mat;m.set_shader_parameter("map",Ui.map_tex("world"));m.set_shader_parameter("view",Vector4(o.x,o.y,w.x,w.y));m.set_shader_parameter("known1",Vector3(kn[1],kn[2],kn[3]));m.set_shader_parameter("known2",Vector3(kn[4],kn[5],kn[6]));m.set_shader_parameter("lit1",Vector3(li[1],li[2],li[3]));m.set_shader_parameter("lit2",Vector3(li[4],li[5],li[6]))
	m.set_shader_parameter("only",near_ if a>0 else 0.);m.set_shader_parameter("mists",mi.size());mi.resize(18);m.set_shader_parameter("mist",mi);m.set_shader_parameter("t",fmod(u.t,3600.));vp.render_target_update_mode=SubViewport.UPDATE_ONCE
	u.C.draw_texture_rect(vp.get_texture(),q,false)
var over_:=0;var near_:=0.     ## the area under the pointer; 1 when the camera has come near
func P(q:Rect2,p:Vector2)->Vector2:return q.get_center()+(p-cc)*ck
static func P0(q:Rect2,n:Array,L:LandMap)->Vector2:return L.P(q,Vector2(n[3],n[4]))
func _span(i:int)->Rect2:      ## all places of an area
	var r:=Rect2()
	for id in Land.PIN:
		var n:Array=Land.PIN[id]
		if n[0]==i:
			var p:=Rect2(n[3]-70,n[4]-45,140,120);r=p if r.size==Vector2.ZERO else r.merge(p)
	return r
func pick(i:int)->void:a=i;pan=Vector2.ZERO;more=1.;grab=false;u.focus=-1
func _camera(q:Rect2,me:Vector2)->void:
	var I:=G.input;var dt:float=minf(u.get_process_delta_time(),.05);var k0:=minf(q.size.x/Land.SIZE.x,q.size.y/Land.SIZE.y);var c:=Land.SIZE*.5;var k:=k0
	if a>0:var s:=_span(a);var hh:=Vector2(q.size.x-30.,q.size.y-62.);k=minf(minf(hh.x/s.size.x,hh.y/s.size.y),.62)*more;c=s.get_center()-Vector2(0,16)/k;var e:=q.size*.5/k;c=c.clamp(e-Vector2(4,20)/k,Land.SIZE-e+Vector2(4,20)/k)
	if ck==0.:cc=c;ck=k
	u.mapping=true
	if u.wheel!=0.:
		if q.has_point(u.mouse):
			if a==0:
				if u.wheel>0. and over_>0 and known(over_):pick(over_)
			elif u.wheel<0. and more<=1.01:pick(0)
			else:var o:float=clampf(more*pow(1.22,u.wheel),1.,3.);var at:Vector2=(u.mouse-q.get_center())/ck;pan+=at*(1.-more/o);more=o
		u.wheel=0.
	if I.pad and not I.test:
		var s:=Vector2(Input.get_joy_axis(0,JOY_AXIS_RIGHT_X),Input.get_joy_axis(0,JOY_AXIS_RIGHT_Y));grab=false
		if s.length()>.2 and a>0:pan+=s*dt*420./ck
		if I.hit("zoom"):
			var i:=area_of(G.map_id) if area_of(G.map_id)>0 else int(sc.area_here());pick(i if a==0 else 0)
	elif not I.test and a>0:
		if not I.held("attack"):grab=false
		elif grab:pan-=(u.mouse-last)/ck
		elif I.hit("attack") and q.has_point(u.mouse) and not u.hot.any(func(h):return h[0].has_point(u.mouse)):grab=true
		last=u.mouse
	pan=pan.clamp(Vector2(-420,-320),Vector2(420,320));var x:=1.-exp(-dt*(60. if grab else 7.));cc=cc.lerp(c+pan,x);ck=exp(lerpf(log(ck),log(k),x));near_=lerpf(near_,1. if a>0 else 0.,x)
	if absf(ck/k-1.)<.002 and cc.distance_to(c+pan)<.4:ck=k;cc=c+pan;near_=roundf(near_)
# ---- the page
func draw(q:Rect2)->void:
	var me:Vector2=sc.on_land()
	if Engine.get_process_frames()-opened>12:a=0;ck=0.;near_=0.;pan=Vector2.ZERO;more=1.
	opened=Engine.get_process_frames()
	if sc.land_to!="":
		var i:=area_of(sc.land_to)
		if i>0 and known(i):a=i;show_at=sc.on_land(sc.land_to);show_t=4.;ck=0.;near_=1.
		sc.land_to=""
	show_t=maxf(0.,show_t-u.get_process_delta_time())
	var k:=Rect2(q.position,Vector2(KEYW,q.size.y));q=Rect2(q.position.x+KEYW+2,q.position.y,q.size.x-KEYW-2,q.size.y);q=Rect2((q.position*u.z).round()/u.z,(q.size*u.z).round()/u.z)
	_camera(q,me);_picture(q);_falling(q);over_=0;used=[]
	var go:=goal()
	if near_<.5 and a==0:_whole(q,me,go)
	elif a>0 and near_>.6:_near(q,me,go)
	_key(k)
func _whole(q:Rect2,me:Vector2,go:Vector2)->void:
	var I:=G.input;var Y:=P(q,me);var S:=[]
	for i in range(1,7):   # the signs stand at the shore, and nothing is drawn over them
		var A:Array=Land.AREA[i];var kn:=known(i);var w:=maxf(u.width(A[0],16),u.width(A[1] if kn else "Not reached yet",12))+18.;var p:=P(q,Vector2(A[3][0],A[3][1])).clamp(q.position+Vector2(w*.5+4,19),q.end-Vector2(w*.5+4,19));S.append(Rect2(p-Vector2(w*.5,16),Vector2(w,32)))
	for i in range(1,7):
		var kn:=known(i);var r:=Rect2(P(q,BOX[i].position),BOX[i].size*ck).intersection(q);var m:=_span(i).get_center();var c:=P(q,m);var ok:=func(p:Vector2)->bool:
			if not q.grow(-24).has_point(p) or S.any(func(s):return s.grow(20).has_point(p)):return false
			for o in [me,go]:if o!=Vector2.INF and P(q,o).distance_to(p)<42.:return false
			return true
		for d in[Vector2.ZERO,Vector2(48,0),Vector2(-48,0),Vector2(0,-40),Vector2(0,40),Vector2(48,-36),Vector2(-48,-36),Vector2(48,36),Vector2(-48,36),Vector2(80,0),Vector2(-80,0)]:if ok.call(c+d):c+=d;break
		var n:=left(i);var bt:=Rect2(c-Vector2(23,22),Vector2(46,52)) if I.pad or I.test else r;var id:int=u.hot.size();u.hot.append([bt,pick.bind(i),{"bare":true,"off":not kn,"start":true} if i==area_of(G.map_id) or (i==1 and area_of(G.map_id)==0) else {"bare":true,"off":not kn}]);var on:bool=u.focus==id and not u.away
		if on:
			if kn:over_=i
		if kn:_badge(c,n,Color.html(Land.AREA[i][2]),1.+(.10 if on else 0.)+.03*sin(u.t*2.+i))
	for i in range(1,7):
		var A:Array=Land.AREA[i];var kn:=known(i);var b:Rect2=S[i-1];var co:=Color.html(A[2]) if kn else Color("6a6a74")
		u.hud.box(b,co.darkened(.35) if kn else Color("3a3a42"),co.lightened(.45 if i==over_ else .25),1.,5.);u.txt(b.position+Vector2(b.size.x*.5,2),A[0],16,u.INK if kn else Color("b8b8c0"),1);u.txt(b.position+Vector2(b.size.x*.5,17),A[1] if kn else "Not reached yet",12,Color("ffe9b0") if kn else Color("9a9aa4"),1)
	_you(Y)
	if go!=Vector2.INF:sc._mark(q,P(q,go)-Vector2(0,8))
func _near(q:Rect2,me:Vector2,go:Vector2)->void:
	var A:Array=Land.AREA[a];var w:=maxf(u.width(A[0],19),u.width(A[1],13))+28.;var L:=[];var calm:=near_>.93;var goal_id:="";var big:=Vector2(14,29)
	used.append(Rect2(q.get_center().x-w*.5,q.position.y+5,w,36));var Y:=P(q,me)+Vector2(0,10);var here=area_of(G.map_id)==a or area_of(G.map_id)==0 and sc.area_here()==a
	if here:used.append(Rect2(Y-Vector2(8,8),Vector2(16,16)))
	for id in Land.PIN:
		var n:Array=Land.PIN[id]
		if n[0]!=a:continue
		var p:=P(q,Vector2(n[3],n[4]));L.append([id,p])
		if go==Vector2(n[3],n[4]):goal_id=id
		used.append(Rect2(p-Vector2(big.x,big.y),Vector2(big.x*2.,big.y+1)))
	if goal_id!="":var g:=P(q,go);used.append(Rect2(g-Vector2(11,56),Vector2(22,26)))
	for l in L:
		var id:String=l[0];var n:Array=Land.PIN[id];var p:Vector2=l[1]
		if not q.grow(-6).has_point(p):continue
		var done_:bool=G.quest.is_done(id);var mt:=met(id);var cur=goal_id==id and G.quest.active()=="";var i:int=u.hot.size();u.hot.append([Rect2(p-Vector2(13,30),Vector2(26,31)),func():pass,{"bare":true}]);var on:bool=u.focus==i and not u.away
		pin(p,n[2] if mt else "?",1.12 if on else 1.,done_,done_ or cur or n[2]=="t")
		if on:
			var ti:String=G.quest.list[G.quest.find_q(id)].title;var T:=[]
			if n[2]=="t" or n[2] in["m","b"] and mt:T.append([name_of(id),u.GOLD]);T.append([ti if done_ or cur else {"t":"A town. A quest waits here for later.","m":"A miniboss with half of a key.","b":"The boss of this area."}[n[2]],u.INK,14])
			elif not mt:T.append(["Who is it?",u.GOLD]);T.append(["Somebody strong waits here. You find out who it is when you get there.",u.INK,14])
			else:T.append([ti if done_ or cur else "A quest for later",u.GOLD])
			if done_:T.append(["Done",Color("8fe08a"),14])
			elif cur:T.append(["Your next goal",Color("ffe9a0"),14])
			u.tip(T)
	if show_t>0. and show_at!=Vector2.INF:
		var p:=P(q,show_at)-Vector2(0,15);var r:=18.+3.*sin(u.t*6.);u.C.draw_arc(p,r,0,TAU,28,Color(1.,.9,.5,minf(1.,show_t)),2.,true)
	if here and q.grow(-6).has_point(Y):_you(Y)
	if calm:   # names go where they cover nothing
		for l in L:
			var id:String=l[0];var n:Array=Land.PIN[id]
			if n[2]!="q" and met(id) and q.grow(-6).has_point(l[1]):_name(q,l[1],name_of(id),Color("a8f098") if n[2]=="t" else Color("ffb4a8") if n[2]=="m" else u.GOLD)
		if here and q.grow(-6).has_point(Y):_name(q,Y+Vector2(0,5),"You are here",Color.WHITE,13)
		for v in Land.WAY:if v[0]==a:_name(q,P(q,Vector2(v[1],v[2])),v[3] if known(a+1) else "The way on",Color("ffe9b0"),13)
	if go!=Vector2.INF:sc._mark(q,P(q,go)-Vector2(0,32. if goal_id!="" else 8.))
	var b:=used[0];var co:=Color.html(A[2]);u.hud.box(b,co.darkened(.35),co.lightened(.25),1.,6.);u.txt(b.position+Vector2(w*.5,2),A[0],19,u.INK,1);u.txt(b.position+Vector2(w*.5,20),A[1],13,Color("ffe9b0"),1)
func _name(q:Rect2,p:Vector2,s:String,c:Color,size:=15)->void:
	var w:float=u.width(s,size)+4.;var h:=size+2.;var best:=Rect2();var low:=1e9
	for o in[Vector2(-w*.5,3),Vector2(-w*.5,-31-h),Vector2(16,-20),Vector2(-16-w,-20),Vector2(12,-2),Vector2(-12-w,-2),Vector2(-w*.5,17),Vector2(-w*.5+30,3),Vector2(-w*.5-30,3),Vector2(16,-34),Vector2(-16-w,-34)]:
		var r:=Rect2(p+o,Vector2(w,h));var bad:=0.
		if not q.grow(-3).encloses(r):bad+=4e3
		for x in used:bad+=r.intersection(x).get_area()
		if bad<low-.5:low=bad;best=r
		if low<=0.:break
	if low>=4e3:return
	used.append(best);u.hud.box(best.grow_individual(2,0,2,0),Color(.06,.04,.08,.72),Color(.06,.04,.08,.0),0.,5.);u.over=true;u.txt(best.position+Vector2(2,0),s,size,c);u.over=false
# ---- the signs of the map
func _you(p:Vector2)->void:var k:float=1.2*sin(u.t*4.);u.C.draw_circle(p,7.+k,Color(.05,.03,.06,.85),true,-1.,true);u.C.draw_circle(p,4.8+k,Color.WHITE,true,-1.,true)
func _badge(c:Vector2,n:int,co:Color,k:=1.,words:=true)->void:
	var C=u.C;var r:=16.*k;C.draw_circle(c+Vector2(0,1.5),r+2.5,Color(.04,.02,.06,.6),true,-1.,true);C.draw_circle(c,r+1.6,INK,true,-1.,true);C.draw_circle(c,r,co.lightened(.25) if n>0 else Color("8fe08a"),true,-1.,true);C.draw_circle(c,r-3.2*k,PAPER if n>0 else Color("469650"),true,-1.,true)
	if n>0:var h:=int(19.*k);u.txt(c-Vector2(0,h*.48),str(n),h,INK,1,-1.,false)
	else:C.draw_polyline(PackedVector2Array([c+Vector2(-6,0)*k,c+Vector2(-1.6,5)*k,c+Vector2(6.4,-5)*k]),Color.WHITE,3.*k,true)
	if words:u.over=true;u.txt(c+Vector2(0,r+3),"All done" if n==0 else "quest left" if n==1 else "quests left",13,u.INK,1);u.over=false
func pin(p:Vector2,k:String,s:=1.,ok:=false,now:=true)->void:   ## a place on the map: its tip stands on the place
	var c:=p-Vector2(0,16)*s;u.C.draw_colored_polygon(PackedVector2Array([p+Vector2(0,1)*s,c+Vector2(-7,6)*s,c+Vector2(7,6)*s]),INK);icon(c,k,s,ok,now)
func icon(c:Vector2,k:String,s:=1.,ok:=false,now:=true)->void:
	var C=u.C;var f:Color={"q":Color("fff6de"),"t":Color("469650"),"m":Color("c4343a"),"b":Color("e8a020"),"?":Color("5c5078")}[k]
	if not now and k=="q":f=Color("c9bfae")
	C.draw_circle(c,11.6*s,INK,true,-1.,true);C.draw_circle(c,10.*s,PAPER if now else Color("a89c90"),true,-1.,true);C.draw_circle(c,8.5*s,f,true,-1.,true)
	var g:=func(L:Array,co:Color):
		var o:=PackedVector2Array();for i in range(0,L.size(),2):o.append(c+Vector2(L[i],L[i+1])*s)
		C.draw_colored_polygon(o,co)
	match k:
		"t":g.call([-5,-1,-5,5.2,5,5.2,5,-1],PAPER);g.call([-7,-.6,0,-7,7,-.6],Color("ffcf70"));g.call([-1.5,5.2,-1.5,1.4,1.5,1.4,1.5,5.2],INK)
		"q":g.call([-2.2,-6.4,2.2,-6.4,1.2,1.4,-1.2,1.4],INK);C.draw_circle(c+Vector2(0,4.4)*s,1.7*s,INK,true,-1.,true)
		"m":C.draw_arc(c+Vector2(0,-3.2)*s,2.7*s,0,TAU,16,PAPER,2.*s,true);g.call([-1.1,-.4,1.1,-.4,1.1,7,-1.1,7],PAPER);g.call([1,3,4,3,4,4.6,1,4.6],PAPER);g.call([1,5.6,3.2,5.6,3.2,7,1,7],PAPER)
		"b":g.call([-6,4.6,-6.8,-3.6,-3,-.2,0,-6,3,-.2,6.8,-3.6,6,4.6],INK);g.call([-4.7,3.4,-5.3,-1,-2.7,1.3,0,-3.4,2.7,1.3,5.3,-1,4.7,3.4],Color("fff0a8"))
		"?":var h:=int(15.*s);u.txt(c-Vector2(0,h*.50),"?",h,PAPER,1,-1.,false)
	if ok:var o:=c+Vector2(8.6,6.8)*s;C.draw_circle(o,5.8*s,INK,true,-1.,true);C.draw_circle(o,4.6*s,Color("4fae54"),true,-1.,true);C.draw_polyline(PackedVector2Array([o+Vector2(-2.4,0)*s,o+Vector2(-.5,2.)*s,o+Vector2(2.6,-2.1)*s]),Color.WHITE,1.5*s,true)
func _key(r:Rect2)->void:   ## what the signs mean, always beside the map
	var x:=r.position.x+6.;var y:=r.position.y+6.
	if a>0:u.btn(Rect2(x,y,r.size.x-12,24),"Whole land",pick.bind(0),{"start":true,"size":15})
	else:u.txt(Vector2(x+2,y+3),"What it means",15,u.GOLD)
	y+=36.;var R:=[["t","Town"],["q","Quest"],["m","Miniboss"],["b","Boss"],["?","Not met yet"],["ok","Done"],["n","Quests left"],["you","You are here"],["go","Next goal"]];var d:=minf(35.,(r.end.y-y-4)/R.size())
	for q in R:
		var c:=Vector2(x+14,y+d*.5-1)
		match q[0]:
			"you":_you(c)
			"go":u._arrow(c+Vector2(0,sin(u.t*4.)*2.),PI*.5,1.1)
			"ok":icon(c,"q",.95,true)
			"n":_badge(c,3,Color("c8a060"),.72,false)
			_:icon(c,q[0],.95)
		u.txt(c+Vector2(18,-7),q[1],14);y+=d
# ---- leaves, snow, sparks
func _falling(q:Rect2)->void:
	var i0:=1 if a==0 else a;var n:=7 if a==0 else 30
	for i in range(i0,7 if a==0 else a+1):
		if not known(i):continue
		var B:Rect2=BOX[i].grow(-70);var F:Array=FALL[i]
		for j in n:
			var h:=fposmod(sin(j*12.9898+i*78.233)*43758.5453,1.);var T:=5.+h*5.;var w:float=u.t/T+h*9.;var e:=w-floorf(w);var g:=fposmod(h*7.13+floorf(w)*.618,1.);var g2:=fposmod(h*3.71+floorf(w)*.382,1.)
			var up:=-1. if i==3 else 1.;var v:=Vector2(B.position.x+g*B.size.x+sin(u.t*1.3+j)*(16. if i!=6 else 0.)+(e*150. if i==6 else 0.),B.position.y+g2*B.size.y+(e-.5)*170.*up);var p:=P(q,v)
			if not q.grow(-5).has_point(p):continue
			var c:=Color(Color.html(F[j%3]),sin(e*PI)*.9);var z:=(1.+h*.7)*(1. if a==0 else 1.5)
			match i:
				1,4,5:u.C.draw_set_transform(p,u.t*(1.+h)+j,Vector2.ONE);u.C.draw_rect(Rect2(-z*1.5,-z*.7,z*3.,z*1.4),c);u.C.draw_set_transform(Vector2.ZERO,0.,Vector2.ONE)
				6:u.C.draw_line(p,p-Vector2(7,8)*z*.6,Color(c,c.a*.7),1.2,true)
				_:u.C.draw_circle(p,z*(.8+.25*sin(u.t*3.+j)),c,true,-1.,true)
