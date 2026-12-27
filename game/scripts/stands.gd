class_name Stands
## What each class wears, the best of your bag, and the closet next to the mirror.
const WOOD:=["#3a2014","#6a4024","#9a6438","#c48c54","#e8bc84"]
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
# ---- the best of everything in your bag
static func put(c:String,it:Dictionary,slot:="")->void:
	var g:=gear(c);var S:=G.S;var old=null
	if it.k=="weapon":
		var i:=int(g.cur);if g.weapons[i]!=null and g.weapons[1-i]==null:i=1-i
		old=g.weapons[i];g.weapons[i]=it;g.cur=i;if old!=null and int(old.t)<1:old=null
	else:
		var k:String=it.k if slot=="" else slot
		old=g.wear.get(k);g.wear[k]=it
	S.inv.erase(it);if old:S.inv.append(old)
	if c==S.cls:S.cur=g.cur
static func worth(it,c:String)->float:   ## how good a piece is for this class
	if it==null:return -1.
	var x:=.4*float(it.has("en"))+.4*float(it.get("so","")!="")
	if it.k=="weapon":return DB.idmg(it)*(1. if it.has("boss") else float(DB.wp(it.w).v))+x*20.
	if DB.SHARE.has(it.k):var a:Array=DB.piece_def(it);return (a[0]+a[1]+a[2])*(1.3 if it.c==c else 1.)+x
	return float(it.t)*2.+float(it.get("tm",0))*.1+x+1.5*float(it.get("uq","")!="")
static func best(c:String)->int:   ## how many pieces changed
	var n:=0;var g:=gear(c)
	for k in["helm","chest","legs","gloves","boots","shield","cape","neck","ring1","ring2","weapon"]:
		var kind:String="ring" if k.begins_with("ring") else k;var now_=g.weapons[int(g.cur)] if k=="weapon" else g.wear.get(k);var top=null
		for it in G.S.inv:if it.k==kind and (kind!="weapon" and not DB.SHARE.has(kind) and kind!="shield" or it.c==c) and (top==null or worth(it,c)>worth(top,c)):top=it
		if top==null or worth(top,c)<=worth(now_,c)+.01:continue
		put(c,top,"" if k=="weapon" else k);n+=1
	if n>0:G.player.refresh();G.audio.play("equip");G.save()
	return n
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
	u.para(Vector2(r.position.x+22,y+238),"%s a piece to move it to the other side."%("Choose" if G.input.pad else "Click"),590,14,sc.DIM)
	var Q:=Rect2(r.position.x+648,r.position.y+50,r.end.x-20-r.position.x-648,r.size.y-98);u.inset(Q);Q=Q.grow(-11)
	if sc.look.is_empty():sc._totals(Q)
	else:sc._detail(Q,sc.look)
	if u.t-sc.msg_t<2.5:u.txt(Vector2(r.position.x+22,r.end.y-34),sc.msg,15,sc.RED)
	sc.close_btn(r)
