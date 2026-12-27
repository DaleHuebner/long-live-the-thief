class_name Stands
## Three armor stands in your house, one for each class, and the page that opens in front of them. And the closet next to the mirror.
const AT:=[[-10.7,2.5,18.],[-9.15,2.2,6.],[-7.6,2.5,-8.]]
const WOOD:=["#3a2014","#6a4024","#9a6438","#c48c54","#e8bc84"]
static var rigs:={}
static var cls:="melee"
# ---- what a class wears, also the ones you are not playing right now
static func gear(c:String)->Dictionary:
	var S:=G.S
	if c==S.cls:return {"wear":S.wear,"weapons":S.weapons,"cur":S.cur}
	if S.gear.get(c,{}).is_empty():S.gear[c]={"wear":{},"weapons":[DB.item("weapon",c,0,{"melee":"sword","ranged":"bow","magic":"wand"}[c]),null],"cur":0}
	return S.gear[c]
## for a moment you are that class, so that every number and picture is the right one. Nothing may wait in here
static func as_(c:String,f:Callable)->void:
	var S:=G.S;var P:=G.player
	if c==S.cls and not Ak.on():f.call();return
	var o:=[S.cls,S.wear,S.weapons,S.cur,P.mods,P.maxhp];var g:=gear(c);Ak.off=true;S.cls=c;S.wear=g.wear;S.weapons=g.weapons;S.cur=int(g.cur);P.mods=G.mods();P.maxhp=roundf(DB.health(G.lv())+P.mods.health)
	f.call()
	if c!=o[0]:S.gear[c]={"wear":S.wear,"weapons":S.weapons,"cur":S.cur};S.cls=o[0];S.wear=o[1];S.weapons=o[2];S.cur=o[3]
	P.mods=o[4];P.maxhp=o[5];Ak.off=false
static func look(c:String)->Dictionary:
	var g:=gear(c);var w=g.weapons[int(g.cur)];if w==null:w=g.weapons[1-int(g.cur)]
	var L:Dictionary=G.S.look.duplicate();var G_:={};L.cls=c
	for s in["helm","chest","legs","gloves","boots","shield"]:if g.wear.get(s):G_[s]=[g.wear[s].c,maxi(1,int(g.wear[s].t))]
	var wk:String=w.w if w!=null else "";L.weapon="" if wk=="sling0" else wk;L.wtier=1
	if wk!="":
		L.wtier=maxi(1,int(w.t));if wk in["scythe","crossbow","staff"]:L.wtier=7 if w.has("boss") else 6
		if DB.wp(wk).th or w.has("boss"):G_.erase("shield")
		if wk=="gloves":G_["gloves"]=["magic",maxi(1,int(w.t))]
	L.gear=G_;L.cape=int(g.wear.cape.t) if g.wear.get("cape") else 0;L.hide_helm=false;return L
# ---- in the room
static func place()->void:
	var W=G.world;rigs={}
	for i in 3:
		var c:String=DB.CLASS[i];var q:Array=AT[i];W.prop("wstand",q[0],q[1],q[2]);show_(c)
		Fill.use(Vector3(q[0],0,q[1]),"%s gear"%DB.CNAME[c],func():open(c),1.35,func():return G.quest.can(),2.3)
static func show_(c:String)->void:   ## the figure has no head: the stand has one of wood
	if G.map_id!="in_home" or G.world==null:return
	if is_instance_valid(rigs.get(c)):rigs[c].queue_free()
	var q:Array=AT[DB.CLASS.find(c)];var h:=HeroRig.new();G.world.add_child(h);var L:=look(c);L.stand=true;h.dress(L);h.trail.visible=false;h.position=Vector3(q[0],.09,q[1]);h.yaw=deg_to_rad(q[2]);h.shown_yaw=h.yaw
	for _k in 40:h.tick(.05)
	rigs[c]=h
static func open(c:String)->void:cls=c;G.ui.open("stand")
# ---- changing pieces. They come from the bag or the closet, and the old piece goes where the new one was
static func pool(c:String)->Array:return (G.S.inv+G.S.get("closet",[])).filter(func(i):return i.k!="shield" and i.k!="weapon" and not DB.SHARE.has(i.k) or i.c==c)
static func home_of(it:Dictionary)->Array:return G.S.inv if it in G.S.inv else G.S.closet
static func put(c:String,it:Dictionary,slot:="")->void:
	var g:=gear(c);var from:=home_of(it);var old=null
	if it.k=="weapon":
		var i:=int(g.cur);if g.weapons[i]!=null and g.weapons[1-i]==null:i=1-i
		old=g.weapons[i];g.weapons[i]=it;g.cur=i;if old!=null and int(old.t)<1:old=null
	else:
		var k:String=it.k if slot=="" else slot
		if k=="ring":k="ring1" if g.wear.get("ring1")==null else "ring2" if g.wear.get("ring2")==null else "ring1"
		old=g.wear.get(k);g.wear[k]=it
	from.erase(it);if old:from.append(old)
	if c==G.S.cls:G.S.cur=g.cur
static func off(c:String,k:String)->void:
	var g:=gear(c)
	if g.wear.get(k)==null:return
	if G.S.inv.size()>=20:G.ui.sc.say("Your bag is full.");return
	G.S.inv.append(g.wear[k]);g.wear[k]=null;done(c)
static func hand(c:String,i:int)->void:
	var g:=gear(c);if g.weapons[i]==null:return
	g.cur=i;if c==G.S.cls:G.S.cur=i
	done(c)
static func done(c:String)->void:
	if c==G.S.cls:G.player.refresh()
	show_(c);G.audio.play("equip");G.save()
static func worth(it,c:String)->float:   ## how good a piece is for this class
	if it==null:return -1.
	var x:=.4*float(it.has("en"))+.4*float(it.get("so","")!="")
	if it.k=="weapon":return DB.idmg(it)*(1. if it.has("boss") else float(DB.wp(it.w).v))+x*20.
	if DB.SHARE.has(it.k):var a:Array=DB.piece_def(it);return (a[0]+a[1]+a[2])*(1.3 if it.c==c else 1.)+x
	return float(it.t)*2.+float(it.get("tm",0))*.1+x
static func best(c:String)->int:   ## the best of everything you own, how many pieces changed
	var n:=0;var g:=gear(c)
	for k in["helm","chest","legs","gloves","boots","shield","cape","neck","ring1","ring2","weapon"]:
		var kind:String="ring" if k.begins_with("ring") else k;var now_=g.weapons[int(g.cur)] if k=="weapon" else g.wear.get(k);var top=null
		for it in pool(c):if it.k==kind and (top==null or worth(it,c)>worth(top,c)):top=it
		if top==null or worth(top,c)<=worth(now_,c)+.01:continue
		put(c,top,"" if k=="weapon" else k);n+=1
	if n>0:done(c)
	return n
# ---- the page
static func page(sc)->void:
	var u:Ui=sc.u;var r:Rect2=sc.frame();var c:=cls;sc.look={};sc.title(r,"Gear for "+DB.CNAME[c]);sc.subtabs(r,DB.CLASS.map(func(k):return DB.CNAME[k]),DB.CLASS.find(c),func(i):cls=DB.CLASS[i]);sc.parts(3,DB.CLASS.find(c),"Melee, ranged, magic",func(i):cls=DB.CLASS[i])
	as_(c,_draw.bind(sc,r,c))
	var x:=r.position.x+350.;var mine=c==G.S.cls;var b:=r.end.y-39.
	u.btn(Rect2(x,b,120,25),"Best gear",func():
		var n:=best(c);sc.say("This is the best you have." if n<1 else "One piece changed." if n==1 else "%d pieces changed."%n),{"main":"Best gear"})
	u.btn(Rect2(x+126,b,168,25),"You are "+DB.CNAME[c] if mine else "Play as "+DB.CNAME[c],func():G.game.switch_class(c);for k in DB.CLASS:show_(k),{"off":mine,"start":not mine})
	if u.t-sc.msg_t<2.5:u.txt(Vector2(r.position.x+22,r.end.y-34),sc.msg,15,sc.GOLD)
	sc.close_btn(r)
static func _draw(sc,r:Rect2,c:String)->void:
	var u:Ui=sc.u;var S:=G.S;var x:=r.position.x+22;var y:=r.position.y+52;sc.doll_draw(Rect2(x+56,y-2,196,216),look(c));var L:=["helm","cape","chest","legs","neck","gloves","boots","shield"]
	for i in 8:sc.cell(Rect2(x+(0. if i<4 else 262.),y+(i%4)*52,46,46),S.wear.get(L[i]),off.bind(c,L[i]),DB.SLOTN[L[i]])
	y+=220;for i in 2:sc.cell(Rect2(x+i*50,y,46,46),S.wear.get("ring%d"%(i+1)),off.bind(c,"ring%d"%(i+1)),"Ring")
	for i in 2:sc.cell(Rect2(x+212+i*50,y,46,46),S.weapons[i],hand.bind(c,i),"Weapon %d"%(i+1),S.cur==i and S.weapons[i]!=null)
	var d:=G.defense();var fs:=G.full_set();u.txt(Vector2(x+154,y+7),"Defense",15,sc.DIM,1);u.txt(Vector2(x+154,y+24),"%d / %d / %d"%[d.melee,d.ranged,d.magic],16,sc.INK,1);y+=56
	if fs!="":u.txt(Vector2(x,y),"Full set: "+DB.SETBUFF[fs][0],16,sc.GOLD);u.para(Vector2(x,y+18),DB.SETBUFF[fs][1],306,14,sc.DIM)
	else:u.para(Vector2(x,y),"Level %d, skill %d. Five pieces of one class make a full set, which has its own power."%[G.lv(),G.skill(c)],306,14,sc.DIM)
	x=r.position.x+350;y=r.position.y+52;var P:=pool(c);var cl:Array=S.get("closet",[])
	if P.is_empty():u.para(Vector2(x,y+4),"Nothing in your bag fits this class. Everything you make or find for it shows up here.",280,15,sc.DIM)
	for i in mini(P.size(),36):
		var q:=Rect2(x+(i%6)*48,y+int(i/6)*48,44,44);sc.cell(q,P[i],func():put(c,P[i]);done(c),"",false,i==0 and c==S.cls)
		if P[i] in cl:u.txt(q.position+Vector2(4,q.size.y-15),"C",12,sc.DIM)
	var Q:=Rect2(r.position.x+648,y-2,r.end.x-20-r.position.x-648,r.end.y-46-y);u.inset(Q);Q=Q.grow(-11)
	if sc.look.is_empty():sc._totals(Q,"%s a piece to see it next to the one on the stand."+(" C means that it is in the closet." if not cl.is_empty() else ""))
	else:sc._detail(Q,sc.look)
# ---- the closet: once it is bigger, it holds 20 more pieces
const ROOM:=20
static func closet(sc)->void:
	var u:Ui=sc.u;var S:=G.S;if not S.has("closet"):S["closet"]=[]
	var r:Rect2=sc.frame();sc.look={};sc.title(r,"Your closet");var y:=r.position.y+76
	for k in 2:
		var x:=r.position.x+22+k*312;var A:Array=S.inv if k==0 else S.closet;var B:Array=S.closet if k==0 else S.inv;u.txt(Vector2(x,y-22),["Your bag, %d of 20","The closet, %d of 20"][k]%A.size(),16,sc.GOLD)
		for i in 20:
			var it=A[i] if i<A.size() else null;sc.cell(Rect2(x+(i%5)*58,y+int(i/5)*58,50,50),it,func():
				if it==null:return
				if B.size()>=ROOM:sc.say("The closet is full." if k==0 else "Your bag is full.");return
				A.erase(it);B.append(it);G.audio.play("equip");G.save(),"",false,i==0 and k==0)
	u.para(Vector2(r.position.x+22,y+238),"%s a piece to move it to the other side. The armor stands use what is in the closet as well."%("Choose" if G.input.pad else "Click"),590,14,sc.DIM)
	var Q:=Rect2(r.position.x+648,r.position.y+50,r.end.x-20-r.position.x-648,r.size.y-98);u.inset(Q);Q=Q.grow(-11)
	if sc.look.is_empty():sc._totals(Q)
	else:sc._detail(Q,sc.look)
	if u.t-sc.msg_t<2.5:u.txt(Vector2(r.position.x+22,r.end.y-34),sc.msg,15,sc.RED)
	sc.close_btn(r)
