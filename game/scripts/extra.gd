extends RefCounted
## Parts of the menus that came new in 2.2: tools at the forge, what everything in the bag is for, armor stands, effects.
var sc;var u
const INK:=Color("fff4dc");const DIM:=Color("c8b89c");const GOLD:=Color("ffd76a");const RED:=Color("ff8070");const GRN:=Color("9af09a")
static func land(a:int)->String:return DB.AREAS[a].replace("The ","the ")
static func list_(L:Array)->String:return "" if L.is_empty() else str(L[0]) if L.size()==1 else ", ".join(L.slice(0,-1))+" and "+str(L[-1])
# ---- where things come from
## the enemies of a land that leave this material
static func dropped_by(k:String)->Array:
	var a:=int(k.substr(1));var o:=[]
	for s in DB.foe:if int(DB.foe[s].a)==a and not DB.foe[s].has("mech") and (s in G.CLOTH_FOES)==(k[0]=="c"):o.append("the "+DB.foe[s].n)
	return o
static func in_cart(k:String)->int:   ## how many of it wait in the cart of its town
	if not k[0] in["m","w","h","c"] or not G.S.towns.has(k.substr(1)):return 0
	G.town_gather();return G.cart_of(k)
static func cart_text(k:String)->String:
	var n:=in_cart(k);return "" if n<1 else " %d %s in the cart in %s."%[n,"waits" if n==1 else "wait",DB.TOWNS[int(k.substr(1))]]
## one line for a material you are short of
static func short_line(k:String)->String:
	if k=="sparks":return "Sparks: enemies who use magic drop them."
	var a:=int(k.substr(1))
	match k[0]:
		"m":return "%s: from rocks in %s."%[DB.mname(k),land(a)]+cart_text(k)
		"w":return "%s: from trees in %s."%[DB.mname(k),land(a)]+cart_text(k)
	return "%s: dropped by %s."%[DB.mname(k),list_(dropped_by(k))]
func missing(c:Dictionary)->Array:
	var o:=[];for k in c:if int(G.S.sparks if k=="sparks" else G.S.mats[k])<int(c[k]):o.append(k)
	return o
func short_h(Q:Rect2,c:Dictionary)->float:
	var h:=0.;for k in missing(c):h+=u.pheight(short_line(k),Q.size.x,13)+1.
	return h+3. if h>0. else 0.
# ---- what a thing in the bag is: name, picture, lines
func about(k:String)->Dictionary:
	if k=="sparks":return {"n":"Sparks","pic":DB.micon(k),"L":[["You have %d."%int(G.S.sparks),INK],["What it is",GOLD,14],["Little lights that fell off somebody else's magic.",INK],["Where it comes from",GOLD,14],["Enemies who use magic drop them. Chests and lost lights have some too.",INK],["What it is for",GOLD,14],["The enchanting table takes five for every enchantment." if G.open_to("ench") else "Somebody in Starbrook will know. Keep them.",INK]]}
	if k.begins_with("tool:"):
		var t:=k.substr(5);var n:=G.tool_lv(t);var tree:=t=="hatchet";var L:=[]
		L.append_array([["What it does",GOLD,14],[("It cuts the big trees that shine, up to %s." if tree else "It breaks the rocks that shine, up to %s.")%land(n) if n>0 else "Nothing yet. It is too rusty to cut anything." if tree else "Nothing yet. It is too rusty to break anything.",INK],["How to make it stronger",GOLD,14],["At any forge, under Tools. Each step takes 10 metal and 5 wood of the next land." if n<6 else "It cannot get any better.",INK]]);return {"n":G.tool_name(t),"pic":tool_pic(t),"tint":RUST if n<1 else Color.WHITE,"L":L}
	for s in DB.PART:
		if DB.PART[s][0]==k:
			var P:Array=DB.PART[s];var have_:int=G.S.parts.count(k);var L:=[["You have %d."%have_,INK],["What it does",GOLD,14],[P[2],INK],["Where it comes from",GOLD,14],["The %s in %s drops one now and then."%[DB.foe[s].n,land(int(DB.foe[s].a))],INK],["What it is for",GOLD,14],["Put it into the socket of a chest piece, at the enchanting table under Sockets. Better helmets and legs have a socket too." if G.open_to("socket") else "It goes into armor, but not yet. Somebody in Starbrook will know how.",INK]];return {"n":P[1],"pic":"","dot":true,"L":L}
	var a:=int(k.substr(1));var W:Array={"m":["Metal, straight out of the rock.","Melee armor and weapons, shields, necklaces and rings. The forge tempers with it, and your tools need it."],"w":["Good, dry wood.","Weapons for Ranged and Magic, bucklers and wards. The forge tempers them with it, and your tools need it."],"h":["Thick hide.","Ranged armor, and a little of it in most other gear."],"c":["Cloth, light and strong.","Magic armor, Magic Gloves, capes and necklaces."]}[k[0]]
	var from:String={"m":"Break the rocks that shine in %s with your pickaxe."%land(a),"w":"Cut the big trees that shine in %s with your hatchet."%land(a)}.get(k[0],"Dropped by %s, in %s."%[list_(dropped_by(k)),land(a)])
	return {"n":DB.mname(k),"pic":DB.micon(k),"L":[["You have %d."%int(G.S.mats[k]),INK],["What it is",GOLD,14],[W[0],INK],["Where it comes from",GOLD,14],[from+cart_text(k),INK],["What it is for",GOLD,14],[W[1],INK]]}
func info(Q:Rect2,k:String)->void:
	var o:=about(k);var y:float
	if o.pic!="":u.fit(o.pic,Rect2(Q.position-Vector2(4,2),Vector2(50,50)),o.get("tint",Color.WHITE),1.8)
	else:gem(Q.position+Vector2(22,22),13.)
	u.para(Q.position+Vector2(56,12),o.n,Q.size.x-56,17,GOLD);y=Q.position.y+58
	var L:Array=o.L.map(func(l):return l if l.size()>2 else [l[0],l[1],15]);sc.lines(Q,y,L,Q.end.y)
func gem(p:Vector2,r:float,c:=Color("6fd08a"))->void:   ## parts have no picture of their own: a cut stone in green
	var P:=PackedVector2Array();for i in 6:P.append(p+Vector2.from_angle(-PI*.5+i*TAU/6.)*r)
	u.C.draw_colored_polygon(P,c.darkened(.25));u.C.draw_colored_polygon(PackedVector2Array([P[5],P[0],P[1],p]),c.lightened(.25));u.C.draw_colored_polygon(PackedVector2Array([P[1],P[2],p]),c);P.append(P[0]);u.C.draw_polyline(P,Color(.05,.03,.06),1.4,true)
## the page "Materials" of the bag. returns what is pointed at
func materials(x:float,y:float)->String:
	var S:=G.S;var on:="";var row:=0
	for t in range(1,7):   # a new row shows once you have found something of that area
		if not G.row_open(t):continue
		for k in 4:
			var m:String="mhcw"[k]+str(t);var q:=Rect2(x+k*71,y+row*39,69,37)
			if not G.found(m):u.txt(q.position+Vector2(30,8),"?",16,Color(DIM,.6),1);continue
			var n:=int(S.mats[m]);u.fit(DB.micon(m),Rect2(q.position+Vector2(1,0),Vector2(28,24)),Color.WHITE if n>0 else Color(.4,.4,.45));u.txt(q.position+Vector2(33,5),str(n),16,INK if n>0 else DIM);u.txt(q.position+Vector2(34,24),DB.mname(m),12,DIM,1)
			if u.btn(q.grow_individual(1,2,-2,1),"",func():pass,{"bare":true,"start":true}):on=m
		row+=1
	var y2:=y+maxf(row,3)*39.+6.;u.C.draw_rect(Rect2(x,y2-3,282,1),Color("6a4a30"));u.fit(DB.micon("sparks"),Rect2(x,y2+3,24,24));u.txt(Vector2(x+28,y2+8),"%d sparks"%int(S.sparks),16)
	if u.btn(Rect2(x-2,y2+1,110,28),"",func():pass,{"bare":true}):on="sparks"
	var i:=0
	for t in["hatchet","pickaxe"]:
		var q:=Rect2(x+140+i*72,y2+1,68,28);u.fit(tool_pic(t),Rect2(q.position,Vector2(28,28)),RUST if G.tool_lv(t)<1 else Color.WHITE);u.txt(q.position+Vector2(31,8),"Level %d"%G.tool_lv(t) if G.tool_lv(t)>0 else "Rusty",12,DIM);if u.btn(q,"",func():pass,{"bare":true}):on="tool:"+t
		i+=1
	y2+=35;var pn:={};for p in S.parts:pn[p]=pn.get(p,0)+1
	var xx:=x
	for p in DB.PART:
		if pn.has(DB.PART[p][0]):
			var tt:String=DB.PART[p][1]+(" x%d"%pn[DB.PART[p][0]] if int(pn[DB.PART[p][0]])>1 else "");var w:float=u.width(tt,13)+16.
			if xx+w>x+286:xx=x;y2+=18
			gem(Vector2(xx+6,y2+8),5.);u.txt(Vector2(xx+14,y2+1),tt,13,GRN);if u.btn(Rect2(xx-1,y2-1,w,17),"",func():pass,{"bare":true}):on=DB.PART[p][0]
			xx+=w+6.
	return on
# ---- tools at the forge
const RUST:=Color(.72,.50,.40)
static func tool_pic(t:String)->String:return "res://art/ui/icons/%s-%d.png"%[t,maxi(1,G.tool_lv(t))]
var tsel:="hatchet"
func pips(p:Vector2,n:int,w:=26.)->void:
	for i in 6:var q:=Rect2(p+Vector2(i*(w+3.),0),Vector2(w,9));u.C.draw_rect(q,Color(.05,.03,.06));u.C.draw_rect(q.grow(-1),Color("ff9a4a") if i<n else Color("3a3034"));u.C.draw_rect(q,Color("c8a060") if i<=n else Color("6a5c50"),false,1.)
func tools(L:Rect2,Q:Rect2)->void:
	var i:=0
	for t in["hatchet","pickaxe"]:
		var n:=G.tool_lv(t);var q:=Rect2(L.position+Vector2(0,i*92),Vector2(L.size.x,84));var on:bool=u.btn(q,"",func():tsel=t,{"sel":tsel==t,"start":tsel==t})
		if on and G.input.pad:tsel=t
		u.fit(tool_pic(t),Rect2(q.position+Vector2(10,9),Vector2(66,66)),RUST if n<1 else Color.WHITE,2.4);u.txt(q.position+Vector2(90,10),G.tool_name(t),19,GOLD);u.txt(q.position+Vector2(90,33),tool_can(t,n),14,INK);pips(q.position+Vector2(90,58),n);i+=1
		if G.tool_due(t):u.txt(Vector2(q.end.x-12,q.position.y+12),"Ready for the next step",13,GRN,2)
	u.para(L.position+Vector2(2,i*92+6),"Every land has harder trees and rocks than the one before it. A tool cuts as far as its own level goes, and your class makes no difference to it.",L.size.x-6,14,DIM)
	var t:=tsel;var n:=G.tool_lv(t);var y:float=sc.head(Q,tool_pic(t),G.tool_name(t),"Level %d of 6"%n if n>0 else "Old and rusty");pips(Vector2(Q.position.x,y),n,minf(44.,(Q.size.x-15.)/6.));y+=20
	var T:=[["Now: "+tool_can(t,n),Color("ffc890"),16]]
	if n>=6:T.append(["It cannot get any better.",DIM]);sc.lines(Q,y,T,Q.end.y);return
	if n+1>G.tool_most():T.append(["The next step takes metal and wood from a land you have not reached. Help the first town there, and its people give you enough for both tools.",DIM]);sc.lines(Q,y,T,Q.end.y);return
	T.append(["Next: "+tool_can(t,n+1),GRN,16]);T.append(["This always works.",DIM,14]);var c:=G.tool_cost(t);sc.lines(Q,y,T,Q.end.y-4.-sc.deal_h(Q,c))
	sc.deal(Q,c,"Make it %s"%DB.MAT.m[n+1],func():
		G.tool_up(t);sc.say("Your %s is %s now."%[G.TOOLN[t].to_lower(),DB.MAT.m[n+1]])
		var o:String={"hatchet":"pickaxe","pickaxe":"hatchet"}[t];if G.tool_due(o):tsel=o)
func tool_can(t:String,n:int)->String:
	if n<1:return "Too blunt to cut anything." if t=="hatchet" else "Too blunt to break anything."
	return ("Cuts %s, in %s." if t=="hatchet" else "Breaks rocks with %s, in %s.")%[DB.MAT["w" if t=="hatchet" else "m"][n],land(n)]
# ---- effects: what the words over your head mean
const BAD:=Color("d8b8ff");const GOOD:=Color("ffd76a")
## key: [name, color, what it does, who does it, one line for the first time]
const FX:={
	"hazy":["Hazy",Color("b8d4ff"),"Your next hit does 25% less damage. Then it is over.","The gray shot of a Fog Caller.","Hazy: your next hit does 25% less damage."],
	"cursed":["Cursed",Color("c890ff"),"Your next three hits do 30% less damage. Land them quickly to get rid of it.","The green shot of a Ghostwood Witch.","Cursed: your next three hits do 30% less damage."],
	"marked":["Marked",Color("ff9ae8"),"For 6 seconds, the big shot of a Blinkshade does double damage to you. Dodge or block that one.","The pink shot of a Blinkshade.","Marked: for 6 seconds, a Blinkshade's big shot does double damage to you."],
	"stuck":["Stuck",Color("9ae0ff"),"You cannot walk or dodge until you are free again. You are safe from the next one for 5 seconds.","The web of a Silkweaver, the slam of a Glowbark Titan.","Stuck: you cannot walk or dodge for a moment."],
	"pulled":["Pulled",Color("8ab0ff"),"Something drags you closer. Walk or dodge against it.","The slam of a Starmetal Colossus, and some bosses.","Pulled: walk or dodge away from it."],
	"tied":["Tied up",Color("e8f4ff"),"A net of silk holds you and pulls you in. Every press of attack or dodge tears one layer off.","The nets of the Loom Mother and of Skyrend.","Tied up: press attack to tear the silk, layer by layer."],
	"leeched":["Leeched",Color("a0f0e0"),"It drinks your health and heals itself with it. Get away from it, or beat it first.","The Soul Leech.","Leeched: walk away from it to break the light between you."],
	"silent":["Silent set",Color("a8a0b8"),"The power of your full set does not work. Five hits on the boss bring it back.","The Void Regent.","Silent set: the power of your full set is gone for now."],
	"quick":["Quick",GOOD,"You attack 5% faster for 4 seconds.","Five pieces of Leaf Me Alone, after a dodge.","Quick: you attack 5% faster for 4 seconds."],
	"hitback":["Hit Back",GOOD,"Your next hit does 10% more damage.","Five pieces of Oh Deer, after a block.","Hit Back: your next hit does 10% more damage."],
	"pois":["Poisoned",Color("9ade6a"),"It takes a little health every moment, and nothing heals you until it is gone. The flask has to wait.","The green gas of the Hollow Stag.","Poisoned: nothing heals you until it wears off."],
	"burn":["On fire",Color("ff9a4a"),"It takes health every moment. A dodge puts it out.","The fire of Skyrend.","On fire: dodge to put it out."],
	"cold":["Slowed",Color("9fe0ff"),"You walk more slowly for a moment.","The ice of Gravelmane.","Slowed: ice makes you walk more slowly for a moment."],
	"poison":["Poison",Color("7ad05a"),"Hurts for 3 seconds, ignores defense, and stops all healing.","Your Poison element.",""],
	"fire":["Burning",Color("ff9a4a"),"Hurts for 2 seconds. Shields take a quarter more damage.","Your Fire element.",""],
	"ice":["Slowed",Color("9fe0ff"),"Moves 20% slower for a moment.","Your Ice element, and some perks and enchantments.",""],
	"lightning":["Lightning",Color("fff08a"),"Jumps on to up to five enemies close by, and stops a big move that is charging.","Your Lightning element.",""],
	"stun":["Stunned",Color("ffe0a0"),"Cannot move or attack for a moment. Bosses shake it off.","Many special moves.",""],
	"asleep":["Asleep",Color("c9d8ff"),"Sleeps for 3 seconds. Unique enemies and bosses stay awake.","The special move of the Blowgun.",""],
	"shield":["Shield",Color("bfe8ff"),"The light line over the health bar. It has to go before the health does.","Some unique enemies and bosses have one.",""],
	"riposte":["Riposte",Color("c8a0ff"),"It glows violet and waits. A hit now comes back to you, so hold back until the glow is gone.","Bosses who fight with a blade.",""],
}
const FX_YOU:=["hazy","cursed","marked","stuck","pulled","tied","leeched","silent","pois","burn","cold","quick","hitback"]
const FX_FOE:=["poison","fire","ice","lightning","stun","asleep","shield","riposte"]
## what is on you right now: [key, number behind the name]
static func on_you()->Array:
	var P:=G.player;var o:=[]
	if P.haze:o.append(["hazy",""])
	if P.curse>0:o.append(["cursed",str(P.curse)])
	if P.marked>0.:o.append(["marked","%d s"%ceili(P.marked)])
	if P.hold_t>0.:o.append(["stuck",""])
	if P.pull_t>0. and is_instance_valid(P.pull_src):o.append(["pulled",""])
	if G.player.web>0:o.append(["tied",""])
	if G.set_off and G.full_set()==G.S.cls:o.append(["silent",""])
	for k in P.sick:o.append([{"poison":"pois","fire":"burn","ice":"cold"}[k],"%d s"%ceili(P.sick[k][0])])
	if P.quick>0.:o.append(["quick","%d s"%ceili(P.quick)])
	if P.hitback and P.Powers.on(P,"melee",1):o.append(["hitback",""])
	return o
static func first(k:String)->void:   ## one line the very first time, once in a story
	var T:Dictionary=G.S.get("told",{})
	if T.has(k) or FX[k][4]=="":return
	T[k]=1;G.S["told"]=T;G.ui.toast(FX[k][4])
## the row over the health bar. returns how high it is
func row(cx:float,top:float)->float:
	var L:=on_you()
	if L.is_empty():return 0.
	var w:=-6.
	for q in L:first(q[0]);w+=u.width(FX[q[0]][0]+(" "+q[1] if q[1]!="" else ""),16)+30.
	var x:=cx-w*.5
	for q in L:
		var c:Color=FX[q[0]][1];var t:String=FX[q[0]][0]+(" "+q[1] if q[1]!="" else "");var bw:float=u.width(t,16)+24.
		u.hud.box(Rect2(x,top-24,bw,22),Color(.05,.03,.07,.88),c,1.,6.);u.C.draw_circle(Vector2(x+10,top-13),3.6,c);u.txt(Vector2(x+18,top-21),t,16,c.lerp(Color.WHITE,.25));x+=bw+6.
	return 26.
func effects(r:Rect2,L:Array,note:String)->void:
	var y0:=r.position.y+50.;var w:=(r.size.x-64.)*.5;u.para(Vector2(r.position.x+24,y0),note,r.size.x-48,14,DIM);y0+=22.
	var half:=ceili(L.size()*.5);var h:=(r.end.y-44.-y0)/half
	for i in L.size():
		var F:Array=FX[L[i]];var p:=Vector2(r.position.x+22+(w+20.)*int(i/half),y0+(i%half)*h);u.C.draw_circle(p+Vector2(6,9),4.5,F[1]);u.txt(p+Vector2(18,0),F[0],16,F[1])
		var y:float=p.y+18.;y+=u.para(Vector2(p.x+18,y),F[2],w-18,13);u.para(Vector2(p.x+18,y+1),"From: "+F[3],w-18,13,DIM)

# ---- the Starless weapon: five pieces, one from each boss
var sl_c:=""
func piece(a:int,p:Vector2,k:float,on:=true,al:=1.)->void:   ## a small picture of a piece, only an outline while you miss it
	var N=G.quest.night2.PIECE[a];var c:=Color(Color(N[2]),al);var c2:=Color(Color(N[3]),al);var ink:=Color(.05,.03,.07,al);var S_:PackedVector2Array;var hi:PackedVector2Array
	match a:
		1:S_=[Vector2(-9,12),Vector2(-6,1),Vector2(-11,-7),Vector2(-6,-6),Vector2(-3,-13),Vector2(1,-5),Vector2(8,-11),Vector2(6,-2),Vector2(9,6),Vector2(4,13)];hi=[Vector2(-3,9),Vector2(-1,-2),Vector2(3,-4),Vector2(2,8)]
		2:S_=[Vector2(-10,12),Vector2(-11,3),Vector2(-6,-6),Vector2(3,-12),Vector2(12,-13),Vector2(5,-6),Vector2(2,3),Vector2(0,12)];hi=[Vector2(-7,4),Vector2(-3,-4),Vector2(5,-9),Vector2(-1,0)]
		3:S_=[Vector2(-13,9),Vector2(-10,12),Vector2(-6,8),Vector2(6,-3),Vector2(11,-3),Vector2(13,-8),Vector2(9,-9),Vector2(8,-13),Vector2(3,-10),Vector2(3,-6),Vector2(-8,4),Vector2(-13,4)];hi=[Vector2(-8,5),Vector2(5,-7),Vector2(7,-5),Vector2(-6,8)]
		4:S_=[Vector2(-8,11),Vector2(-10,-2),Vector2(-3,-13),Vector2(1,-4),Vector2(6,-10),Vector2(10,3),Vector2(5,12)];hi=[Vector2(-5,7),Vector2(-5,-2),Vector2(-2,-7),Vector2(0,4)]
		_:S_=[Vector2(-4,-13),Vector2(4,-13),Vector2(4,-8),Vector2(9,-3),Vector2(9,9),Vector2(5,13),Vector2(-5,13),Vector2(-9,9),Vector2(-9,-3),Vector2(-4,-8)];hi=[Vector2(0,-4),Vector2(3,2),Vector2(0,8),Vector2(-3,2)]
	var A:=PackedVector2Array();for v in S_:A.append(p+v*k)
	var O:=A.duplicate();O.append(A[0])
	var H:=PackedVector2Array()
	for v in hi:H.append(p+v*k)
	if on:u.C.draw_circle(p,17.*k,Color(c2,.16*al));u.C.draw_polyline(O,ink,4.*k,true);u.C.draw_colored_polygon(A,c);u.C.draw_colored_polygon(H,c2)
	u.C.draw_polyline(O,c2 if on else Color(.55,.5,.62,.6*al),1.4*k,true)
func starless(L:Rect2,Q:Rect2)->void:
	var N=G.quest.night2;var n:int=N.pieces()
	if sl_c=="":sl_c=G.S.cls
	var mid:=L.get_center()-Vector2(0,4);var w:=DB.boss_weapon(sl_c,1000);w.sl=true
	u.txt(Vector2(mid.x,L.position.y+4),"The Starless weapon",19,Ui.GOLD,1);u.txt(Vector2(mid.x,L.position.y+28),"%d of 5 pieces"%n,15,Ui.DIM,1)
	u.fit(DB.icon(w),Rect2(mid-Vector2(48,48),Vector2(96,96)),Color(.16+.12*n,.14+.12*n,.22+.13*n,1.),2.5)
	for i in 5:
		var d:=Vector2.from_angle(-PI*.5+TAU*i/5.);var p:=mid+Vector2(d.x*minf(150.,L.size.x*.38),d.y*L.size.y*.30+8.);var on:bool=N.has(i+1)
		if on:u.C.draw_line(p.lerp(mid,.25),p.lerp(mid,.62),Color(Color(N.PIECE[i+1][3]),.35+.2*sin(u.t*3.+i)),2.,true)
		u.C.draw_circle(p,23.,Color(.05,.03,.07,.8));piece(i+1,p,1.15,on);u.txt(p+Vector2(0,24),N.PIECE[i+1][0] if on else DB.foe[N.LAIR[i+1]].n.split(",")[0],13,Ui.INK if on else Ui.DIM,1)
	var y:=Q.position.y+2.;u.para(Vector2(Q.position.x,y),"The bosses of the first five areas each hold one piece in the starless night. Every boss has its own piece, so you need all five.",Q.size.x,15);y+=u.pheight("The bosses of the first five areas each hold one piece in the starless night. Every boss has its own piece, so you need all five.",Q.size.x,15)+10.
	u.para(Vector2(Q.position.x,y),"Only this weapon can hurt the Starless Himothy.",Q.size.x,15,Ui.GOLD);y+=44.
	u.txt(Vector2(Q.position.x,y),"Make it for",15,Ui.DIM);y+=22.
	for i in 3:u.btn(Rect2(Q.position.x+i*(Q.size.x/3.),y,Q.size.x/3.-4.,24),DB.CNAME[DB.CLASS[i]],func():sl_c=DB.CLASS[i],{"sel":sl_c==DB.CLASS[i]})
	u.txt(Vector2(Q.position.x,y+32),"%s, %d damage"%[DB.iname(w),int(DB.idmg(w))],16)
	u.btn(Rect2(Q.position.x,Q.end.y-27,Q.size.x,27),"Put it together" if n==5 else "%d pieces are missing"%(5-n) if n<4 else "One piece is missing",func():N.forge(sl_c),{"off":n<5,"size":17,"main":"Put it together"})
var dv_:="ghost"
func dev(L:Rect2,Q:Rect2)->void:   ## the forge page of the dev weapon: what it can become
	var X:={"":["The dev weapon as it is.","Hold the button. It does not stop."],"ghost":["Ghostwood all the way through. It fires twice as fast, and its shots are purple.","Some say it was never here."],"pac":["Wrapped in a cape that never stops burning. It fires twice as fast, and its shots are deep orange.","It eats everything in its way."]}
	u.txt(Vector2(L.get_center().x,L.position.y+4),"The dev weapon",19,Ui.GOLD,1);var w:=(L.size.x-16.)/3.;var y0:=L.position.y+42.
	var i:=0
	for v in Ak.KIND:
		var r:=Rect2(L.position.x+i*(w+8.),y0,w,minf(170.,L.end.y-y0));var on:bool=Ak.has(v);var held:bool=on and Ak.now()==v and G.S.get("ak",false);var c:=Color(Ak.KIND[v].shot);i+=1
		u.btn(r,"",func():dv_=v,{"sel":dv_==v});u.C.draw_circle(r.position+Vector2(w*.5,66),44.,Color(c,.16 if on else .06))
		u.fit(Ak.pic(v),Rect2(r.position+Vector2(8,22),Vector2(w-16,88)),Color.WHITE if on else Color(.34,.32,.40),2.)
		u.txt(r.position+Vector2(w*.5,116),Ak.KIND[v].n,18,c.lerp(Color.WHITE,.45) if on else Ui.DIM,1);u.txt(r.position+Vector2(w*.5,141),"In your hands" if held else "Yours" if on else "500 Ghostwood" if v=="ghost" else "Hot Pursuit cape",13,Ui.GOLD if held else Ui.DIM,1)
	var s_=G.ui.sc;var y:float=s_.head(Q,Ak.pic(dv_),Ak.KIND[dv_].n);var T:=[[X[dv_][0],Ui.INK,16],[X[dv_][1],Ui.DIM,14]]
	if Ak.has(dv_):
		s_.lines(Q,y,T,Q.end.y-40.);var held:bool=Ak.now()==dv_ and G.S.get("ak",false)
		u.btn(Rect2(Q.position.x,Q.end.y-27,Q.size.x,27),"In your hands" if held else "Take it in your hands",func():Ak.take_(dv_);G.audio.play("equip"),{"off":held,"size":17,"main":"Take it in your hands"});return
	T.append(["You keep the plain one too, and can change between them here or in the settings.",Ui.DIM,14])
	var made:=func():Ak.make(dv_);G.audio.play("temper");s_.say("The dev weapon is now the %s."%Ak.nm())
	if dv_=="ghost":s_.lines(Q,y,T,Q.end.y-4.-s_.deal_h(Q,{"w4":500}));s_.deal(Q,{"w4":500},"Make the GH0ST",made);return
	var cp=Ak.cape();T.append(["This burns up one Hot Pursuit cape%s."%("" if cp==null else ", the one you are wearing" if is_same(cp,G.S.wear.get("cape")) else " from your bag") if cp else "You need a Hot Pursuit cape. You can make one at the work table.",Color("ffc890") if cp else Color("ffc0a8"),15])
	s_.lines(Q,y,T,Q.end.y-40.);u.btn(Rect2(Q.position.x,Q.end.y-27,Q.size.x,27),"Make the PAC",func():Ak.burn(Ak.cape());made.call(),{"off":cp==null,"size":17,"main":"Make the PAC"})
