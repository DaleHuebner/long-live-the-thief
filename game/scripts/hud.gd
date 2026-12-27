extends RefCounted
## What stays on the screen while you play: health and moves at the bottom, quests at the top left, the small map at the top right.
var u:Ui
var top:=0.            ## upper edge of the health bar: messages stay above it
var quests:=Rect2()    ## where the quest list is, so that the arrow can keep out of it
const DARK:=Color(.05,.03,.07,.78)
const SLOT:=42.
var boxes:={}

# ---- your moves: what you have, what is still shut, and how to open it
func moves()->Array:
	var P:=G.player;var S:=G.S;var W:=G.weapon();var D:Dictionary=DB.wp(W.w);var o:=[]
	var two:bool=D.th or W.has("boss");var tier:=maxi(1,G.tier())
	o.append({"a":"attack","n":"Attack" if W.w!="ak" else Ak.nm(),"icon":DB.icon(W),"d":D.tr})
	var shield=S.wear.get("shield") if G.has_shield() else null
	o.append({"a":"block","n":"Block","icon":DB.icon(shield) if shield else "res://art/ui/icons/%s-%d-shield.png"%[S.cls,tier],"lock":"No shield" if shield==null else "Two hands" if two else "","d":"Hold it, and hits from the front do %d%% less, for as long as you hold it. You cannot attack with the shield up. You need a shield, and a weapon for one hand."%int(round(P.block_part()*100.))})
	o.append({"a":"dash","n":"Dodge","icon":"res://art/ui/icons/%s-%d-boots.png"%[S.cls,int(S.wear.boots.t) if S.wear.get("boots") else 1],"dots":P.dash_n,"d":"Roll out of the way. Nothing can hurt you in the middle of it. %s in a row, then a short wait.%s"%[G.dash_word(),more_dash()]})
	var need:=0 if W.has("boss") or S.flags.has("dream") else int(D.sk)
	o.append({"a":"special","n":DB.BOSSW[W.c][2] if W.has("boss") else D.sp,"icon":DB.icon(W),"glow":true,"lock":"" if G.skill(S.cls)>=need else "Skill %d"%need,"cd":P.spec_cd,"of":8.,"d":DB.BOSSW[W.c][3] if W.has("boss") else D.spd})
	var other=S.weapons[1-int(S.cur)]
	o.append({"a":"w1" if int(S.cur)==1 else "w2","n":"Swap","icon":DB.icon(other) if other else "","lock":"" if other else "Swap","off":G.fighting(),"d":"Take your other weapon in hand. Only outside of a fight."})
	o.append({"a":"flask","n":"Heal","icon":"res://art/ui/icons/flask.png","count":P.flask,"off":P.flask<=0,"call":P.flask>0 and P.hp<P.maxhp*.4,"d":"The healing flask gives back %d%% of your health. Fires and beds fill it again."%int(round(G.sip()*100.))})
	return o

func more_dash()->String:   ## which boss teaches you the next one, without a name
	for i in[1,3,5]:if not G.S.beaten.has("b%d"%i):return " You learn one more when you beat the boss of area %d."%i
	return ""
func box(r:Rect2,fill:Color,edge:Color,w:=1.,round_:=7.)->void:
	var k:=str(fill,edge,w,round_);var b:StyleBoxFlat=boxes.get(k)
	if b==null:
		if boxes.size()>400:boxes.clear()
		b=StyleBoxFlat.new();b.bg_color=fill;b.border_color=edge;b.set_border_width_all(1);b.set_corner_radius_all(int(round_));b.anti_aliasing=true;b.border_width_left=int(ceil(w));b.border_width_right=int(ceil(w));b.border_width_top=int(ceil(w));b.border_width_bottom=int(ceil(w));boxes[k]=b
	u.C.draw_style_box(b,r)

## the key or button for a move, drawn as a small cap around its center
func cap(at:Vector2,a:String,on:=true,as_:="")->void:
	var ink=Ui.GOLD if on else Color("9a8c80");var pad:=G.input.pad;var back:=Color("2a1c1a");var C=u.C
	if not pad and a in["attack","block"]:   # a mouse with the button to press lit up
		var r:=Rect2(at-Vector2(7,9),Vector2(14,18));box(r,back,Color("c8a060") if on else Color("6a5c50"),1.,6.)
		var left:=a=="attack";var x:=r.position.x+(2. if left else 7.5)
		C.draw_rect(Rect2(x,r.position.y+2.5,4.5,5.5),ink);C.draw_line(Vector2(at.x,r.position.y+2),Vector2(at.x,r.position.y+8),back,1.);C.draw_line(Vector2(r.position.x+2,r.position.y+8.6),Vector2(r.end.x-2,r.position.y+8.6),Color("c8a060") if on else Color("6a5c50"),1.)
		return
	if pad and a in["w1","w2","quest"]:   # the cross on a controller with one arm lit up
		for d in[Vector2(-1,0),Vector2(1,0),Vector2(0,-1),Vector2(0,1)]:
			var lit:bool=d=={"w1":Vector2(-1,0),"w2":Vector2(1,0),"quest":Vector2(0,-1)}[a]
			C.draw_rect(Rect2(at+d*5.-Vector2(3.5,3.5),Vector2(7,7)),Color(.05,.03,.06))
			C.draw_rect(Rect2(at+d*5.-Vector2(2.5,2.5),Vector2(5,5)),ink if lit else Color("5a4c46"))
		C.draw_rect(Rect2(at-Vector2(2.5,2.5),Vector2(5,5)),Color("5a4c46"));return
	var n:=as_ if as_!="" else G.input.name(a);var w:=maxf(16.,u.width(n,13)+9);box(Rect2(at-Vector2(w*.5,8),Vector2(w,16)),back,Color("c8a060") if on else Color("6a5c50"),1.,8. if pad and n.length()==1 else 4.)
	u.txt(at+Vector2(0,-5.4),n,13,ink,1,-1.,false)

func lock(at:Vector2,k:=1.)->void:
	var c:=Color("d8ccb8");u.C.draw_arc(at-Vector2(0,2.*k),3.6*k,PI,TAU,12,Color(.05,.03,.06),3.4*k);u.C.draw_arc(at-Vector2(0,2.*k),3.6*k,PI,TAU,12,c,1.6*k)
	u.C.draw_rect(Rect2(at+Vector2(-6,-2)*k,Vector2(12,9)*k),Color(.05,.03,.06));u.C.draw_rect(Rect2(at+Vector2(-5,-1)*k,Vector2(10,7)*k),c);u.C.draw_rect(Rect2(at+Vector2(-1,1)*k,Vector2(2,3)*k),Color("3a2a20"))

func slot(m:Dictionary,r:Rect2)->void:
	var shut:bool=m.get("lock","")!="";var off:bool=shut or m.get("off",false);var cd:float=m.get("cd",0.);var glow:=G.glow_color();var C=u.C
	var ready:bool=not off and cd<=0. and int(m.get("dots",1))>0
	var edge:=Color("6a5a50")
	if ready:edge=Color("d8a850")
	if ready and m.get("glow",false):edge=glow
	if m.get("call",false):edge=Color("ff7a68").lerp(Ui.GOLD,.5+.5*sin(u.t*7.))
	if ready and m.get("glow",false) or m.get("call",false):box(r.grow(2.5),Color(edge,.22),Color(edge,.32),1.,9.)
	box(r,DARK,edge,2.)
	var ago:float=u.t-u.sp_t
	if m.a=="special" and ago<.6:   # used just now: the button bursts open
		var q_:=ago/.6;for i in 3:box(r.grow(3.+(22.+i*7.)*q_),Color(glow,.30*(1.-q_)*(1. if i==0 else 0.)),Color(glow.lerp(Color.WHITE,.5),(1.-q_)*(1.-i*.28)),2.5,11.)
	if m.get("glow",false) and not shut:   # the special move: your weapon in a burst of light
		var turn=u.t*.35 if ready else 0.;var a_:=.55 if ready else .16
		for i in 8:
			var d:=Vector2.from_angle(turn+TAU*i/8.);var n:=Vector2(-d.y,d.x);var far:=18. if i%2==0 else 14.
			C.draw_colored_polygon(PackedVector2Array([r.get_center()+n*2.6,r.get_center()+d*far,r.get_center()-n*2.6]),Color(glow,a_))
		C.draw_circle(r.get_center(),9.,Color(glow,a_*.6))
	if m.icon!="":u.fit(m.icon,r.grow(-5.),Color(.30,.28,.34,.9) if shut else Color(.6,.58,.62) if off else Color.WHITE,1.2)
	if cd>0. and not shut:   # how long until it is back
		var pt:PackedVector2Array=[r.get_center()];var k:=clampf(cd/float(m.of),.02,1.)
		for i in 21:
			var a:=-PI*.5-TAU*k*i/20.;var d:=Vector2(cos(a),sin(a));pt.append(r.get_center()+d*minf(19./maxf(absf(d.x),.001),19./maxf(absf(d.y),.001)))
		if k<.98:C.draw_colored_polygon(pt,Color(.04,.02,.08,.68))
		else:C.draw_rect(r.grow(-2),Color(.04,.02,.08,.68))
		u.txt(r.get_center()-Vector2(0,8),"%d"%ceili(cd),20,Color.WHITE,1)
	if shut:lock(r.get_center()-Vector2(0,3),1.25)
	if m.has("dots"):var dn:int=G.max_dash();var gap:float=minf(10.,30./maxf(dn-1,1.));for i in dn:var p:=Vector2(r.get_center().x+(i-(dn-1)*.5)*gap,r.position.y+7);C.draw_circle(p,4.,Color(.05,.03,.06));C.draw_circle(p,2.9,Color("9fe0ff") if i<int(m.dots) else Color("3a4a5c"));if i==dn-1 and G.S.flags.has("dash_new"):C.draw_circle(p,6.5+2.*sin(u.t*5.),Color(1.,.9,.5,.35));C.draw_circle(p,3.4,Color("fff0a0") if i<int(m.dots) else Color("8a7a40"))
	if m.has("count"):u.txt(Vector2(r.end.x-4,r.position.y+2),"x%d"%int(m.count),15,Ui.INK if int(m.count)>0 else Color("ff9a88"),2)
	cap(Vector2(r.get_center().x,r.end.y),m.a,not off)

func bottom()->void:
	var P:=G.player;var c:String=G.S.cls;var s=u.sz;var C=u.C
	var L:=moves();var wide:=[];var all:=0.
	for m in L:var w:=clampf(u.width(m.n,12)+8. if m.a=="special" and m.lock=="" else 0.,SLOT+16.,100.);wide.append(w);all+=w
	var x=s.x*.5-all*.5;var y=s.y-68.
	for i in L.size():
		var m:Dictionary=L[i];var r:=Rect2((x+(wide[i]-SLOT)*.5),y,SLOT,SLOT);slot(m,r)
		var shut:bool=m.get("lock","")!=""
		u.txt(Vector2(x+wide[i]*.5,y+SLOT+9),m.lock if shut else m.n,12,Ui.DIM if shut else Ui.INK,1);x+=wide[i]
	# health, in the shape of your weapon
	var tr:=clampi(maxi(1,int(G.weapon().t)),1,6);var bn:="bar-%s-%d"%[c,tr]
	if u.tb.is_empty():u.tb=JSON.parse_string(FileAccess.get_file_as_string("res://art/ui/bars/fill-start-end.json"))
	var E=Ui.tex("res://art/ui/bars/%s-empty.png"%bn);var z=E.get_size();var o:=Vector2(roundf((s.x-z.x)*.5),y-13.-z.y);var f:Array=u.tb[bn];top=o.y
	C.draw_texture(E,o)
	for q in[["lag",u.lag],["full",clampf(P.hp/P.maxhp,0.,1.)]]:
		var wx:=roundf(lerpf(f[0],f[1],q[1]))
		if q[1]>=.999:wx=z.x
		if q[1]>0. and c=="ranged":   # above the leather only whole arrows: a missing one is a faint outline
			var ax=lerpf(f[0],f[1],clampf(ceilf(q[1]*10.-.5),1.,10.)/10.) if q[1]<.999 else z.x;var Tx=Ui.tex("res://art/ui/bars/%s-%s.png"%[bn,q[0]])
			C.draw_texture_rect_region(Tx,Rect2(o,Vector2(ax,33.)),Rect2(0,0,ax,33.));C.draw_texture_rect_region(Tx,Rect2(o+Vector2(0,33.),Vector2(wx,z.y-33.)),Rect2(0,33.,wx,z.y-33.))
		elif q[1]>0.:C.draw_texture_rect_region(Ui.tex("res://art/ui/bars/%s-%s.png"%[bn,q[0]]),Rect2(o,Vector2(wx,z.y)),Rect2(0,0,wx,z.y))
	_life(c,o,f,clampf(P.hp/P.maxhp,0.,1.))
	u.txt(o+Vector2((f[0]+f[1])*.5,34. if c=="ranged" else 20. if c=="magic" else 19.),"%d / %d"%[int(ceil(P.hp)),int(P.maxhp)],15,Color.WHITE,1)
	if P.fight_shield>0.:u.txt(o+Vector2(z.x+8,z.y*.5-7),"+%d"%int(P.fight_shield),15,Color("bfe8ff"))
	# level, and the way to the next one
	u.fit("res://art/ui/frames/badge-%s.png"%c,Rect2(o.x-34,o.y+z.y*.5-16,28,33));u.txt(Vector2(o.x-20,o.y+z.y*.5-8),str(G.lv()),16,Ui.INK,1)
	if G.lv()<50:
		var need:=G.lv()<G.cap();var b:=Rect2(s.x*.5-90,y-10,180,5);box(b,Color(.05,.03,.06,.9),Color(.05,.03,.06,.9),1.,2.);C.draw_rect(Rect2(b.position+Vector2(1,1),Vector2(178*clampf(G.S.pts[c]/100.,0,1),3)),Ui.GOLD if need else Color("a08060"))
	# what is on you right now
	top-=u.sc.more.row(s.x*.5,top)
	if G.dev():u.txt(Vector2(s.x-12,s.y-20),"Dev mode",13,Ui.GOLD,2)

## what moves in the health bar: sparks at the hot end of the blade, arrows that fly out of the quiver, bubbles and waves in the flask
var bits:=[];var bar_hp:=-1.;var bar_c:="";var bar_t:=0.
func _life(c:String,o:Vector2,f:Array,q:float)->void:
	var C=u.C;var dt:=clampf(u.t-bar_t,0.,.1);bar_t=u.t;var x:float=o.x+lerpf(f[0],f[1],q)
	if bar_c!=c or bar_hp<0.:bar_c=c;bar_hp=q;bits.clear()
	if q<bar_hp-.004:
		if c=="ranged":
			for i in range(int(ceil(q*10.-.5)),int(ceil(bar_hp*10.-.5))):bits.append({"k":"arrow","p":Vector2(o.x+lerpf(f[0],f[1],(i+.5)/10.),o.y+16),"v":Vector2(randf_range(20,60),-randf_range(90,130)),"a":0.,"l":.8})
		else:
			for i in 9:bits.append({"k":"spark" if c=="melee" else "drop","p":Vector2(x+randf_range(-3,3),o.y+27+randf_range(-8,8)),"v":Vector2(randf_range(5,80),randf_range(-85,10)),"a":0.,"l":randf_range(.35,.7)})
	bar_hp=q
	if q>0. and q<1. and c=="melee":   # the line between hot and cold steel glows, and lets go of an ember now and then
		var g:=.65+.35*sin(u.t*7.);C.draw_rect(Rect2(x-3,o.y+19.6,5,15),Color(1.,.72,.3,.35*g));C.draw_rect(Rect2(x-1.2,o.y+19.6,2,15),Color(1.,.93,.7,.9))
		if randf()<dt*5.:bits.append({"k":"spark","p":Vector2(x,o.y+27+randf_range(-7,7)),"v":Vector2(randf_range(-6,10),randf_range(-26,-12)),"a":0.,"l":randf_range(.5,.9)})
	if q>0. and c=="magic":
		for i in 6:   # bubbles wander up the flask toward the cork
			var l:=(x-3.)-(o.x+52.);var k:=fposmod(u.t*(.05+.015*i)+i*.37,1.);if l>8.:C.draw_circle(Vector2(o.x+52+l*k,o.y+28+sin(u.t*2.+i*2.)*4.),.9+.35*(i%3),Color(1.,.8,.8,.55*sin(k*PI)))
		if q<1. and x>o.x+50.:   # the surface moves
			var L:=PackedVector2Array()
			for i in 8:L.append(Vector2(x+sin(u.t*5.+i*.9)*1.7+1.,o.y+21+i*2.))
			var B:=L.duplicate();B.append(Vector2(x-2.5,o.y+35));B.append(Vector2(x-2.5,o.y+21));C.draw_colored_polygon(B,Color("d02c3c"));C.draw_polyline(L,Color(1.,.82,.8,.9),1.2,true)
	if q<.3:   # low: the edge of the bar beats like a heart
		var g:=pow(.5+.5*sin(u.t*6.),3.);C.draw_rect(Rect2(o.x+f[0],o.y+(46.5 if c=="ranged" else 36.),(f[1]-f[0]),1.5),Color(1.,.4,.35,.75*g))
	for b in bits:
		b.a+=dt;b.p+=b.v*dt;b.v.y+=dt*(260. if b.k!="spark" else 60.);var e=1.-b.a/b.l
		if e<=0.:continue
		if b.k=="arrow":
			var d:Vector2=b.v.normalized();var n:=Vector2(-d.y,d.x);C.draw_line(b.p-d*13.,b.p+d*13.,Color(.86,.7,.48,e),2.,true)
			for k in[-1.,1.]:C.draw_colored_polygon(PackedVector2Array([b.p-d*4.,b.p-d*8.+n*5.*k,b.p-d*16.+n*5.*k,b.p-d*13.]),Color(.94,.3,.3,e))
		else:C.draw_circle(b.p,1.7*e+.5,Color(1.,.8,.4,e) if b.k=="spark" else Color(1.,.45,.5,e))
	bits=bits.filter(func(b):return b.a<b.l)
## the buttons that are easy to forget, at the bottom left
func keys()->void:
	var L:=[["menu","Pause"],["map","Map and bag"],["zoom","Zoom"]] if G.input.pad else [["menu","Pause"],["bag","Bag"],["zoom","Zoom"]]
	if u.sz.x<900.:return
	var y=u.sz.y-10.-L.size()*19.;var cw:=0.;var N:=[]
	for q in L:var n:=G.input.name(q[0]) if q[0]!="zoom" or not G.input.pad else "R3";N.append(n);cw=maxf(cw,maxf(16.,u.width(n,13)+9))
	for i in L.size():cap(Vector2(12+cw*.5,y+8),L[i][0],false,N[i]);u.txt(Vector2(18+cw,y+2),L[i][1],13,Ui.INK);y+=19.
# ---- your gravestone
const ICE:=Color("8fe4ff")
func grave_at()->Vector3:   ## where the light blue arrow points: the closest gravestone, or the way to it
	var b:=Vector3.INF;var far:=1e9;var m:=99
	for g in G.S.get("graves",[]):
		if g.map==G.map_id:var p:=Vector3(g.x,0,g.z);var d:=p.distance_to(G.player.position);if d<far:far=d;b=p
	if b!=Vector3.INF:return b
	for g in G.S.get("graves",[]):
		if not G.quest.graph.has(G.map_id) or not G.quest.graph.has(g.map):continue
		var n:int=G.quest.steps_to(g.map)
		if n<m:m=n;b=G.quest.way(g.map)
	return b
func grave_mark()->void:
	var p:=grave_at();if p==Vector3.INF or not G.S.opt.get("arrow",true) and G.S.graves.all(func(g):return g.map!=G.map_id):return
	var s=u.sz;var q:Vector2=u.at_screen(p+Vector3(0,2.2,0));var bob:=sin(u.t*4.+1.)*3.
	if Rect2(30,60,s.x-60,s.y-120).has_point(q) and clear_of(q)==q:u._arrow(q+Vector2(0,bob),PI*.5,1.,ICE);return
	var c=s*.5;var d=q-c;var k:=minf((s.x*.5-52)/maxf(absf(d.x),.01),(s.y*.5-64)/maxf(absf(d.y),.01));u._arrow(clear_of(c+d*minf(k,1.))+d.normalized()*bob,d.angle(),.9,ICE)
# ---- quests
func diamond(p:Vector2,on:bool)->void:
	var k:=5. if on else 4.;var P:=PackedVector2Array([p+Vector2(0,-k),p+Vector2(k,0),p+Vector2(0,k),p+Vector2(-k,0)]);u.C.draw_colored_polygon(P,Ui.GOLD if on else Color("4a3c34"));P.append(P[0]);u.C.draw_polyline(P,Color("c8a060"),1.,true)
var far_c:=["","",-9.]
func _far(id:String)->String:   ## the place of the quest, looked up now and then
	if far_c[0]!=id+G.map_id or u.t-float(far_c[2])>1.:var i:Dictionary=G.quest.info(id);far_c=[id+G.map_id,str(i.get("map","")),u.t]
	return far_c[1]
func star(p:Vector2,r:float,c:=Ui.GOLD)->void:   ## the mark of the main story
	var P:=PackedVector2Array();for i in 10:P.append(p+Vector2.from_angle(-PI*.5+i*PI/5.)*(r if i%2==0 else r*.45))
	var O:=P.duplicate();O.append(P[0]);u.C.draw_polyline(O,Color(.05,.03,.06),2.4,true);u.C.draw_colored_polygon(P,c)
func ring(p:Vector2,r:float,c:=Color("b8d0e8"))->void:u.C.draw_arc(p,r,0,TAU,20,Color(.05,.03,.06),3.6,true);u.C.draw_arc(p,r,0,TAU,20,c,1.8,true)   ## and of a side story
func quest_list()->void:   ## the main story first, the side stories below it, and what you follow written out
	var ob:Array=G.quest.objective();quests=Rect2()
	var L:Array=G.quest.taken();var act:String=G.quest.active();var main:=L.filter(func(q):return q.id=="");var side:=L.filter(func(q):return q.id!="")
	if ob.is_empty() and L.is_empty():return
	var where:=""   # how far it is: in steps when it is here, in places when it is not
	if not ob.is_empty():
		var mk:Vector3=G.quest.marker();var im:String=_far(act);if im!="" and im!=G.map_id:where="%s, %s"%[u.sc.place(im),G.quest.far_text(im).to_lower()]
		elif mk!=Vector3.INF:var d:=int(mk.distance_to(G.player.position)/1.4);if d>6:where="%d steps away"%d
	var w:=236.;var th:float=0. if ob.is_empty() else u.pheight(ob[1],w-22,15)+20.+(17. if where!="" else 0.)
	side=side.filter(func(q):return q.id==act)+side.filter(func(q):return q.id!=act).slice(0,3);var up:String=next_up()
	var on_main:=act=="" and not ob.is_empty();var h:=10.
	if on_main or not main.is_empty():h+=16.+(th if on_main else 18.)
	if not side.is_empty():h+=(8. if h>10. else 0.)+16.+side.size()*17.+(th-17. if not on_main else 0.)
	if L.size()>1:h+=20.
	if up!="":h+=24.
	quests=Rect2(12,12,w+8,h);box(quests,Color(.05,.03,.07,.72),Color("6a4a30"),1.,7.);var x:=20.;var y:=18.;var line:=func(y:float):u.C.draw_rect(Rect2(x,y+3,w-8,1),Color("6a4a30"))
	var full:=func(y:float):
		diamond(Vector2(x+5,y+7),true);u.txt(Vector2(x+16,y),clip(ob[0],w-24,16),16,Ui.GOLD);u.para(Vector2(x+16,y+19),ob[1],w-22,15);var k:=20.+u.pheight(ob[1],w-22,15)
		if where!="":u.txt(Vector2(x+16,y+k),where,13,Color("d8b880"))
	if on_main or not main.is_empty():
		star(Vector2(x+5,y+6),6.);u.txt(Vector2(x+16,y),"Main story",13,Color("ffe6a8"));y+=16
		if on_main:full.call(y);y+=th
		else:diamond(Vector2(x+5,y+7),false);u.txt(Vector2(x+16,y),clip(main[0].t,w-26,14),14,Ui.DIM);y+=18
	if not side.is_empty():
		if y>20.:line.call(y);y+=8
		ring(Vector2(x+5,y+6),3.6);u.txt(Vector2(x+16,y),"Side stories" if side.size()>1 else "Side story",13,Color("c8dcf0"));y+=16
		for q in side:
			if q.id==act and not ob.is_empty():full.call(y);y+=th
			else:diamond(Vector2(x+5,y+7),false);u.txt(Vector2(x+16,y),clip(q.t,w-26,14),14,Ui.DIM);y+=17
	if up!="":line.call(y);y+=8;u.txt(Vector2(x+2,y),clip(up,w-10,13),13,Color("a8e08a"));y+=16
	if L.size()>1:cap(Vector2(x+7,y+9),"quest");u.txt(Vector2(x+22,y+3),"Pick a quest to follow",13,Ui.INK)
var up_c:=["",-9.]
func next_up()->String:   ## the next better piece you can make, and what is still missing for it
	if u.t-float(up_c[1])>1.:up_c=[G.next_piece(),u.t]
	return up_c[0]
## the ways out of a place: their names, once you come close to one
func exits()->void:
	if G.world.j.kind=="inside" or G.quest.scene:return
	for e in G.world.j.exits:
		var p:=Vector3(e.x,0,e.z);var d:=p.distance_to(G.player.position);if d>11.:continue
		var a:=clampf((11.-d)/2.5,0.,1.);var q:Vector2=u.at_screen(p+Vector3(0,1.9,0));var s:String=u.sc.place(e.to);var no_:bool=G.no_exit or G.quest.blocked(e.to)!="";var w:=u.width(s,16)+40.
		q.x=clampf(q.x,w*.5+10.,u.sz.x-w*.5-10.);q.y=clampf(q.y,30.,(top if top>0. else u.sz.y)-46.);q=clear_of(q);var c:=Ui.GOLD if not no_ else Ui.DIM
		box(Rect2(q-Vector2(w*.5,12),Vector2(w,24)),Color(.05,.03,.07,.78*a),Color(c,.8*a),1.,6.);u.txt(q+Vector2(-w*.5+28.,-8),s,16,Color(Ui.INK if not no_ else Ui.DIM,a))
		if no_:lock(q+Vector2(-w*.5+14.,0),.9)
		else:u._arrow(q+Vector2(-w*.5+14.+sin(u.t*4.)*1.5,0),Vector2(e.dx,e.dz).angle(),.75,Color(c,a))
## what runs out or fills up in a quest: large, in the middle, over your health
var met:=-1.;var met_a:=0.
func meter()->void:
	var v:float=G.quest.meter;met_a=move_toward(met_a,1. if v>=0. else 0.,4.8*u.get_process_delta_time())
	if v>=0.:met=v if met<0. else lerpf(met,v,1.-exp(-26.*u.get_process_delta_time()))
	if met_a<=0.:met=-1.;return
	var w:=minf(300.,u.sz.x*.4);var r:=Rect2((u.sz.x-w)*.5,(top if top>0. else u.sz.y-60.)-40.,w,15.);var c:Color=G.quest.meter_c;var C=u.C;var warn:bool=G.quest.meter_w and sin(u.t*14.)>0.
	if G.quest.note!="":u.txt(Vector2(u.sz.x*.5,r.position.y-20.),G.quest.note,15,Color(Color("ff9080") if warn else Ui.INK,met_a),1)
	box(r.grow(2.),Color(.05,.03,.07,.82*met_a),Color(Color("ff5a40") if warn else c.darkened(.25),met_a),1.5,8.);var f:=r.grow(-2.);f.size.x*=clampf(met,0.,1.)
	if f.size.x>1.:C.draw_rect(f,Color(c.darkened(.15),met_a));C.draw_rect(Rect2(f.position,Vector2(f.size.x,4.)),Color(c.lightened(.45),.7*met_a));C.draw_rect(Rect2(f.end.x-2.,f.position.y,2.,f.size.y),Color(1,1,1,.8*met_a))
	if G.quest.meter_eye>=0.:_eye(Vector2(r.position.x-26.,r.get_center().y),G.quest.meter_eye,G.quest.meter_left,c,met_a)
	for i in range(1,4):C.draw_rect(Rect2(r.position.x+w*i*.25,r.position.y+2.,1.,r.size.y-4.),Color(0,0,0,.35*met_a))
## the eye of something that sleeps: shut, half open, open. The ring around it runs down until it changes
var eye_o:=0.
func _eye(at:Vector2,open:float,left:float,c:Color,al:float)->void:
	var C=u.C;eye_o=lerpf(eye_o,open,.25);C.draw_circle(at,19.,Color(.05,.03,.07,.85*al));C.draw_arc(at,16.5,-PI*.5,-PI*.5+TAU*left,40,Color(c,al),3.5,true)
	var h:=8.*eye_o;var a:=PackedVector2Array();var n:=14
	for i in n+1:var x:=-11.+22.*i/n;a.append(at+Vector2(x,-h*(1.-x*x/121.)))
	for i in range(n,-1,-1):var x:=-11.+22.*i/n;a.append(at+Vector2(x,h*(1.-x*x/121.)+.01))
	if h>1.:
		C.draw_colored_polygon(a,Color(1.,.97,.85,al));C.draw_circle(at,minf(h*.86,5.6),Color(c.darkened(.2),al));C.draw_circle(at,minf(h*.5,2.6),Color(.08,.04,.08,al))
	var lid:=a.slice(0,n+1) if h>1. else PackedVector2Array([at+Vector2(-11,0),at+Vector2(-6,2.6),at+Vector2(0,3.6),at+Vector2(6,2.6),at+Vector2(11,0)]);C.draw_polyline(lid,Color(Ui.INK,al),2.2,true)
	if h>1.:C.draw_polyline(a.slice(n+1),Color(Ui.INK,al),1.6,true)
func clip(s:String,w:float,size:int)->String:
	if u.width(s,size)<=w:return s
	while s.length()>3 and u.width(s+"...",size)>w:s=s.left(-1)
	return s.strip_edges()+"..."

# ---- the small map
const R:=58.          ## its radius on the screen
const SEE:=25.        ## how many steps it shows
func house(at:Vector2,k:float)->void:   ## the mark of your house on the maps, in the colors you picked
	var H:Dictionary=u.sc.house_look();var ink:=Color("1a1218");var C=u.C;var P:Dictionary=u.sc.PAINT
	C.draw_colored_polygon(PackedVector2Array([at+Vector2(-8.6,1)*k,at+Vector2(0,-9.2)*k,at+Vector2(8.6,1)*k,at+Vector2(8.6,2.4)*k,at+Vector2(6.8,2.4)*k,at+Vector2(6.8,8)*k,at+Vector2(-6.8,8)*k,at+Vector2(-6.8,2.4)*k,at+Vector2(-8.6,2.4)*k]),ink)
	C.draw_rect(Rect2(at+Vector2(-5.4,0)*k,Vector2(10.8,6.8)*k),Color("e8d8b8"));C.draw_colored_polygon(PackedVector2Array([at+Vector2(-7.2,1)*k,at+Vector2(0,-7.6)*k,at+Vector2(7.2,1)*k]),Color.html(P[H.roof][3]));C.draw_rect(Rect2(at+Vector2(-1.7,2.2)*k,Vector2(3.4,4.6)*k),Color.html(P[H.door][2]))
var gath:=[];var gath_t:=-9.;var gath_m:=""
## trees and rocks of this place that you can take materials from: where, a tree or a rock, there now or still growing back
func gathers()->Array:
	if gath_m!=G.map_id or u.t-gath_t>.5:
		gath_m=G.map_id;gath_t=u.t;gath.clear()
		for n in G.world.get_children():if n is Gatherable:gath.append([n.position,n.tree,n.here and G.tool_no("hatchet" if n.tree else "pickaxe",n.ar)==""])
	return gath
const RIM:=["c8a060","c89a5a","b8c4d0","5fb8c8","a07ae0","ffd060","8aa0ff"]
const ORE:=["ffb070","ff9a5a","b8d0e8","7fe0ff","d09aff","fff0b0","ff9ad8"]
func gather_mark(p:Vector2,tree:bool,here:bool,s:=1.)->void:   ## a small tree or a small cut stone, faint while it grows back
	var C=u.C;var K:=Color(.05,.03,.06,1. if here else .4);var a:=1. if here else .4;var P_:PackedVector2Array
	if tree:P_=PackedVector2Array([p+Vector2(0,-5.2)*s,p+Vector2(4.,1.6)*s,p+Vector2(1.1,1.6)*s,p+Vector2(1.1,4.)*s,p+Vector2(-1.1,4.)*s,p+Vector2(-1.1,1.6)*s,p+Vector2(-4.,1.6)*s])
	else:P_=PackedVector2Array([p+Vector2(-1.8,-3.6)*s,p+Vector2(2.2,-3.2)*s,p+Vector2(4.2,.6)*s,p+Vector2(2.4,3.4)*s,p+Vector2(-2.8,3.4)*s,p+Vector2(-4.2,0)*s])
	var O:=P_.duplicate();O.append(P_[0]);C.draw_polyline(O,K,2.6*s,true)
	if tree:C.draw_colored_polygon(PackedVector2Array([P_[0],P_[1],P_[6]]),Color(.62,.95,.4,a));C.draw_rect(Rect2(p+Vector2(-1.1,1.6)*s,Vector2(2.2,2.4)*s),Color(.7,.45,.25,a))
	else:C.draw_colored_polygon(P_,Color(Color(ORE[clampi(int(G.world.j.area),0,6)]),a));C.draw_line(P_[5],p+Vector2(.6,-.4)*s,Color(1,1,1,.7*a),1.*s,true)
func minimap()->void:
	var W=G.world;var m:Texture2D=W.mini
	if m==null:return
	var C=u.C;var c0:=Vector2(u.sz.x-R-18,R+20);var me:=G.player.position;var k:=R/SEE;var ar:=clampi(int(W.j.area),0,6)
	C.draw_circle(c0+Vector2(0,2),R+7,Color(.03,.02,.04,.55));C.draw_circle(c0,R,Color("17121e"))
	var pt:=PackedVector2Array();var uv:=PackedVector2Array();var size:=Vector2(W.gw,W.gh*World.MZ);var mid:=Vector2(me.x,me.z*World.MZ)+size*.5
	for i in 48:var d:=Vector2.from_angle(TAU*i/48.);pt.append(c0+d*R)
	var lo:=c0+(-mid)*R/SEE;var hi:=c0+(size-mid)*R/SEE;var MR:=PackedVector2Array([lo,Vector2(hi.x,lo.y),hi,Vector2(lo.x,hi.y)]);var tc:=Color.WHITE.lerp(G.quest.tint,.7)   # nothing is drawn past the edge of the picture
	for P_ in Geometry2D.intersect_polygons(pt,MR):
		uv.clear();for q in P_:uv.append(((q-lo)/(hi-lo)).clamp(Vector2(.002,.002),Vector2(.998,.998)))
		if not Geometry2D.triangulate_polygon(P_).is_empty():C.draw_polygon(P_,PackedColorArray([tc]),uv,m)
	var fd:=4.5*R/SEE;var bk:=Color("17121e")   # and it fades out toward that edge
	for E_ in[[lo,Vector2(hi.x,lo.y),Vector2(0,1)],[Vector2(lo.x,hi.y),hi,Vector2(0,-1)],[lo,Vector2(lo.x,hi.y),Vector2(1,0)],[Vector2(hi.x,lo.y),hi,Vector2(-1,0)]]:
		for P_ in Geometry2D.intersect_polygons(pt,PackedVector2Array([E_[0],E_[1],E_[1]+E_[2]*fd,E_[0]+E_[2]*fd])):
			var cs:=PackedColorArray();for q in P_:cs.append(Color(bk,clampf(1.-(q-E_[0]).dot(E_[2])/fd,0.,1.)))
			if not Geometry2D.triangulate_polygon(P_).is_empty():C.draw_polygon(P_,cs)
	# what you look at: a cone of light
	var an:float=-G.player.yaw+PI*.5;var co:=PackedVector2Array([c0]);var cc:=PackedColorArray([Color(1.,.95,.75,.4)])
	for i in 9:co.append(c0+Vector2.from_angle(an+(i-4)*.13)*R*.62);cc.append(Color(1.,.95,.75,0.))
	C.draw_polygon(co,cc)
	for i in 5:C.draw_arc(c0,R-1.5-i*3.,0,TAU,48,Color(.05,.03,.06,.42-.08*i),3.2)   # darker toward the rim, like looking through a glass
	var at:=func(p:Vector3)->Vector2:return Vector2(p.x-me.x,(p.z-me.z)*World.MZ)*k
	for g in gathers():
		var q:Vector2=at.call(g[0]);if q.length()<R-6:gather_mark(c0+q,g[1],g[2])
	if W.spots.has("fire"):
		var q:Vector2=at.call(W.spot("fire"))
		if q.length()<R-5:C.draw_circle(c0+q,6.+sin(u.t*6.),Color(1.,.6,.2,.25));dot(c0+q,2.8,Color("ff9a40"))
	for q_ in[["cart","ffd98a"],["work","e8c090"],["board","e8c090"]]:
		if W.j.kind=="town" and W.spots.has(q_[0]):var q:Vector2=at.call(W.spot(q_[0]));if q.length()<R-5:var r:=Rect2(c0+q-Vector2(2.6,2.2),Vector2(5.2,4.4));C.draw_rect(r.grow(1.2),Color(.05,.03,.06));C.draw_rect(r,Color(q_[1]))
	if W.spots.has("door_home"):var q:Vector2=at.call(W.spot("door_home")-Vector3(0,0,3.));house(c0+q.limit_length(R-8.),1.)
	for n in G.npcs:
		if is_instance_valid(n):var q:Vector2=at.call(n.position);if q.length()<R-4:dot(c0+q,2.4,Color("8fe08a"))
	for e in G.enemies:
		if is_instance_valid(e) and e.alive() and e.hidden_<.5:
			var q:Vector2=at.call(e.position)
			if q.length()<R-4:
				if e.st in["chase","act"]:C.draw_circle(c0+q,6.+2.*sin(u.t*9.),Color(1.,.3,.2,.3))
				dot(c0+q,4.6 if e is Boss else 3.4 if e.d.u else 2.5,Color("f0604c"))
	# the rim: a ring of metal in the color of the area, north, and the ways out
	C.draw_arc(c0,R+2.5,0,TAU,72,Color(.05,.03,.06),8.,true);C.draw_arc(c0,R+2.5,0,TAU,72,Color(RIM[ar]).darkened(.35),5.,true);C.draw_arc(c0,R+1.4,0,TAU,72,Color(RIM[ar]),1.6,true);C.draw_arc(c0,R+4.,PI*1.05,PI*1.75,30,Color(1,1,1,.45),1.,true)
	for i in 16:
		if i%4!=0:var d:=Vector2.from_angle(TAU*i/16.);C.draw_line(c0+d*(R+1.),c0+d*(R+4.),Color(.05,.03,.06,.8),1.,true)
	for i in[0,1,2]:diamond(c0+Vector2.from_angle(PI*.5*i)*(R+2.5),true)
	for e in W.j.exits:
		if e.has("spawn"):continue
		var q:Vector2=at.call(Vector3(e.x,0,e.z));var far:=q.length()>R-7;var p:=c0+(q.normalized()*(R+2.5) if far else q);dot(p,3.,Ui.INK)
		if not far:C.draw_arc(p,5.6,0,TAU,16,Color(1,1,1,.5),1.,true)
	C.draw_circle(c0+Vector2(0,-R-3),8.,Color(.05,.03,.06));C.draw_circle(c0+Vector2(0,-R-3),6.8,Color(RIM[ar]).darkened(.3));u.txt(c0+Vector2(0,-R-11),"N",13,Color.WHITE,1)
	var mk:Vector3=G.quest.marker()
	if mk!=Vector3.INF:
		var q:Vector2=at.call(mk)
		if q.length()<R-7:C.draw_circle(c0+q,8.+1.4*sin(u.t*5.),Color(1.,.85,.35,.28));dot(c0+q,4.2+.7*sin(u.t*5.),Ui.GOLD)
		else:u._arrow(c0+q.normalized()*(R-6),q.angle(),.75)
	var gv:=grave_at()
	if gv!=Vector3.INF:
		var q:Vector2=at.call(gv)
		if q.length()<R-7:dot(c0+q,3.8,ICE)
		else:u._arrow(c0+q.normalized()*(R-6),q.angle(),.65,ICE)
	u._arrow(c0,an,.72,Color.WHITE)
	var w=u.width(W.j.name,13);var kw:=maxf(16.,u.width(G.input.name("map"),13)+9);var x:=minf(c0.x-(w+6+kw)*.5,u.sz.x-w-kw-14);u.txt(Vector2(x,c0.y+R+9),W.j.name,13,Ui.INK);cap(Vector2(x+w+6+kw*.5,c0.y+R+15),"map")
func dot(p:Vector2,r:float,c:Color)->void:u.C.draw_circle(p,r+1.2,Color(.05,.03,.06));u.C.draw_circle(p,r,c)
## keeps a point of the screen out of the parts above
func clear_of(q:Vector2)->Vector2:
	var s=u.sz;var c=s*.5
	for r in[Rect2(s.x*.5-215,top-14,430,s.y-top+14),quests.grow(14) if quests.has_area() else Rect2(),Rect2(s.x-R*2-38,0,R*2+38,R*2+50)]:
		for i in 60:
			if not r.has_point(q):break
			q=q.lerp(c,.03)
	return q
