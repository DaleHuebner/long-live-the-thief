extends RefCounted
## All menus. s_<name> draws one, buttons act right away.
var u
const INK:=Color("fff4dc");const DIM:=Color("c8b89c");const GOLD:=Color("ffd76a");const RED:=Color("ff8070");const GRN:=Color("9af09a")
const PAGES:=["map","bag","quests","moves","perks"];var page:="map"   ## what Select opens: five pages with one row of names above them
var naming:=false;var nm:="";var ncls:="melee";var nlook:={"body":"neither","skin":"fair","hair":"brown","style":"messy","eyes":"blue","beard":"none","cloth":"red"}
var slots:=[];var bag_tab:=0;var cset:="melee";var ct:=1;var sel:Dictionary={};var msg:="";var msg_t:=0.
var dollv:SubViewport;var doll:HeroRig;var dollk:=""
var confirm:=-1;var map_tab:=0;var new_slot:=0
var more:=preload("res://scripts/extra.gd").new()   ## pages and boxes that came in 2.2
func z()->Vector2:return u.sz
func locked()->bool:return u.screen in["title","new","class","credits"]
func title(r:Rect2,s:String)->void:u.panel(r);u.txt(Vector2(r.get_center().x,r.position.y+16),s,24,GOLD,1)
func close_btn(r:Rect2,cb:Callable=u.shut)->void:u.btn(Rect2(r.end.x-92,r.end.y-38,72,22),"Close",cb)
func frame()->Rect2:   ## every large menu has this place and this size, so that nothing jumps when you change the page
	var s:=z();var w:=minf(884.,s.x-24.);var h:=minf(448.,s.y-60.);return Rect2(roundf((s.x-w)*.5),maxf(30.,roundf((s.y-h)*.5)+8.),w,h)
func paged()->Rect2:   ## the frame of a page, with the names of all pages above it
	page=u.screen;var r:=frame();var x:=r.get_center().x-250.
	for i in 5:u.btn(Rect2(x+i*101,r.position.y-25,97,22),["Map","Bag","Quests","Moves","Perks"][i],u.open.bind(PAGES[i]),{"sel":PAGES[i]==page})
	u.tab_n="Pages";u.tab_cb=func(d):u.open(PAGES[posmod(PAGES.find(page)+d,PAGES.size())])
	return r
func subtabs(r:Rect2,L:Array,now:int,to:Callable)->void:   ## the names of the parts of a page, always at the top left
	var x:=r.position.x+20.
	for i in L.size():
		var w:=maxf(80.,u.width(L[i],15)+16.);u.btn(Rect2(x,r.position.y+16,w,22),L[i],to.bind(i),{"sel":now==i,"start":true} if now==i and i>=2 and u.screen=="map" else {"sel":now==i});x+=w+4.
func parts(n:int,now:int,what:String,to:Callable)->void:u.sub_n=what;u.sub_cb=func(d):to.call(posmod(now+d,n))   ## tabs inside a page
## B or Escape: one step back
func back()->void:
	if u.screen=="bag" and not swap.is_empty():swap={};u.focus=-1;return
	if u.screen=="new" and letters:letters=false;return
	if u.screen=="map" and map_tab==1 and land and land.a>0:land.pick(0);return
	naming=false
	if u.screen in["options","help"] and back_to!="":u.open(back_to)
	elif G.in_game:u.shut()
	else:slots=[];u.open("title")
func tabs(n:int,now:int,to:Callable)->void:u.tab_cb=func(d):to.call(posmod(now+d,n))
# ---- your figure. Drag it, or use the right stick, to turn it
func doll_draw(r:Rect2,look:Dictionary)->void:
	if dollv==null:
		dollv=SubViewport.new();dollv.own_world_3d=true;dollv.transparent_bg=true;dollv.size=Vector2i(180,150);u.add_child(dollv);var c:=Camera3D.new();c.projection=Camera3D.PROJECTION_ORTHOGONAL;c.size=150*Stage.PX*.60;c.rotation.x=-.20;c.position=Vector3(0,.98+2.,10.);c.near=.1;dollv.add_child(c);var s:=DirectionalLight3D.new();s.look_at_from_position(Vector3(-.4,.8,.7),Vector3.ZERO);dollv.add_child(s)
	if doll==null or dollk!=str(look)+DB.spider_tail():
		var y:=dyaw
		if doll:y=doll.yaw;doll.queue_free()
		doll=HeroRig.new();dollv.add_child(doll);doll.dress(look);doll.yaw=y;doll.shown_yaw=y;dollk=str(look)+DB.spider_tail();doll.trail.visible=false
		doll.position.z=G.stage.focus.z;fresh=2;for _k in 16:doll.tick(.05)   # it stands in its pose from the first picture on
		for m in doll.mats:if m.next_pass:m.next_pass.set_shader_parameter("thick",.40)
	var bz:float=G.stage.focus.z;doll.position.z=bz;var cam:=dollv.get_camera_3d();cam.position.z=bz+10.
	var tall:=doll.top_y*Bank.U;if look.get("gear",{}).get("helm",[]).is_empty() or look.get("hide_helm",false):tall={"mohawk":2.06,"bun":2.06}.get(str(look.get("style","")),1.9)
	cam.size=maxf(150*Stage.PX*.60,(tall+(.32 if not str(look.get("weapon","")) in["scythe","staff"] else .62))*1.0);cam.position.y=2.98+(cam.size-150*Stage.PX*.60)*.44   # a tall hat fits too
	var k:=minf(r.size.x/130.,r.size.y/150.);var n:=Vector2i((Vector2(180,150)*maxf(k*float(u.z),1.)).round())   # as many points as the screen has there
	if dollv.size!=n:dollv.size=n
	dollv.msaa_3d=Viewport.MSAA_DISABLED if G.stage.pixels else Viewport.MSAA_4X
	dollv.render_target_update_mode=SubViewport.UPDATE_ONCE if fresh<=0 else SubViewport.UPDATE_DISABLED;fresh-=1;var dt:float=minf(u.get_process_delta_time(),.05);_turn(r,dt);doll.tick(dt);u.C.draw_texture_rect(dollv.get_texture(),Rect2(r.position-Vector2(25.*k,0),Vector2(180,150)*k),false)   # wider than the figure, so that nothing is cut at the sides
var fresh:=0   ## a new figure needs a moment until all its parts are in place, until then the last picture stays
var dyaw:=.45;var drag:=false;var drag_x:=0.
func _turn(r:Rect2,dt:float)->void:
	var I:=G.input;u.turning=true
	if I.pad:
		var s:=Input.get_joy_axis(0,JOY_AXIS_RIGHT_X);drag=false
		if absf(s)>.22:dyaw+=s*dt*3.6
	elif not I.test:
		if not I.held("attack"):drag=false
		elif drag:dyaw+=(u.mouse.x-drag_x)*.024
		elif I.hit("attack") and r.has_point(u.mouse) and not u.hot.any(func(h):return h[0].has_point(u.mouse)):drag=true
		drag_x=u.mouse.x
	doll.yaw=lerp_angle(doll.yaw,dyaw,1.-exp(-dt*13.));doll.shown_yaw=doll.yaw
func turn_row(c:Vector2)->void:   ## two buttons under the figure
	var f:=func(d:int):dyaw+=d*PI/6.
	u.btn(Rect2(c.x-70,c.y,140,22),"",f.bind(1),{"bare":true,"adj":f});u.txt(Vector2(c.x,c.y+4),"Turn around",15,DIM,1);u.btn(Rect2(c.x-70,c.y,22,22),"<",f.bind(-1),{"skip":true});u.btn(Rect2(c.x+48,c.y,22,22),">",f.bind(1),{"skip":true})
func look_now()->Dictionary:return G.player.rig.look
# ---- title
func s_title()->void:
	var s:=z();u.over=true
	u.txt(Vector2(s.x*.5,s.y*.16),"Long Live the Thief",56,GOLD,1);u.txt(Vector2(s.x*.5,s.y*.16+58),"A tale of stolen light",18,INK,1);u.over=false
	if slots.is_empty():for i in 3:slots.append(G.load_slot(i))
	var y:=s.y*.50;var any:=false;var w:=300.
	for i in 3:
		var S:Dictionary=slots[i];var r:=Rect2(s.x*.5-w*.5,y,w,34)
		if S.is_empty():u.btn(r,"New story",func():new_slot=i;nm="";naming=true;u.open("new"),{"size":18})
		else:
			any=true;var c:String=S.cls;u.btn(r,"%s   %s level %d   %s"%[S.name,DB.CNAME[c],int(S.lv[c]),"dev mode" if S.has("dev") else clock(S.time)],func():slots=[];G.game.start(i,S),{"size":16})
			u.btn(Rect2(r.end.x+8,y+6,66,22),"Erase" if confirm!=i else "Sure?",func():
				if confirm==i:DirAccess.rename_absolute(ProjectSettings.globalize_path(G.path(i)),ProjectSettings.globalize_path("user://erased%d.json"%i));slots=[];confirm=-1
				else:confirm=i)
		y+=42
	u.btn(Rect2(s.x*.5-w*.5,y+4,w*.5-4,26),"Settings",func():back_to="title";u.open("options"));u.btn(Rect2(s.x*.5+4,y+4,w*.5-4,26),"Leave",func():u.get_tree().quit())
	u.txt(Vector2(10,s.y-18),"Version "+str(ProjectSettings.get_setting("application/config/version")),13,INK)
func clock(t:float)->String:return "%d:%02d"%[int(t/3600.),int(t/60.)%60]
var back_to:=""
# ---- a new story
func opts_row(r:Rect2,label:String,list:Array,key:String,y:float)->void:
	u.txt(Vector2(r.position.x+22,y+4),label,16,DIM);var i:=list.find(nlook.get(key,list[0]));if i<0:i=0
	var f:=func(d:int):
		var was:String=str(nlook.get("body",""));nlook[key]=list[posmod(i+d,list.size())]
		if key=="body" and u.screen=="new" and nlook.get("style","")==HAIR0.get(was,""):nlook.style=HAIR0[nlook.body]   # a hair style to start with, until you pick one
	u.btn(Rect2(r.position.x+104,y,174,22),"",f.bind(1),{"bare":true,"adj":f});u.btn(Rect2(r.position.x+104,y,22,22),"<",f.bind(-1),{"skip":true});u.btn(Rect2(r.position.x+256,y,22,22),">",f.bind(1),{"skip":true});u.txt(Vector2(r.position.x+191,y+4),SNAME.get(list[i],str(list[i]).capitalize()) if key in["style","body","beard"] else str(list[i]).capitalize(),16,INK,1)
const HAIR0:={"man":"short","woman":"long","neither":"messy"}
const SNAME:={"tache":"Moustache","man":"A man","woman":"A woman","swept":"Combed over","buzz":"Buzz cut","afro":"Curly","tail":"Ponytail","dreads":"Dreadlocks"}
func look_lists()->Array:
	var I:Dictionary=Bank.info;return [["You are",["neither","man","woman"],"body"],["Skin",I.skin.keys(),"skin"],["Hair",I.styles,"style"],["Hair color",I.hair.keys(),"hair"],["Eyes",I.eyes.keys(),"eyes"],["Beard",["none"]+I.beards.filter(func(b):return b!="none"),"beard"],["Clothes",I.cloth.keys(),"cloth"]]
func s_new()->void:
	var s:=z();var r:=Rect2(s.x*.5-260,s.y*.5-190,520,380);title(r,"Who are you?")
	u.txt(Vector2(r.position.x+22,r.position.y+52),"Name",16,DIM);
	if letters:_letters(r);return
	var nq:=Rect2(r.position.x+104,r.position.y+48,174,22);u.inset(nq);u.btn(nq,"",func():
		if G.input.pad:letters=true;u.focus=-1
		else:naming=true
		,{"bare":true});u.txt(Vector2(r.position.x+110,r.position.y+51),nm+("_" if naming and not G.input.pad and fmod(u.t,1.)<.6 else ""),16)
	if G.input.pad and nm=="":nm="Robin"
	var y:=r.position.y+84
	for L in look_lists():opts_row(r,L[0],L[1],L[2],y);y+=30
	u.btn(Rect2(r.position.x+104,y+2,174,22),"Surprise me",func():for L in look_lists():nlook[L[2]]=L[1][randi()%L[1].size()] if L[2]!="beard" or randf()<.4 else "none",{"y":1})
	var dl:=nlook.duplicate();dl.merge({"cls":ncls,"gear":{},"cape":0,"weapon":"","wtier":1});doll_draw(Rect2(r.position.x+318,r.position.y+50,170,200),dl);turn_row(Vector2(r.position.x+394,r.position.y+246))
	u.para(Vector2(r.position.x+300,r.position.y+280),"Any look goes with any class. You can change it later at the mirror in your house.",200,14,DIM)
	u.btn(Rect2(r.position.x+24,r.end.y-44,110,26),"Back",func():naming=false;slots=[];u.open("title"));u.btn(Rect2(r.end.x-154,r.end.y-44,130,26),"Begin",func():naming=false;slots=[];G.game.begin(new_slot,nm.strip_edges(),nlook.duplicate()),{"off":nm.strip_edges()=="","size":18,"main":"Begin"})
var letters:=false
func _letters(r:Rect2)->void:   ## writing a name with a controller
	u.txt(Vector2(r.get_center().x,r.position.y+60),nm+("_" if fmod(u.t,1.)<.6 else " "),24,INK,1);var up:=nm=="" or nm.ends_with(" ");var i:=0
	for c in "abcdefghijklmnopqrstuvwxyz-'":
		var l:String=c.to_upper() if up else c;u.btn(Rect2(r.position.x+82+(i%7)*52,r.position.y+106+int(i/7)*38,46,32),l,func():if nm.length()<14:nm+=l,{"size":18});i+=1
	u.btn(Rect2(r.position.x+82,r.position.y+264,98,30),"Space",func():if nm.length()<14 and nm!="":nm+=" ");u.btn(Rect2(r.position.x+186,r.position.y+264,98,30),"Delete",func():nm=nm.substr(0,nm.length()-1));u.btn(Rect2(r.position.x+290,r.position.y+264,150,30),"Done",func():letters=false;u.focus=-1,{"main":"Done","off":nm.strip_edges()==""})
func type_key(e:InputEventKey)->void:
	if not e.pressed:return
	if e.keycode==KEY_BACKSPACE:nm=nm.substr(0,nm.length()-1)
	elif e.unicode>=32 and nm.length()<14:nm+=char(e.unicode)
# ---- three classes in the dream
func s_class()->void:
	var s:=z();var r:=Rect2(s.x*.5-300,s.y*.5-180,600,360);title(r,"You wake up as...");var i:=0
	for c in DB.CLASS:
		var q:=Rect2(r.position.x+24+i*188,r.position.y+52,176,250);u.inset(q);var on:bool=u.btn(q,"",func():u.shut();u.picked.emit(DB.CLASS.find(c)),{"bare":true})
		if on:cset=c
		u.txt(Vector2(q.get_center().x,q.position.y+8),DB.CNAME[c],22,GOLD if on else INK,1);u.fit("res://art/ui/bags/bag-%s-%s.png"%[c,"open" if on else "closed"],Rect2(q.position+Vector2(20,34),Vector2(136,120)));u.para(q.position+Vector2(10,160),{"melee":"You fight up close with a sword. You roll out of danger and can block with a shield.","ranged":"You fight from far away with a bow. You slip off in a puff of smoke.","magic":"You throw light from a wand that finds its way. You blink from spot to spot."}[c],158,14,DIM);i+=1
	u.txt(Vector2(r.get_center().x,r.end.y-40),"You can become another class later, at the mirror in your house.",15,DIM,1)
# ---- items
func set_tip(it:Dictionary)->Array:   ## what the set of this piece does, and how much of it you wear
	var n:=0;var t:=int(it.t);for k in["helm","chest","legs","gloves","boots"]:
		var i=G.S.wear.get(k);if k=="gloves" and i==null and G.weapon().w=="gloves":i=G.weapon()
		if i!=null and int(i.t)==t and i.c==it.c:n+=1
	if t<1:return []
	return [["%s set, you wear %d of 5"%[DB.SETN[it.c][t],n],GOLD,13],["3 pieces: "+DB.SET3[t],GRN if n>=3 else DIM,13],["5 pieces: "+DB.SET5[it.c][t],GRN if n>=5 and it.c==G.S.cls else DIM,13]]
func set_text(x:float,y:float,w:=306.)->void:   ## under your figure: the set you wear
	var q:=G.set_now()
	if q.n<2:u.para(Vector2(x,y),"Armor of one class and one tier makes a set. Three pieces help you against the bosses of their land. Five have a power of their own.",w,14,DIM);return
	u.txt(Vector2(x,y),"%s, %d of 5"%[DB.SETN[q.c][q.t],q.n],15,GOLD);y+=17
	y+=u.para(Vector2(x,y),"3: "+DB.SET3[q.t],w,13,GRN if q.n>=3 else DIM)+1.
	u.para(Vector2(x,y),"5: "+DB.SET5[q.c][q.t]+("" if q.c==G.S.cls else " Only for %s."%DB.CNAME[q.c]),w,13,GRN if q.n>=5 and q.c==G.S.cls else DIM)
func item_tip(it:Dictionary,cmp:=true)->Array:
	var L:=[[DB.iname(it),GOLD,17]]
	if it.k=="weapon":
		var W:Dictionary=DB.WEAPON[it.w];L.append(["%s, level %s"%[DB.CNAME[it.c],["0","1-10","11-20","21-30","31-40","41-49","50"][it.t]],DIM]);L.append(["%d damage, %.2f a second"%[int(DB.idmg(it)),1. if it.has("boss") else W.v],INK])
		L.append([W.tr if not it.has("boss") else "Its special is back after 6 seconds, not 8.",DIM]);L.append(["%s: %s"%[(W.sp if not it.has("boss") else DB.BOSSW[it.c][2]),(W.spd if not it.has("boss") else DB.BOSSW[it.c][3])],Color("d8c8ff")])
		if W.th or it.has("boss"):L.append(["Takes both hands. No shield.",DIM])
	elif DB.SHARE.has(it.k):
		var d:=DB.piece_def(it);L.append(["%s armor, level %s"%[DB.CNAME[it.c],["0","1-10","11-20","21-30","31-40","41-49","50"][it.t]],DIM]);var by:={};for c in DB.CLASS:by[c]=int(round(d[DB.tri(it.c,c)]))
		L.append(["Defense: %d Melee, %d Ranged, %d Magic"%[by.melee,by.ranged,by.magic],INK])
	elif it.k=="shield":L.append(["+%d%% defense, %d%% with a full set"%[2*int(it.t),3*int(it.t)],INK]);L.append(["Lets you block.",DIM])
	else:
		L.append(["+5 to every defense",INK])
		if it.k=="ring":L.append(["+%s%% damage"%str(DB.RINGV[int(it.t)]).trim_suffix(".0"),INK])
		if it.k=="neck":L.append(["+%d%% health"%int(DB.NECKV[int(it.t)]),INK])
	if it.get("uq","")!="":L.append(["%s: %s"%[DB.RARE[it.uq][0],DB.RARE[it.uq][2]],Color("ffd76a")])
	if int(it.get("tm",0))>0:L.append(["Tempered %d of 5 times: +%d%% %s"%[it.tm,int(it.tm)*(5 if it.has("boss") else 2 if it.k=="weapon" else 1),"damage" if it.k=="weapon" else "defense"],Color("ffc890")])
	if it.has("en"):var E:Array=DB.ENCH[it.en[0]];L.append(["%s: %s, %s"%[E[0],E[2].to_lower(),DB.en_txt(it.en[0],int(it.en[1]))],Color("9fe0ff")])
	if it.get("so","")!="":for p in DB.PART:if DB.PART[p][0]==it.so:L.append(["%s: %s"%[DB.PART[p][1],DB.PART[p][2]],Color("9af0b0")])
	if DB.SHARE.has(it.k):L.append_array(set_tip(it))
	return L
var swap:={}   ## the ring that waits for a hand
func _swap_box()->void:   ## you wear two rings already: which one comes off
	if swap.is_empty():return
	if not swap in G.S.inv:swap={};return
	var s:=z();u.hot=[];u.tip([]);u.tab_cb=Callable();u.sub_cb=Callable();u.C.draw_rect(Rect2(Vector2.ZERO,s),Color(.02,.01,.03,.62));var r:=Rect2(s.x*.5-230,s.y*.5-140,460,280);title(r,"Swap out which ring?");var weak:=0 if Stands.worth(G.S.wear.ring1,G.S.cls)<=Stands.worth(G.S.wear.ring2,G.S.cls) else 1
	u.fit(DB.icon(swap),Rect2(r.position+Vector2(24,46),Vector2(40,40)),Color.WHITE,1.4);u.txt(r.position+Vector2(74,48),"You put on: "+DB.iname(swap),16,GOLD);var t:=", ".join(item_tip(swap).slice(2).map(func(l):return l[0]));u.para(r.position+Vector2(74,67),t,360,13,DIM)
	for i in 2:
		var it:Dictionary=G.S.wear["ring%d"%(i+1)];var q:=Rect2(r.position.x+20+i*214,r.position.y+106,206,120);u.btn(q,"",func():var it_:=swap;swap={};u.focus=-1;equip(it_,"ring%d"%(i+1)),{"start":i==weak,"sel":false})
		u.fit(DB.icon(it),Rect2(q.position+Vector2(8,8),Vector2(36,36)),Color.WHITE,1.4);u.para(q.position+Vector2(50,10),DB.iname(it),150,15,INK);var y:=q.position.y+48.
		for l in item_tip(it).slice(1):y+=u.para(Vector2(q.position.x+10,y),l[0],188,13,l[1])+1.
	u.btn(Rect2(r.end.x-112,r.end.y-38,92,24),"Neither",func():swap={};u.focus=-1)
func equip(it:Dictionary,slot:="")->void:
	var S:=G.S
	if it.k=="weapon":
		if it.c!=S.cls:say("Only %s can use this."%DB.CNAME[it.c]);return
		var i:int=S.cur;if S.weapons[i]!=null and S.weapons[1-i]==null:i=1-i
		var old=S.weapons[i];S.weapons[i]=it;S.inv.erase(it);if old!=null and int(old.t)>0:S.inv.append(old)
		S.cur=i
	else:
		var k:String=it.k
		if k=="ring":
			if S.wear.get("ring1")!=null and S.wear.get("ring2")!=null and slot=="":swap=it;u.focus=-1;return   # both hands have one: you say which
			k=slot if slot!="" else "ring1" if S.wear.get("ring1")==null else "ring2"
		var old=S.wear.get(k);S.wear[k]=it;S.inv.erase(it);if old:S.inv.append(old)
	G.audio.play("equip");G.player.refresh();G.save()
func say(s:String)->void:msg=s;msg_t=u.t
func unequip(k:String)->void:
	if G.S.inv.size()>=20:say("Your bag is full.");return
	var it=G.S.wear.get(k);if it:G.S.inv.append(it);G.S.wear[k]=null;G.audio.play("equip");G.player.refresh();G.save()
var ghosts:={};var ghost_c:=""
func ghost_k(n:String)->String:
	for k in DB.SLOTN:if DB.SLOTN[k]==n:return "ring" if str(k).begins_with("ring") else k
	return "ring"
func cell(q:Rect2,it,cb:Callable,empty:="",sel_:=false,start:=false)->bool:
	var c:String=G.S.cls;u.fit("res://art/ui/frames/slot-%s.png"%c,q,Color.WHITE,1.4);var on:bool=u.btn(q,"",cb,{"bare":true,"start":true} if start else {"bare":true})
	if sel_:u.C.draw_rect(q.grow(1),Color("c89040"),false,2.)
	if it:
		u.fit(DB.icon(it),q.grow(-5));if int(it.get("tm",0))>0:u.txt(Vector2(q.end.x-4,q.end.y-15),"+%d"%it.tm,13,Color("ffc890"),2)
		if it.has("en"):u.C.draw_rect(Rect2(q.position+Vector2(4,4),Vector2(4,4)),Color("9fe0ff"))
		if u.screen=="bag" and it in G.S.inv:_mark_cell(q,rank(it))
		if it.get("uq","")!="":star_(Vector2(q.end.x-9,q.position.y+9) if u.screen!="bag" or not it in G.S.inv else Vector2(q.position.x+9,q.end.y-9))
		if not u.screen in["bag","closet"] and is_worn(it):_worn(q)
		if on:
			if u.screen in["bag","craft","closet"]:look=it   # the box at the side says it all
			elif not G.input.pad or not u.screen in["forge","ench"]:u.tip(item_tip(it))
	elif empty!="":   # a faint picture of what goes here
		if G.S.cls!=ghost_c:ghost_c=G.S.cls;ghosts={}
		var k:String=empty.to_lower()
		if not ghosts.has(k):ghosts[k]=DB.icon(DB.item("weapon",ghost_c,1,{"melee":"sword","ranged":"bow","magic":"wand"}[ghost_c]) if k.begins_with("weapon") else DB.item(ghost_k(empty),ghost_c,1))
		u.fit(ghosts[k],q.grow(-7),Color(.40,.36,.40,.42))
		if on:u.tip([[empty,DIM]])
	return on
func star_(p:Vector2)->void:u.hud.star(p,5.)   ## a part of a miniboss is in it
func is_worn(it:Dictionary)->bool:   ## on you right now, or the same thing as what you have on
	for o in G.S.wear.values()+G.S.weapons:
		if o==null:continue
		if is_same(o,it) or not it.has("id") and o.k==it.k and int(o.t)==int(it.t) and o.get("c","")==it.get("c","") and o.get("w","")==it.get("w",""):return true
	return false
func _worn(q:Rect2)->void:var w:float=u.width("Worn",11)+6.;var b:=Rect2(q.position.x+1,q.end.y-13,w,12);u.C.draw_rect(b,Color(.10,.22,.12,.94));u.txt(b.position+Vector2(3,0),"Worn",11,GRN)
## you, next to the bench: what you have on now, and how the piece you picked would look on you
func figure(R:Rect2,c:String,it:={})->void:
	var g:=Stands.gear(c);var l:Dictionary=(look_now() if c==G.S.cls else Stands.look(c)).duplicate(true);l.hide_helm=false;l.erase("stand")
	if not it.is_empty() and (it.get("c","")==c or it.get("c","")==""):
		if DB.SHARE.has(it.k) or it.k=="shield":l.gear[it.k]=[it.c,maxi(1,int(it.t))]
		elif it.k=="cape":l.cape=int(it.t)
		elif it.k=="weapon" and not it.has("boss"):
			l.weapon=it.w;l.wtier=maxi(1,int(it.t));if DB.wp(it.w).th:l.gear.erase("shield");l.wtier=maxi(6,l.wtier)
			if it.w=="gloves":l.gear["gloves"]=["magic",maxi(1,int(it.t))]
	var side:=26.;doll_draw(Rect2(R.position.x+side,R.position.y,R.size.x-side*2.,R.size.y),l);var A:=["helm","chest","legs","gloves","boots"];var B:=["weapon","shield","cape","neck","ring1","ring2"];var st:=minf(29.,R.size.y/6.)
	for k in 2:
		var L:Array=[A,B][k]
		for i in L.size():
			var o=g.weapons[int(g.cur)] if L[i]=="weapon" else g.wear.get(L[i]);var q:=Rect2(R.position.x if k==0 else R.end.x-side,R.position.y+i*st,side,minf(26.,st-2.));u.C.draw_rect(q,Color(.05,.03,.06,.7));u.C.draw_rect(q,Color("6a4a30") if o==null else Color("a88050"),false,1.)
			if o!=null:u.fit(DB.icon(o),q.grow(-2),Color.WHITE,1.);if q.has_point(u.mouse) and not G.input.pad:u.tip(item_tip(o))
func s_bag()->void:
	var S:=G.S;var r:=paged();var c:String=S.cls;look={};title(r,"%s, level %d %s"%[S.name,G.lv(),DB.CNAME[c]]);subtabs(r,["Gear","Materials"],bag_tab,func(i):bag_tab=i)
	var x:=r.position.x+22;var y:=r.position.y+52
	doll_draw(Rect2(x+56,y-2,196,216),look_now())
	var L:=["helm","cape","chest","legs","neck","gloves","boots","shield"]
	for i in 8:cell(Rect2(x+(0. if i<4 else 262.),y+(i%4)*52,46,46),S.wear.get(L[i]),unequip.bind(L[i]),DB.SLOTN[L[i]])
	y+=220;for i in 2:cell(Rect2(x+i*50,y,46,46),S.wear.get("ring%d"%(i+1)),unequip.bind("ring%d"%(i+1)),"Ring")
	for i in 2:cell(Rect2(x+212+i*50,y,46,46),S.weapons[i],func():S.cur=i;G.player.refresh(),"Weapon %d"%(i+1),S.cur==i and S.weapons[i]!=null)
	var d:=G.defense();u.txt(Vector2(x+154,y+7),"Defense",15,DIM,1);u.txt(Vector2(x+154,y+24),"%d / %d / %d"%[d.melee,d.ranged,d.magic],16,INK,1);y+=58
	set_text(x,y-4)
	x=r.position.x+350;y=r.position.y+52;bag_tab=mini(bag_tab,1);parts(2,bag_tab,"Gear, materials",func(i):bag_tab=i)
	var Q:=Rect2(r.position.x+648,y-2,r.end.x-20-r.position.x-648,r.end.y-46-y);u.inset(Q);Q=Q.grow(-11)
	if bag_tab==0:
		for i in 20:
			var it=S.inv[i] if i<S.inv.size() else null;cell(Rect2(x+(i%5)*57,y+int(i/5)*57,50,50),it,func():if it:equip(it),"",false,i==0)
		u.btn(Rect2(x,r.end.y-39,104,25),"Best gear",func():
			var n:=Stands.best(c);say("This is the best you have." if n<1 else "One piece changed." if n==1 else "%d pieces changed."%n),{"main":"Best gear"})
		u.para(Vector2(x,y+236),("Choose" if G.input.pad else "Click")+" a piece to put it on, or to take it off. A green arrow marks what is better than yours.",278,14,DIM)
	else:
		var mat:String=more.materials(x,y)
		if mat!="":more.info(Q,mat)
		else:_totals(Q,"%s a material, a part or a tool to see what it is for.")
	if bag_tab==0:
		if look.is_empty():_totals(Q)
		else:_detail(Q,look)
	x=r.position.x+350
	if u.t-msg_t<2.5:u.txt(Vector2(x+(112 if bag_tab==0 else 0),r.end.y-34),msg,15,RED if msg.contains("full") or msg.begins_with("Only") else GOLD)
	close_btn(r);_swap_box()
# ---- quests: what you have taken, and what is behind you
var log_top:=-1
# ---- quests: what to do, where it is, and which one the gold arrow follows
var qsel:="?";var qtab:=0
func _quest_row(q:Dictionary,r:Rect2,act:String,cb:Callable,sel_:bool)->bool:
	var i:Dictionary=G.quest.info(q.id);var on:bool=u.btn(r,"",cb,{"sel":sel_,"start":sel_})
	u.hud.diamond(r.position+Vector2(15,r.size.y*.5),q.id==act);u.txt(r.position+Vector2(28,4),u.hud.clip(q.t,r.size.x-38,16),16,GOLD if q.id==act else INK)
	if not i.is_empty():u.txt(r.position+Vector2(28,21),u.hud.clip("%s. %s"%[place(i.map),G.quest.far_text(i.map)] if i.map!="" else i.kind,r.size.x-38,13),13,DIM)
	return on
func _group(p:Vector2,side:int,w:float)->float:   ## the line above the main story, and above everything else
	var t:String=["Main story","Side stories"][side];var c:=GOLD if side==0 else Color("a8c8e8")
	if side==0:u.hud.star(p+Vector2(7,9),6.5)
	else:u.hud.ring(p+Vector2(7,9),4.5)
	u.txt(p+Vector2(19,1),t,15,c);var x:float=p.x+27.+u.width(t,15);u.C.draw_rect(Rect2(x,p.y+9,p.x+w-x,1),Color("6a4a30"));return p.y+22.
func s_follow()->void:   ## the short list, over the game: pick the quest you want to follow
	var s:=z();var T:Array=G.quest.taken();var act:String=G.quest.active();var i:Dictionary=G.quest.info(act) if T.size()>0 else {};var th=0. if i.is_empty() else u.pheight(i.text,300,14)+8.
	var h=92.+maxf(1.,T.size())*42.+th+22.*(int(T.any(func(q):return q.id==""))+int(T.any(func(q):return q.id!="")));var r:=Rect2(s.x*.5-180,maxf(20.,s.y*.5-h*.5),360,h);title(r,"Follow a quest");var y:=r.position.y+46
	var was:=-1
	for q in T.slice(0,8):
		if int(q.id!="")!=was:was=int(q.id!="");y=_group(Vector2(r.position.x+22,y),was,316.)
		_quest_row(q,Rect2(r.position.x+20,y,320,38),act,func():
			if G.quest.follow(q.id) and not G.changing or G.changing:u.shut(),q.id==act);y+=42
	if T.is_empty():u.para(Vector2(r.position.x+24,y),"You have no quest right now. Notice boards in the towns have work.",310,15,DIM);y+=40
	if not i.is_empty():u.para(Vector2(r.position.x+28,y+2),i.text,300,14);y+=th
	u.btn(Rect2(r.position.x+20,r.end.y-36,156,24),"All about your quests",func():qsel=act;u.open("quests"),{"size":14});u.btn(Rect2(r.end.x-100,r.end.y-36,80,24),"Close",u.shut)
func s_quests()->void:
	var r:=paged();title(r,"Quests" if qtab<2 else "Achievements");var x:=r.position.x+20;var y:=r.position.y+48;var T:Array=G.quest.taken();var act:String=G.quest.active()
	subtabs(r,["Now","Done","Achievements"],qtab,func(k):qtab=k)
	parts(3,qtab,"Now, done, achievements",func(k):qtab=k)
	if qtab==2:G.feats.page(r);close_btn(r);return
	if qtab==1:
		var qs:Array=G.quest.log().filter(func(q):return q[1]==2);qs.reverse();var A:=[[],[]]
		for q in qs:A[int(q.size()>2 and q[2])].append(q[0])
		var n:=int((r.end.y-54-y-24.)/20.);var cw:=r.size.x*.5-28.;var most:=maxi(A[0].size(),A[1].size());log_top=clampi(log_top,0,maxi(0,most-n))
		for k in 2:
			var xx:=x+k*(cw+16.);var y0:=_group(Vector2(xx,y),k,cw)
			if A[k].is_empty():u.para(Vector2(xx+4,y0),"Your story has only begun." if k==0 else "Nothing yet. Notice boards in the towns have work.",cw-8,15,DIM)
			for i in mini(n,A[k].size()-log_top):u.txt(Vector2(xx+4,y0+i*20),u.hud.clip(A[k][log_top+i],cw-8,16),16,GRN)
		if most>n:u.btn(Rect2(x,r.end.y-38,80,22),"Newer",func():log_top-=n,{"off":log_top<=0});u.btn(Rect2(x+86,r.end.y-38,80,22),"Older",func():log_top+=n,{"off":log_top>=most-n})
		close_btn(r);return
	if not T.any(func(q):return q.id==qsel):qsel=act
	var was:=-1
	for q in T.slice(0,6):
		if int(q.id!="")!=was:was=int(q.id!="");y=_group(Vector2(x+2,y),was,326.)
		if _quest_row(q,Rect2(x,y,330,38),act,func():qsel=q.id,q.id==qsel) and G.input.pad:qsel=q.id
		y+=42
	if T.is_empty():u.para(Vector2(x,y),"You have no quest right now.",280,15,DIM);y+=24
	# what would help you now
	var H:Array=G.quest.hints()
	if H.size()>0 and y<r.end.y-88:
		y+=6;u.txt(Vector2(x,y),"Good to know",16,GOLD);y+=21
		for t in H:
			var h_=u.pheight(t,312,14)
			if y+h_>r.end.y-14:break
			u.C.draw_circle(Vector2(x+5,y+8),2.2,GOLD);u.para(Vector2(x+14,y),t,312,14);y+=h_+5
	# the one you are looking at
	var i:Dictionary=G.quest.info(qsel) if T.size()>0 else {}
	if i.is_empty():close_btn(r);return
	var Q:=Rect2(x+344,r.position.y+48,r.size.x-384,r.size.y-98);u.inset(Q);Q=Q.grow(-12);y=Q.position.y;var w:=Q.size.x
	u.txt(Vector2(Q.position.x,y),u.hud.clip(i.title,w,20),20,GOLD);y+=25;u.txt(Vector2(Q.position.x,y),i.kind,13,DIM);y+=22
	for t in i.done.slice(-3):
		u.C.draw_polyline(PackedVector2Array([Vector2(Q.position.x+1,y+8),Vector2(Q.position.x+5,y+12),Vector2(Q.position.x+12,y+4)]),GRN,2.,true);var h_=u.pheight(t,w-22,14);u.para(Vector2(Q.position.x+20,y),t,w-22,14,DIM);y+=h_+4
	u.hud.diamond(Vector2(Q.position.x+6,y+9),true);var h2=u.pheight(i.text,w-22,16);u.para(Vector2(Q.position.x+20,y),i.text,w-22,16);y+=h2+12
	if i.map!="":
		u.C.draw_rect(Rect2(Q.position.x,y,w,1),Color("6a4a30"));y+=8;u.txt(Vector2(Q.position.x,y),"Where",14,DIM);u.txt(Vector2(Q.position.x+58,y-1),place(i.map),16);y+=19;u.txt(Vector2(Q.position.x+58,y),"%s, in %s"%[G.quest.far_text(i.map),DB.AREAS[int(G.quest.graph[i.map].area)].replace("The ","the ")] if G.quest.graph.has(i.map) else "",13,DIM);y+=23
	if not i.give.is_empty() or i.pts>0:
		u.txt(Vector2(Q.position.x,y+2),"You get",14,DIM);var gx:=Q.position.x+58
		if i.pts>0:u.txt(Vector2(gx,y+1),"%d points"%i.pts,15);gx+=u.width("%d points"%i.pts,15)+16
		for k in i.give:
			u.fit(DB.micon(k),Rect2(gx,y-1,26,22));var gt:="%d %s"%[int(i.give[k]),DB.mname(k)];u.txt(Vector2(gx+29,y+1),gt,15);gx+=u.width(gt,15)+44
			if gx>Q.end.x-70:gx=Q.position.x+58;y+=24
		y+=26
	var town:="";var best:=99   # the ally town that is closest to it
	for a in G.S.towns:
		var m:String=DB.TOWN_MAP[int(a)];var d:=hops(m,i.map)
		if d<best:best=d;town=m
	var b:=Q.end.y-24.;var can:bool=G.travel_no()=="";var id:String=qsel
	u.btn(Rect2(Q.position.x,b,118,25),"Follow this" if id!=act else "You follow it",func():
		if G.quest.follow(id) and G.changing:u.shut(),{"off":id==act,"size":15,"main":"Follow this"})
	u.btn(Rect2(Q.position.x+124,b,90,25),"On the map",func():map_tab=0 if i.map==G.map_id else 1;land_to=i.map;u.open("map"),{"size":15})
	if town!="" and town!=G.map_id and best<hops(G.map_id,i.map):u.btn(Rect2(Q.position.x+220,b,w-220,25),"Go to "+DB.TOWNS[DB.TOWN_MAP.find(town)],func():
		if id!=act:G.quest.follow(id)
		if not G.changing:u.shut();G.travel(town,"plaza",Vector3.INF,true),{"off":not can,"size":14})
	close_btn(r)
var land_to:=""   ## the place the big map should show first
func hops(a:String,b:String)->int:
	if not G.quest.graph.has(a) or not G.quest.graph.has(b):return 99
	var seen:={a:0};var q:=[a]
	while q.size()>0:
		var m:String=q.pop_front()
		if m==b:return seen[m]
		for e in G.quest.graph[m].ex:if not seen.has(e[0]):seen[e[0]]=seen[m]+1;q.append(e[0])
	return 99
# ---- work table
func have(c:Dictionary)->bool:
	for k in c:
		if int(G.S.sparks if k=="sparks" else G.S.mats[k])<c[k]:return false
	return true
func pay(c:Dictionary)->void:
	for k in c:
		if k=="sparks":G.S.sparks-=c[k]
		else:G.S.mats[k]-=c[k]
func cost_row(p:Vector2,c:Dictionary,wide:=296.)->void:   ## "Copper 0 of 5", as large as the place allows
	var x:=p.x;var T:=[];var fs:=16
	for k in c:T.append("%s %d of %d"%[DB.mname(k),mini(int(G.S.sparks if k=="sparks" else G.S.mats[k]),999999),c[k]])
	while fs>11:
		fs-=1;var w:=0.;for t in T:w+=30.+u.width(t,fs)+10.
		if w-10.<=wide:break
	var i:=0
	if c.size()>3:   # two rows of two
		for k in c:u.fit(DB.micon(k),Rect2(p.x+(i%2)*wide*.5,p.y-24.+int(i/2)*24,26,22));u.txt(Vector2(p.x+(i%2)*wide*.5+29,p.y-19.+int(i/2)*24),T[i],14,GRN if int(G.S.sparks if k=="sparks" else G.S.mats[k])>=int(c[k]) else RED);i+=1
		return
	for k in c:u.fit(DB.micon(k),Rect2(x,p.y,26,22));u.txt(Vector2(x+29,p.y+(22.-fs)*.5+1.),T[i],fs,GRN if int(G.S.sparks if k=="sparks" else G.S.mats[k])>=int(c[k]) else RED);x+=30.+u.width(T[i],fs)+10.;i+=1
func makeable()->Array:
	var L:=[];
	for k in["helm","chest","legs","gloves","boots"]:L.append(DB.item(k,cset,ct))
	L.append(DB.item("shield",cset,ct))
	for w in DB.WEAPON:if DB.WEAPON[w].c==cset and DB.WEAPON[w].d[ct]>0:L.append(DB.item("weapon",cset,ct,w))
	for k in["cape","neck","ring"]:L.append(DB.item(k,cset if k=="cape" else "",ct))
	return L
func all_gear()->Array:
	var L:=[];for w in G.S.weapons:if w and int(w.t)>0:L.append(w)
	for s in["helm","chest","legs","gloves","boots","shield","cape","neck","ring1","ring2"]:if G.S.wear.get(s):L.append(G.S.wear[s])
	L.append_array(G.S.inv);return L
# ---- the benches: work table, forge, enchanting table and trading all look the same. What you have is on the left, the one you picked is on the right, with its price and one button at the bottom
var ctab:=0;var etab:=0;var part_:="";var en_:="";var el_:=""
func bench(t:String,T:Array,now:int,to:Callable)->Array:   ## the frame. returns the left and the right box
	var r:=frame();u.panel(r);u.txt(Vector2(maxf(r.get_center().x,r.position.x+50.+T.size()*100+u.width(t,24)*.5),r.position.y+16),t,24,GOLD,1);var y:=r.position.y+48
	if T.size()>1:
		for i in T.size():u.btn(Rect2(r.position.x+20+i*100,r.position.y+16,96,22),T[i],func():to.call(i);sel={};msg="",{"sel":now==i})
		tabs(T.size(),now,func(i):to.call(i);sel={};msg="")
	var L:=Rect2(r.position.x+20,y,maxf(388.,r.size.x-374.),r.end.y-46-y);var Q:=Rect2(L.end.x+10,y,r.end.x-30-L.end.x,r.end.y-46-y);u.inset(L);u.inset(Q)
	if u.t-msg_t<4. and msg!="":u.txt(Vector2(L.position.x+4,r.end.y-34),msg,16,GOLD)
	close_btn(r);return [L.grow(-10),Q.grow(-12)]
func head(Q:Rect2,pic:String,name_:String,sub:="")->float:   ## picture and name on top of the right box. returns where the text can go on
	u.fit(pic,Rect2(Q.position-Vector2(4,2),Vector2(50,50)),Color.WHITE,1.5);var y:=Q.position.y+2.;var n=u.para(Vector2(Q.position.x+54,y+(0. if sub!="" else 10.)),name_,Q.size.x-54,17,GOLD)
	if sub!="":u.para(Vector2(Q.position.x+54,y+n+1),sub,Q.size.x-54,13,DIM)
	return Q.position.y+58
func deal(Q:Rect2,c:Dictionary,label:String,cb:Callable,off:=false)->void:   ## price and button at the bottom of the right box
	var h:float=more.short_h(Q,c);u.C.draw_rect(Rect2(Q.position.x,Q.end.y-62-h-(24 if c.size()>3 else 0),Q.size.x,1),Color("6a4a30"))
	if not c.is_empty():cost_row(Vector2(Q.position.x,Q.end.y-56-h),c,Q.size.x)
	var y_:=Q.end.y-32.-h;for k in more.missing(c):y_+=u.para(Vector2(Q.position.x,y_),more.short_line(k),Q.size.x,13,Color("ffc0a8"))+1.
	u.btn(Rect2(Q.position.x,Q.end.y-27,Q.size.x,27),label,func():pay(c);cb.call(),{"off":off or not have(c),"size":17,"main":label})
func deal_h(Q:Rect2,c:Dictionary)->float:return 62.+more.short_h(Q,c)+(24. if c.size()>3 else 0.)   ## how high the price is, with the lines about what is missing
func lines(Q:Rect2,y:float,L:Array,low:float)->float:   ## text that never runs into what is below: the letters get a little smaller when there is a lot to say
	for k in[0,1,2]:
		var h:=0.;for l in L:h+=u.pheight(l[0],Q.size.x,(l[2] if l.size()>2 else 15)-k)+2.
		if y+h<=low or k==2:
			for l in L:y+=u.para(Vector2(Q.position.x,y),l[0],Q.size.x,(l[2] if l.size()>2 else 15)-k,l[1])+2.
			return y
	return y
func gear_grid(L:Rect2,G_:Array,none:String)->void:
	if G_.is_empty():u.para(L.position+Vector2(4,4),none,L.size.x-10,16,DIM);return
	var fig:=L.size.x>=460.;var nc:=6 if fig else int(L.size.x/50.)
	if fig:figure(Rect2(L.end.x-172,L.position.y+34,172,minf(176.,L.size.y-34.)),G.S.cls);u.txt(Vector2(L.end.x-86,L.position.y+8),"You",15,GOLD,1)
	for i in mini(G_.size(),nc*6):if cell(Rect2(L.position+Vector2((i%nc)*50,int(i/nc)*(L.size.y/6. if G_.size()>nc*5 else 54.)),Vector2(45,45)),G_[i],func():sel=G_[i];part_="";en_="","",not sel.is_empty() and is_same(sel,G_[i]),i==0) and G.input.pad:sel=G_[i]
# what you wear against what you look at
func worn_like(it:Dictionary):
	if it.k=="weapon":return G.S.weapons[G.S.cur] if G.S.weapons[G.S.cur]!=null and it.c==G.S.cls else null
	if it.k=="ring":   # an empty hand first, else the weaker of the two
		var a=G.S.wear.get("ring1");var b=G.S.wear.get("ring2")
		if a==null or b==null:return null
		return a if Stands.worth(a,G.S.cls)<=Stands.worth(b,G.S.cls) else b
	return G.S.wear.get(it.k)
func cmp_rows(it:Dictionary)->Array:   ## name, yours, this one, how it is written, better 1 worse -1
	var o=worn_like(it);var L:=[]
	if it.k=="weapon":
		var v:=func(q)->Array:
			if q==null:return [0.,0.,0.]
			var d:=float(DB.idmg(q));var a:float=1. if q.has("boss") else DB.WEAPON[q.w].v;return [d,a,d*a]
		var A:Array=v.call(o);var B:Array=v.call(it)
		for i in 3:L.append([["Damage","Attacks a second","Damage a second"][i],A[i],B[i],"%.2f" if i==1 else "%d",signf(snappedf(B[i]-A[i],.01))])
	elif DB.SHARE.has(it.k):
		var A:Array=DB.piece_def(o) if o else [0.,0.,0.];var B:Array=DB.piece_def(it)
		for c in DB.CLASS:var x:=roundf(A[DB.tri(o.c,c)]) if o else 0.;var y:=roundf(B[DB.tri(it.c,c)]);L.append(["Against "+DB.CNAME[c],x,y,"%d",signf(y-x)])
		var t:=clampi(maxi(1,G.tier()),1,6);var let:=func(q)->float:return 100.*DB.SHARE[it.k]*clampi(t-(int(q.t) if q else 0),0,2)*DB.BEHIND[t]
		var p:float=let.call(o);var r:float=let.call(it);if p>.4 or r>.4:L.append(["Too old for this land, you take",p,r,"%d%% more",signf(p-r),true])
	elif it.k=="shield":var x:=2.*int(o.t) if o else 0.;L.append(["Defense",x,2.*int(it.t),"%d%%",signf(2.*int(it.t)-x)])
	else:
		L.append(["Every defense",5. if o else 0.,5.,"%d",0. if o else 1.])
		for q in[["ring","More damage",DB.RINGV,"%.1f%%"],["neck","More health",DB.NECKV,"%d%%"]]:if it.k==q[0]:var x:float=q[2][int(o.t)] if o else 0.;var y:float=q[2][int(it.t)];L.append([q[1],x,y,q[3],signf(y-x)])
	return L
func worn(it:Dictionary)->bool:return not it in G.S.inv and not it in G.S.get("closet",[])
func s_closet()->void:Stands.closet(self)
func can_wear(it:Dictionary)->bool:return it.k!="weapon" or it.c==G.S.cls
func rank(it:Dictionary)->int:   ## is it better than what you wear: 1, 0 or -1
	if not can_wear(it):return 0
	var L:=cmp_rows(it);if it.k=="weapon":return int(L[2][4])
	var d:=0.;for l in L:if l.size()<6:d+=l[2]-l[1]
	return int(signf(d))
func _tri(p:Vector2,d:int,k:=1.)->void:   ## a small arrow: up in green, down in red, or two lines for the same
	if d==0:for i in 2:u.C.draw_rect(Rect2(p+Vector2(-4,-3+i*4)*k,Vector2(8,2)*k),DIM);return
	var P:=PackedVector2Array([p+Vector2(0,-5*d)*k,p+Vector2(5.5,4*d)*k,p+Vector2(-5.5,4*d)*k]);var c:=GRN if d>0 else RED;u.C.draw_colored_polygon(P,c);P.append(P[0]);u.C.draw_polyline(P,Color(.05,.03,.06),1.2,true)
func _mark_cell(q:Rect2,d:int)->void:if d!=0:_tri(Vector2(q.end.x-8,q.position.y+9),d,.85)
func cmp_draw(Q:Rect2,y:float,it:Dictionary)->float:   ## what you wear next to this one: two pictures, then a bar for each number
	var o=worn_like(it);var x:=Q.position.x;var w:=Q.size.x;var d:=rank(it);u.C.draw_rect(Rect2(x,y,w,1),Color("6a4a30"));y+=6
	if o:u.fit(DB.icon(o),Rect2(x-2,y-2,26,26),Color.WHITE,1.);u.txt(Vector2(x+28,y+5),u.hud.clip("Your "+DB.iname(o),w-104,14),14,DIM)
	else:u.txt(Vector2(x,y+5),"You wear nothing here",14,DIM)
	var s:String=["Weaker","The same","Better"][d+1];_tri(Vector2(x+w-u.width(s,15)-11,y+12),d);u.txt(Vector2(x+w,y+4),s,15,[RED,DIM,GRN][d+1],2);y+=29
	for l in cmp_rows(it):
		var a:float=l[1];var b:float=l[2];var m:=maxf(maxf(a,b),.01);var c:Color=[RED,INK,GRN][int(l[4])+1]
		u.txt(Vector2(x,y),l[0],14);var df:=b-a;var t:String=("+" if df>0. else "-")+l[3]%absf(df) if l[4]!=0. and l.size()<6 else "";u.txt(Vector2(x+w,y),t,14,c,2);u.txt(Vector2(x+w-48,y),l[3]%b,15,INK,2);y+=17
		u.C.draw_rect(Rect2(x,y,w,6),Color(.03,.02,.05));u.C.draw_rect(Rect2(x,y,w*minf(a,b)/m,6),Color("b8a488"))
		if l[4]!=0.:u.C.draw_rect(Rect2(x+w*minf(a,b)/m,y,w*absf(df)/m,6),(c if df>0. else Color(RED,.55)) if l.size()<6 else Color(c,.7))
		y+=11
	return y
func cmp_h(it:Dictionary)->float:return 37.+cmp_rows(it).size()*28.
var look:Dictionary={}   ## the piece the mouse is on, in the bag and at the work table
func _detail(Q:Rect2,it:Dictionary)->void:   ## the box next to the bag
	var mine:bool=worn(it);var y:=head(Q,DB.icon(it),DB.iname(it),"%s. %s, %s"%[DB.kind_name(it),DB.CNAME.get(it.get("c",""),"Any class"),LVN[int(it.t)]]);var T:=item_tip(it).slice(1).filter(func(l):return not str(l[0]).contains(", level"))
	if mine:T.push_front(["You wear this.",GRN]);lines(Q,y,T,Q.end.y);return
	if not can_wear(it):T.push_front(["Only %s can use this."%DB.CNAME[it.c],RED]);lines(Q,y,T,Q.end.y);return
	var sn:=G.set_now();if sn.n in[3,5] and DB.SHARE.has(it.k) and (it.c!=sn.c or int(it.t)!=sn.t) and G.S.wear.get(it.k)!=null and G.S.wear[it.k].c==sn.c and int(G.S.wear[it.k].t)==sn.t:T.push_front(["You would lose the power of your set.",RED])
	T=T.filter(func(l):return not str(l[0]).begins_with("Defense:") and not str(l[0]).contains("a second"))
	y=cmp_draw(Q,y,it)+4.;u.C.draw_rect(Rect2(Q.position.x,y,Q.size.x,1),Color("6a4a30"));lines(Q,y+7.,T,Q.end.y)
func _totals(Q:Rect2,hint:="%s a piece in your bag to see it next to yours.")->void:   ## nothing pointed at: how strong you are right now
	var S:=G.S;var W:=G.weapon();u.fit("res://art/ui/bags/bag-%s-open.png"%S.cls,Rect2(Q.position,Vector2(Q.size.x,96)),Color.WHITE,1.2);var y:=Q.position.y+108;var d:=G.defense();var it=S.weapons[S.cur];var L:=[["Health",str(int(G.player.maxhp))],["Defense against Melee",str(int(d.melee))],["Defense against Ranged",str(int(d.ranged))],["Defense against Magic",str(int(d.magic))]]
	if it:var a:float=1. if it.has("boss") else DB.WEAPON[it.w].v;L.insert(1,["Damage",str(int(DB.idmg(it)))]);L.insert(2,["Damage a second",str(int(DB.idmg(it)*a))])
	for l in L:u.txt(Vector2(Q.position.x,y),l[0],15,DIM);u.txt(Vector2(Q.end.x,y),l[1],16,INK,2);y+=21
	u.C.draw_rect(Rect2(Q.position.x,y+2,Q.size.x,1),Color("6a4a30"));u.para(Vector2(Q.position.x,y+10),hint%("Go to" if G.input.pad else "Point at"),Q.size.x,14,DIM)
const LVN:=["","levels 1 to 10","levels 11 to 20","levels 21 to 30","levels 31 to 40","levels 41 to 49","level 50"]
func s_craft()->void:
	var B:=bench("Work table",["Make","Raise","Break down"],ctab,func(i):ctab=i);var L:Rect2=B[0];var Q:Rect2=B[1]
	if ctab==1:raise_(L,Q);return
	if ctab==2:
		gear_grid(L,all_gear().filter(func(i):return i in G.S.inv and not i.has("boss")),"Only gear in your bag can be broken down. Take a piece off first.")
		if sel.is_empty() or not sel in G.S.inv:u.para(Q.position,"Old gear gives back half of its materials. Pick a piece on the left.",Q.size.x,15,DIM);return
		var it:=sel;var y:=head(Q,DB.icon(it),DB.iname(it));var c0:=DB.cost(it);var g:={};for k in c0:g[k]=int(c0[k]*minf(.9,(.7 if G.has_perk("waste") else .5)+G.player.en("neat")))
		u.txt(Vector2(Q.position.x,y),"You get back",15,DIM);y+=22;for k in g:u.fit(DB.micon(k),Rect2(Q.position.x,y,30,26));u.txt(Vector2(Q.position.x+38,y+5),"%d %s"%[g[k],DB.mname(k)],17);y+=30
		if it.get("so","")!="":u.txt(Vector2(Q.position.x,y),"and the part in its socket",15,DIM);y+=20
		if it.get("uq","")!="":u.para(Vector2(Q.position.x,y),"and the "+DB.RARE[it.uq][0],Q.size.x,15,DIM)
		deal(Q,{},"Break it down",func():
			G.S.inv.erase(it);for k in g:G.give(k,g[k],null,true)
			if it.get("so","")!="":G.S.parts.append(it.so)
			if it.get("uq","")!="" and not G.S.rare.has(it.uq):G.S.rare.append(it.uq)
			G.audio.play("break");say("%s is in pieces."%DB.iname(it));sel={};G.save());return
	look={};var top:=1;for c in DB.CLASS:top=maxi(top,DB.tier(maxi(1,G.lv(c))))
	for i in 3:u.btn(Rect2(L.position.x+i*68,L.position.y,64,22),DB.CNAME[DB.CLASS[i]],func():cset=DB.CLASS[i];sel={},{"sel":cset==DB.CLASS[i]})
	var known:=range(1,7).filter(func(t):return t==1 or t<=top or G.row_open(t));if not ct in known:ct=1
	for t in known:u.btn(Rect2(L.end.x-(known.size()-t+1)*27,L.position.y,24,22),str(t),func():ct=t;sel={},{"sel":ct==t,"off":t>top})
	u.sub_n="Level";u.sub_cb=func(d):ct=known[posmod(known.find(ct)+d,known.size())];sel={}
	u.txt(L.position+Vector2(2,31),DB.SETN[cset][ct]+" set, "+LVN[ct],15,DIM);var M:=makeable()
	var gx:={"Armor":0,"Weapon":0,"Jewelry":0};var gn:=gx.keys();var fig:=L.size.x>=460.
	for g in 3:u.txt(L.position+Vector2(2,52+g*92),["Armor","Weapons","Jewelry"][g],15,GOLD);u.C.draw_rect(Rect2(L.position+Vector2(68,61+g*92),Vector2(L.size.x-70-(180. if fig and g>0 else 0.),1)),Color("6a4a30"))
	for i in M.size():
		var it:Dictionary=M[i];var kd:String=DB.kind_name(it);var q:=Rect2(L.position+Vector2(gx[kd]*68,70+gn.find(kd)*92),Vector2(54,54));gx[kd]+=1;u.txt(Vector2(q.get_center().x,q.end.y+2),DB.short_name(it),12,DIM,1)
		if cell(q,it,func():sel=it,"",not sel.is_empty() and DB.iname(sel)==DB.iname(it),i==0) and G.input.pad:sel=it
		if not have(DB.cost(it)):u.C.draw_rect(q.grow(-3),Color(.05,.03,.06,.45))
	if fig:figure(Rect2(L.end.x-174,L.position.y+156,174,176),cset,sel if look.is_empty() else look)
	if (sel.is_empty() or not sel.has("t")) and look.is_empty():u.para(Q.position,"Pick something to make. You know every recipe for your level.",Q.size.x,15,DIM);return
	var it:=sel if look.is_empty() else look;var y:=head(Q,DB.icon(it),DB.iname(it),"%s. %s, %s"%[DB.kind_name(it),DB.CNAME.get(it.c,"Any class"),LVN[it.t]]);var T:=item_tip(it).slice(1).filter(func(l):return not str(l[0]).contains(", level"));var low:=Q.end.y-4.-deal_h(Q,DB.cost(it))
	if can_wear(it):T=T.filter(func(l):return not str(l[0]).begins_with("Defense:") and not str(l[0]).contains("a second"));low-=cmp_h(it)+2.
	lines(Q,y,T,low)
	if can_wear(it):cmp_draw(Q,low+2.,it)
	deal(Q,DB.cost(it),"Make it",func():
		var d:=it.duplicate();d.id=randi();G.audio.play("craft");G.S.flags["crafted"]=true
		if auto_wear(d):say("%s made, and put on."%DB.iname(d))
		else:G.S.inv.append(d);say("%s made. It is in your bag."%DB.iname(d))
		G.stat("made");G.player.refresh();G.quest.event("craft",d);G.save(),ct>top or G.S.inv.size()>=20)
	if G.S.inv.size()>=20:u.txt(Vector2(L.position.x+2,L.end.y-16),"Your bag is full.",15,RED)
## a better piece out of the one you have: it keeps what you put into it
func raise_(L:Rect2,Q:Rect2)->void:
	gear_grid(L,all_gear().filter(DB.can_raise),"Nothing here can be raised. A piece can go up one tier at a time, until it is made of starmetal.")
	if sel.is_empty() or not all_gear().any(func(i):return is_same(i,sel)) or not DB.can_raise(sel):u.para(Q.position,"Raising turns a piece into the same piece of the next tier. It costs half of what a new one costs, and it keeps its temper, its enchantment and its parts. Capes can't be raised.",Q.size.x,15,DIM);return
	var it:=sel;var n:=DB.raised(it);var c:String=it.c if it.get("c","")!="" else G.S.cls;var may:bool=G.dev() or DB.tier(maxi(1,G.lv(c)))>=int(n.t);var y:=head(Q,DB.icon(n),DB.iname(n),"out of your "+DB.iname(it));var T:=[]
	if it.k=="weapon":T.append(["Damage: %d, now %d"%[int(DB.idmg(n)),int(DB.idmg(it))],GRN,16])
	elif DB.SHARE.has(it.k):
		var A:=DB.piece_def(it);var B:=DB.piece_def(n);for k in DB.CLASS:T.append(["Defense against %s: %d, now %d"%[DB.CNAME[k],roundi(B[DB.tri(it.c,k)]),roundi(A[DB.tri(it.c,k)])],GRN,15])
	elif it.k=="shield":T.append(["Defense: +%d%%, now +%d%%"%[2*int(n.t),2*int(it.t)],GRN,16])
	elif it.k=="ring":T.append(["Damage: +%s%%, now +%s%%"%[str(DB.RINGV[int(n.t)]).trim_suffix(".0"),str(DB.RINGV[int(it.t)]).trim_suffix(".0")],GRN,16])
	else:T.append(["Health: +%d%%, now +%d%%"%[int(DB.NECKV[int(n.t)]),int(DB.NECKV[int(it.t)])],GRN,16])
	var K:=[];if int(it.get("tm",0))>0:K.append("%d of 5 tempers"%int(it.tm))
	if it.has("en"):K.append(DB.ENCH[it.en[0]][0])
	if it.get("so","")!="":for p in DB.PART:if DB.PART[p][0]==it.so:K.append(DB.PART[p][1])
	if it.get("uq","")!="":K.append(DB.RARE[it.uq][0])
	if not K.is_empty():T.append(["It keeps: "+", ".join(K)+".",Color("9fe0ff")])
	if DB.SHARE.has(it.k):T.append_array(set_tip(n))
	if not may:T.append(["You need level %d for this."%[1,1,11,21,31,41,50][int(n.t)],RED])
	var c_:=DB.raise_cost(it);lines(Q,y,T,Q.end.y-4.-deal_h(Q,c_))
	deal(Q,c_,"Raise it",func():
		it.t=int(it.t)+1;it.fail=0;G.audio.play("craft");G.S.flags["crafted"]=true;say("It is a %s now."%DB.iname(it));G.stat("made");G.player.refresh();G.quest.event("craft",it);G.save(),not may)
## the forge: a part of a miniboss goes into a piece of gear
var rsel:=""
func rare_page(L:Rect2,Q:Rect2)->void:
	var R:Array=G.S.rare
	if R.is_empty():u.para(L.position+Vector2(4,4),"You have no part of a miniboss right now. Each of the twelve minibosses has one. If you break a piece down, its part comes back to you.",L.size.x-10,16,DIM);return
	if not rsel in R:rsel=R[0]
	u.txt(L.position+Vector2(2,0),"Parts of minibosses",15,GOLD)
	for i in R.size():
		var q:=Rect2(L.position+Vector2((i%6)*50,20+int(i/6)*50),Vector2(45,45));u.fit("res://art/ui/frames/slot-%s.png"%G.S.cls,q,Color.WHITE,1.4);if u.btn(q,"",func():rsel=R[i];sel={},{"bare":true,"start":i==0}):u.tip([[DB.RARE[R[i]][0],GOLD,16],[DB.RARE[R[i]][2],INK]])
		u.fit("res://art/ui/icons/rare-%s.png"%R[i],q.grow(-5));if R[i]==rsel:u.C.draw_rect(q.grow(1),Color("c89040"),false,2.)
	var D:Array=DB.RARE[rsel];var y0:=L.position.y+26.+ceili(R.size()/6.)*50.;var F_:=all_gear().filter(func(i):return i.k==D[1] and int(i.t)>0);u.txt(Vector2(L.position.x+2,y0),"It fits into your %s"%{"chest":"chest pieces","gloves":"gloves","helm":"helmets","weapon":"weapons","shield":"shields","legs":"leg armor","boots":"boots"}[D[1]],15,GOLD);gear_grid(Rect2(L.position.x,y0+22,L.size.x,L.end.y-y0-22),F_,"You have nothing that it fits into.")
	var y:=head(Q,"res://art/ui/icons/rare-%s.png"%rsel,D[0],"Dropped by "+DB.foe[rsel].n);var T:=[[D[2],Color("ffd76a"),16],["The piece it goes into also has %s."%("5% more damage" if D[1]=="weapon" else "15% more defense"),INK] if D[1]!="shield" else ["It stays in when you raise the shield.",INK],["There is only one of these. If you break the piece down, you get the part back.",DIM,14]];var ok:bool=not sel.is_empty() and F_.any(func(i):return is_same(i,sel))
	if not ok:T.append(["Pick a piece on the left.",DIM]);lines(Q,y,T,Q.end.y);return
	var it:=sel;T.append(["Goes into: "+DB.iname(it),GRN]);if it.get("uq","")!="":T.append(["%s comes out again."%DB.RARE[it.uq][0],Color("ffc890")])
	var c:={DB.main_mat(it):10};lines(Q,y,T,Q.end.y-4.-deal_h(Q,c));var k:=rsel
	deal(Q,c,"Work it in",func():
		if it.get("uq","")!="":R.append(it.uq)
		it.uq=k;R.erase(k);G.audio.play("temper");say("%s is in your %s."%[D[0],DB.iname(it)]);G.player.refresh();G.save())
var ftab:=0
func s_forge()->void:
	var tp:=G.open_to("temper");if not tp and not ftab in[3,4]:ftab=1
	var sl:bool=tp and G.S.get("starless",false);if not sl and ftab==2:ftab=0
	var dv:bool=Ak.open_();if not dv and ftab==3:ftab=0 if tp else 1
	var T_:=[];if tp:T_.append(["Temper",0])
	T_.append(["Tools",1]);if not G.S.rare.is_empty() or all_gear().any(func(i):return i.get("uq","")!=""):T_.append(["Rare parts",4])
	elif ftab==4:ftab=1
	if sl:T_.append(["Starless",2])
	if dv:T_.append(["DEV",3])
	var B:=bench("Forge",T_.map(func(q):return q[0]),maxi(0,T_.find_custom(func(q):return q[1]==ftab)),func(i):ftab=T_[i][1]);var L:Rect2=B[0];var Q:Rect2=B[1]
	if ftab==1:more.tools(L,Q);return
	if ftab==2:more.starless(L,Q);return
	if ftab==3:more.dev(L,Q);return
	if ftab==4:rare_page(L,Q);return
	gear_grid(L,all_gear().filter(func(i):return i.k=="weapon" or DB.SHARE.has(i.k)),"You have nothing the fire could make stronger.")
	if sel.is_empty() or not all_gear().has(sel) or not (sel.k=="weapon" or DB.SHARE.has(sel.k)):u.para(Q.position,"Tempering makes a weapon or a piece of armor stronger, in five steps. Pick one on the left.",Q.size.x,15,DIM);return
	var it:=sel;var y:=head(Q,DB.icon(it),DB.iname(it));var tm:=int(it.get("tm",0));var ch:=[100,80,60,40,20];var step:=5 if it.has("boss") else 2 if it.k=="weapon" else 1;var what:="damage" if it.k=="weapon" else "defense"
	for i in 5:   # five steps, filled as you go
		var q:=Rect2(Q.position.x+i*48,y,44,12);u.C.draw_rect(q,Color(.05,.03,.06));u.C.draw_rect(q.grow(-1),Color("ff9a4a") if i<tm else Color("3a3034"));u.C.draw_rect(q,Color("c8a060") if i<=tm else Color("6a5c50"),false,1.)
	y+=22;var T:=[["Tempered %d of 5 times"%tm,INK,16],["Now: +%d%% %s"%[tm*step,what],Color("ffc890"),16]]
	if tm>=5:T.append(["It cannot get any better.",DIM]);lines(Q,y,T,Q.end.y);return
	var p:int=mini(100,ch[tm]+int(it.get("fail",0)));T.append_array([["Next: +%d%% %s"%[(tm+1)*step,what],GRN,16],["It works %d times in 100."%p if p<100 else "This step always works.",INK]]);if p<100:T.append(["If it fails, the materials are gone, but the next try is easier.",DIM,14])
	lines(Q,y,T,Q.end.y-4.-deal_h(Q,{DB.main_mat(it):5}))
	deal(Q,{DB.main_mat(it):5},"Temper it",func():
		if randi()%100<p:it.tm=tm+1;it.fail=0;G.audio.play("temper");say("It holds. +%d%% %s"%[(tm+1)*step,what])
		else:it.fail=int(it.get("fail",0))+(10 if G.has_perk("hammer") else 5);G.audio.play("no");say("It cooled too soon.")
		G.quest.event("temper",it);G.player.refresh();G.save())
func s_ench()->void:
	var T:=["Enchant"];if G.open_to("socket"):T.append("Sockets")
	if not G.S.elems.is_empty():T.append("Elements")
	etab=mini(etab,T.size()-1);var B:=bench("Enchanting table",T,etab,func(i):etab=i);var L:Rect2=B[0];var Q:Rect2=B[1];var x:=Q.position.x
	if T[etab]=="Elements":
		if not el_ in G.S.elems:el_=G.S.elem
		var i:=0
		for e in G.S.elems:
			var E:Array=DB.ELEM[e];var q:=Rect2(L.position+Vector2(0,i*58),Vector2(L.size.x,52));var on:bool=u.btn(q,"",func():el_=e,{"sel":el_==e,"start":el_==e});u.C.draw_circle(q.position+Vector2(27,26),15,Color(Color.html(E[2]),.30));u.C.draw_circle(q.position+Vector2(27,26),10,Color.html(E[2]));u.C.draw_circle(q.position+Vector2(27,26),5,Color.WHITE)
			if on and G.input.pad:el_=e
			u.txt(q.position+Vector2(54,8),E[0],17,GOLD);u.txt(q.position+Vector2(54,28),"On your weapon now" if G.S.elem==e else "Pick it to see what it does",13,GRN if G.S.elem==e else DIM);i+=1
		if el_=="":return
		var E:Array=DB.ELEM[el_];lines(Q,Q.position.y,[[E[0],GOLD,18],[E[1],INK],["Every hit does it a little, and your damage shows how much.",DIM,14],["Your weapon glows in its color.",DIM,14]],Q.end.y-66)
		if G.S.elem==el_:u.txt(Vector2(Q.get_center().x,Q.end.y-22),"This one is on your weapon",15,GRN,1);return
		var c:={} if G.S.elem=="" else {["m","w","h","c"][G.S.elems.find(el_)%4]+str(area_here()):10};var e:=el_;deal(Q,c,"Put it on your weapon",func():G.S.elem=e;G.stat("elem");G.audio.play("element");say("%s is on your weapon."%DB.ELEM[e][0]);G.player.refresh();G.save());return
	if T[etab]=="Sockets":
		gear_grid(L,all_gear().filter(func(i):return DB.sockets(i)>0),"Chest pieces have a socket. From level 21 helmets have one too, and from level 41 legs.")
		if sel.is_empty() or not all_gear().has(sel) or DB.sockets(sel)<1:u.para(Q.position,"Unique enemies drop parts. A part goes into a socket and gives that piece a small power. Pick a piece on the left.",Q.size.x,15,DIM);return
		_sockets(sel,x,head(Q,DB.icon(sel),DB.iname(sel)),Q.size.x,Q.end.y);return
	gear_grid(L,all_gear(),"You have nothing to enchant.")
	if sel.is_empty() or not all_gear().has(sel):u.para(Q.position,"An enchantment gives a piece one small power. Pick a piece on the left.",Q.size.x,15,DIM);return
	var it:=sel;var y:=head(Q,DB.icon(it),DB.iname(it),"Has %s"%DB.ENCH[it.en[0]][0] if it.has("en") else "Not enchanted yet");var rk:=DB.en_rank(it);var all:=DB.ENCH.keys().filter(func(e):return DB.en_fits(e,it))
	if not en_ in all:en_=all[0]
	var KC:={"Damage":Color("ff9a7a"),"Safety":Color("8fd0ff"),"Help":Color("a8e08a")};var cw:=(Q.size.x-4.)*.5;var i_:=0
	for e in all:   # names in two rows, a dot for the kind; what it does stands below
		var q:=Rect2(x+(i_%2)*(cw+4.),y+int(i_/2)*22.,cw,20.);if u.btn(q,"",func():en_=e,{"sel":en_==e}) and G.input.pad:en_=e
		u.C.draw_circle(q.position+Vector2(8,10),3.,KC[DB.ENCH[e][5]]);u.txt(q.position+Vector2(15,3),u.hud.clip(DB.ENCH[e][0],cw-18.,13),13,INK);i_+=1
	y+=ceili(all.size()*.5)*22.+2.
	var same:bool=it.has("en") and it.en[0]==en_ and int(it.en[1])==rk;var S_:=[[DB.ENCH[en_][0]+", "+str(DB.ENCH[en_][5]).to_lower(),KC[DB.ENCH[en_][5]],16],["%s: %s."%[DB.ENCH[en_][2],DB.en_txt(en_,rk)],INK]];if en_=="quick" and G.S.elem=="":S_.append(["Your weapon has no element yet.",RED,14])
	if en_=="study" and G.lv()>=50:S_.append(["You are at level 50, so it does nothing for this class.",RED,14])
	if true:pass;if same:S_.append(["This piece has it already.",GRN])
	elif it.has("en"):S_.append(["It takes the place of %s."%DB.ENCH[it.en[0]][0],DIM,14])
	lines(Q,y+4,S_,Q.end.y-4.-deal_h(Q,{"sparks":5,DB.main_mat(it):5}));var k_:=en_
	deal(Q,{"sparks":5,DB.main_mat(it):5},"Enchant it",func():it.en=[k_,rk];G.audio.play("enchant");say("The light settles in.");G.quest.event("enchant",it);G.player.refresh();G.save(),same)
func _sockets(it:Dictionary,px:float,y:float,w:float,low:float)->void:   ## every part you own at once: names in two rows, and below them what the one you are on does
	var L:=[];for p in DB.PART:if it.get("so","")==DB.PART[p][0] or G.S.parts.has(DB.PART[p][0]):L.append(DB.PART[p])
	if L.is_empty():u.para(Vector2(px,y),"You have no parts. Every unique enemy drops one now and then.",w,15,DIM);return
	var show:Array=[];var cw:=(w-4.)*.5;var rows:=ceili(L.size()*.5);var h:=minf(21.,(low-58.-y)/rows)
	for i in L.size():
		var P:Array=L[i];var inn:bool=it.get("so","")==P[0];var other:="";for q in all_gear():if q!=it and q.get("so","")==P[0]:other=DB.iname(q)
		if u.btn(Rect2(px+(i%2)*(cw+4.),y+int(i/2)*h,cw,h-2.),P[1],func():
			if it.get("so","")!="":G.S.parts.append(it.so);it.so=""
			if not inn:G.S.parts.erase(P[0]);it.so=P[0]
			G.audio.play("equip");G.player.refresh();G.save(),{"off":other!="","left":true,"size":13,"sel":inn}) or show.is_empty() and inn:show=[P,inn,other]
	y=low-54.;u.C.draw_rect(Rect2(px,y-1,w,1),Color("6a4a30"))
	if show.is_empty():u.para(Vector2(px+2,y+4),"Pick a part to put it in. Pick it again to take it out.",w-4,13,DIM);return
	u.txt(Vector2(px+2,y+4),show[0][1]+(", in this socket" if show[1] else ""),14,GOLD);u.para(Vector2(px+2,y+20),show[0][2] if show[2]=="" else "It sits in your %s already."%show[2],w-4,13,INK if show[2]=="" else RED)
func area_here()->int:return maxi(1,int(G.world.j.area)) if G.world else 1
func auto_wear(n:Dictionary)->bool:
	var S:=G.S
	if n.k=="weapon":
		if n.c!=S.cls:return false
		for i in 2:
			var w=S.weapons[i]
			if w==null or int(w.t)==0:
				if w!=null or not G.fighting():S.weapons[i]=n;S.cur=i;return true
		return false
	var k:String=n.k;if k=="ring":k="ring1" if S.wear.get("ring1")==null else "ring2"
	if S.wear.get(k)==null and (n.c==S.cls or n.c=="" or k=="cape"):S.wear[k]=n;return true
	return false
# ---- cart and trade
func s_cart()->void:
	var s:=z();var a:=area_here();var r:=Rect2(s.x*.5-210,s.y*.5-152,420,304);title(r,"The cart of "+DB.TOWNS[a]);G.town_gather();var T=G.S.towns.get(str(a));var y:=r.position.y+56
	if T==null:u.para(Vector2(r.position.x+24,y),"Nobody has loaded this cart yet.",370,16,DIM)
	else:
		var A:=["m","w","h","c"];var N:=A.map(func(k):return G.cart_of(k+str(a)));var all_:=0;for q in N:all_+=q
		u.para(Vector2(r.position.x+24,y),"The people of %s bring in 10 metal and 10 wood every seven and a half minutes, and 5 hide and 5 cloth, also while you are away. The cart holds %d of each."%[DB.TOWNS[a],G.CART],372,15,DIM);y+=66
		for i in 4:
			var k:String=A[i]+str(a);u.fit(DB.micon(k),Rect2(r.position.x+30,y,32,27));u.txt(Vector2(r.position.x+72,y+6),"%d %s"%[N[i],DB.mname(k)],17);u.C.draw_rect(Rect2(r.position.x+220,y+10,160,8),Color(.05,.03,.06));u.C.draw_rect(Rect2(r.position.x+221,y+11,158.*minf(1.,N[i]/float(G.CART)),6),GOLD);y+=31
		u.btn(Rect2(r.position.x+24,r.end.y-42,150,26),"Take it all",func():
			if all_>0:
				for i in 4:if N[i]>0:G.give(A[i]+str(a),N[i],null,true)
				T.n=float(T.n)-N[0];T.s=float(T.get("s",0.))-N[2];G.stat("cart");G.audio.play("find");Fill.cart_(a);G.save(),{"off":all_<=0,"size":16,"main":"Take it all","start":true})
	close_btn(r)
var tr_a:="";var tr_b:=""
var tr_n:=10
func s_trade()->void:
	var a:=area_here();var good:bool=G.S.side=="collectors" and G.S.flags.has("side3");var gv:=3 if good else 2;var gt:=2 if good else 1;var B:=bench("Trading in "+DB.TOWNS[a],[],0,func(_i):pass);var L:Rect2=B[0];var Q:Rect2=B[1]
	if not tr_a.ends_with(str(a)):tr_a="m"+str(a)
	if not tr_b.ends_with(str(a)):tr_b="w"+str(a)
	var wd:=93.*minf(1.,(L.size.x-122.)/368.) if L.size.x>=460. else 93.;if L.size.x>=460.:figure(Rect2(L.end.x-116,L.position.y+64,116,150),G.S.cls)
	for q in 2:
		var y:=L.position.y+q*150.;u.txt(Vector2(L.position.x+2,y),["You give","You get"][q],18,GOLD);var i:=0
		for k in"mhcw":
			var m:String=k+str(a);var r:=Rect2(L.position.x+i*wd,y+26,wd-5.,96);var on:=(tr_a if q==0 else tr_b)==m
			u.btn(r,"",func():
				if q==0:
					if tr_b==m:tr_b=tr_a
					tr_a=m
				else:
					if tr_a==m:tr_a=tr_b
					tr_b=m,{"sel":on,"start":q==0 and i==0})
			u.fit(DB.micon(m),Rect2(r.position+Vector2((wd-65.)*.5,6),Vector2(60,46)));u.txt(Vector2(r.get_center().x,r.position.y+56),u.hud.clip(DB.mname(m),wd-9.,13),13,INK if on else DIM,1);u.txt(Vector2(r.get_center().x,r.position.y+74),"you have %d"%int(G.S.mats[m]),12,DIM,1);i+=1
	var have_:=int(G.S.mats[tr_a]);var most:=int(have_/gv);tr_n=clampi(tr_n,1,maxi(1,most));var x:=Q.position.x;var c:=Q.get_center().x
	u.fit(DB.micon(tr_a),Rect2(x+8,Q.position.y+4,84,64));u.fit(DB.micon(tr_b),Rect2(Q.end.x-92,Q.position.y+4,84,64));u._arrow(Vector2(c,Q.position.y+36),0.,1.6)
	u.txt(Vector2(x+50,Q.position.y+72),"-%d"%(tr_n*gv),18,RED,1);u.txt(Vector2(Q.end.x-50,Q.position.y+72),"+%d"%(tr_n*gt),18,GRN,1)
	u.para(Vector2(x,Q.position.y+104),"%d %s for %d %s."%[tr_n*gv,DB.mname(tr_a),tr_n*gt,DB.mname(tr_b)],Q.size.x,17,INK);var y2:=Q.position.y+156
	var add:=func(d:int):tr_n=clampi(tr_n+d,1,maxi(1,most))
	for q in[[-10,0],[-1,1],[1,2],[10,3]]:u.btn(Rect2(x+q[1]*47,y2,43,26),"%+d"%q[0],add.bind(q[0]),{"off":most<1})
	u.btn(Rect2(x+188,y2,Q.size.x-188,26),"All",add.bind(99999),{"off":most<1});u.para(Vector2(x,y2+36),"There is no money here. %s of one for %s of another."%(["Three","two"] if good else ["Two","one"]),Q.size.x,14,DIM)
	u.btn(Rect2(x,Q.end.y-27,Q.size.x,27),"Trade" if most>0 else "You do not have enough",func():var n:=tr_n;G.S.mats[tr_a]-=n*gv;G.give(tr_b,n*gt,null,true);G.audio.play("find");say("%d %s, thank you."%[n*gt,DB.mname(tr_b)]);G.save(),{"off":most<1,"size":17,"main":"Trade"})
# ---- notice board
func s_board()->void:
	var s:=z();var a:=area_here();var r:=Rect2(s.x*.5-290,s.y*.5-172,580,344);title(r,"Notice board");var y:=r.position.y+50
	for j in G.quest.board_jobs(a):
		var act=null;for q in G.S.jobs:if q.id==j.id:act=q
		u.inset(Rect2(r.position.x+20,y,540,74));u.txt(Vector2(r.position.x+30,y+6),j.title,17,GOLD);u.para(Vector2(r.position.x+30,y+26),j.text,346,14,DIM)
		var done:bool=act!=null and ((act.k=="hunt" and int(act.n)>=5) or act.get("ok",false))
		var gy:=y+(33. if j.give.size()>1 else 41.);for k in j.give:u.fit(DB.micon(k),Rect2(r.end.x-160,gy,24,18));u.txt(Vector2(r.end.x-132,gy+1),"%d %s"%[int(j.give[k])+(5 if G.has_perk("regular") else 0),DB.mname(k)],15);gy+=19
		u.btn(Rect2(r.end.x-160,y+6,130,24),"Hand in" if done else "On it" if act else "Take it",func():
			if done:G.quest.job_done(act)
			elif act==null:G.quest.job_take(j),{"off":act!=null and not done});y+=80
	close_btn(r)
# ---- mirror: looks, class, perks
var mir:=0
func s_mirror()->void:
	var s:=z();var r:=Rect2(s.x*.5-320,s.y*.5-190,640,380);title(r,"The mirror");var x:=r.position.x+20
	for i in 3:u.btn(Rect2(x+i*110,r.position.y+46,106,22),["Your look","Your class","Perks"][i],func():mir=i;nlook=G.S.look.duplicate(),{"sel":mir==i})
	tabs(3,mir,func(i):mir=i;nlook=G.S.look.duplicate())
	if mir==0:
		if not nlook.has("skin"):nlook=G.S.look.duplicate()
		var y:=r.position.y+80;for L in look_lists():opts_row(r,L[0],L[1],L[2],y);y+=30
		var l:=look_now().duplicate();l.merge(nlook,true);doll_draw(Rect2(r.position.x+362,r.position.y+66,210,236),l);turn_row(Vector2(r.position.x+464,r.position.y+298))
		u.btn(Rect2(x+84,y+8,174,26),"Keep this look",func():G.S.look=nlook.duplicate();G.player.refresh();G.audio.play("equip");G.save(),{"off":nlook==G.S.look,"main":"Keep this look"})
	elif mir==1:
		for i in 3:
			var c:String=DB.CLASS[i];var q:=Rect2(x+i*202,r.position.y+82,194,210);u.inset(q,Color(.07,.05,.07,.85),GOLD if G.S.cls==c else Color("6a4a30"));u.fit("res://art/ui/bags/bag-%s-%s.png"%[c,"open" if G.S.cls==c else "closed"],Rect2(q.position+Vector2(30,10),Vector2(134,104)));u.txt(Vector2(q.get_center().x,q.position.y+118),DB.CNAME[c],20,GOLD,1);u.txt(Vector2(q.get_center().x,q.position.y+140),"Level %d, skill %d"%[G.lv(c),G.skill(c)],16,INK,1);u.btn(Rect2(q.position+Vector2(27,174),Vector2(140,24)),"This is you" if G.S.cls==c else "Become this",func():G.game.switch_class(c),{"off":G.S.cls==c})
		u.para(Vector2(x,r.position.y+302),"Each class has its own level, perks and gear. Your story, towns and materials stay the same. A class that's behind your best one learns three times as fast.",590,15,DIM)
	else:perk_table(Rect2(r.position.x,r.position.y+76,r.size.x,r.size.y-76))
	close_btn(r)
# ---- perks: one of four at every fifth level, free to change whenever you are not in a fight
func s_perks()->void:var r:=paged();title(r,"Your perks");perk_table(Rect2(r.position.x,r.position.y+48,r.size.x,r.size.y-48),28.);close_btn(r)
func perk_table(r:Rect2,step:=23.)->void:
	var P:Dictionary=G.S.perks[G.S.cls];var no:=G.fighting();var y:=r.position.y;var x:=r.position.x+18;var w:=(r.size.x-68.)/4.;var tip:=[]
	for i in 4:u.txt(Vector2(x+34+i*w,y),["Fight","Guard","Thief","Trick"][i],15,DIM)
	y+=17
	for row in DB.PERK:
		var L:int=row[0];u.txt(Vector2(x+4,y+step*.5-7.),str(L),15,GOLD if G.lv()>=L else DIM)
		for i in 4:
			var p:Array=row[i+1];if u.btn(Rect2(x+30+i*w,y,w-4,step-3.),p[1],func():P[str(L)]=p[0];G.audio.play("equip");G.player.refresh();G.save(),{"sel":P.get(str(L),"")==p[0],"off":G.lv()<L or no,"size":14}):tip=[p,L]
		y+=step
	y+=5
	if no:u.txt(Vector2(x+4,y),"You cannot change perks in the middle of a fight.",15,RED)
	elif tip.is_empty():u.txt(Vector2(x+4,y),"Pick one in each row. You can change them whenever you are not in a fight.",14,DIM)
	else:u.txt(Vector2(x+4,y),tip[0][1],16,GOLD);u.para(Vector2(x+4,y+18),tip[0][2]+"."+(" Opens at level %d."%tip[1] if G.lv()<tip[1] else ""),r.size.x-130,14)
# ---- better house
const HOUSE:=[["A work table","Your own bench for everything you make, at home."],["A bigger closet","Room for 20 more pieces, next to the mirror."],["Lamps that never go out","Threadwell's lamps. They are only there because they are pretty."],["A garden for lost wisps","Gives two sparks every day."],["A trophy wall","Something from every boss you beat."],["A window to the stars","The best view in Starbrook, straight up."]]
const PAINT:={"blue":["1a2446","2a3f78","3f63ac","6b94d6","a6c8f2"],"red":["3a1018","6a1c24","a02c30","cc4c42","ee8a6c"],"green":["12301f","1e4c30","337048","569c62","94cc8c"],"purple":["26163e","42286a","644098","9068c4","c4a0ea"],"gold":["4a2a10","7a4a18","b07a24","dcab3c","f8dc84"],"black":["12121a","22222e","363646","565668","86869a"],"white":["5a5a70","8a8a9c","b6b6c2","dcdce2","fafaf6"],"pink":["4a1a34","7a2e54","b04e7c","dc80a6","f8b8d0"],"teal":["0e2e34","164c54","247478","46a4a0","8cd8cc"]}
static func house_look()->Dictionary:return {"roof":"blue","door":"red","banner":"gold"}.merged(G.S.get("home",{}),true)
static func house_mat()->ShaderMaterial:
	var h:=house_look();var m:=Bank.material(Bank.palette({"roofG":PAINT[h.roof],"clothD":PAINT[h.door],"bannerR":PAINT[h.banner]}));m.set_shader_parameter("see",1.);m.next_pass.set_shader_parameter("see",1.);return m
var hv:SubViewport;var hm:MeshInstance3D;var hk:="";var house_tab:=0
func house_draw(r:Rect2)->void:   ## a picture of the house in its colors
	if hv==null:
		hv=SubViewport.new();hv.own_world_3d=true;hv.transparent_bg=true;hv.size=Vector2i(480,500);hv.msaa_3d=Viewport.MSAA_4X;u.add_child(hv);var c:=Camera3D.new();c.projection=Camera3D.PROJECTION_ORTHOGONAL;hv.add_child(c);c.rotation.x=-Stage.PITCH;c.near=.1;c.far=90.;var s:=DirectionalLight3D.new();s.look_at_from_position(Vector3(-.5,.8,.7),Vector3.ZERO);hv.add_child(s)
		hm=MeshInstance3D.new();hm.mesh=Bank.mesh([["prop/myhouse","a"]],false);hm.scale=Vector3.ONE*Bank.U;hv.add_child(hm)
	var bb:=hm.mesh.get_aabb();var c3:=hv.get_camera_3d();c3.size=bb.size.length()*Bank.U*.80;hm.position=Vector3(0,0,G.stage.focus.z);c3.position=hm.position+bb.get_center()*Bank.U+c3.basis.z*30.;hm.rotation.y=.35*sin(u.t*.5)
	if hk!=str(house_look()):hk=str(house_look());hm.material_override=house_mat()
	hv.render_target_update_mode=SubViewport.UPDATE_ONCE;u.C.draw_texture_rect(hv.get_texture(),Rect2(r.position+Vector2(0,(r.size.y-r.size.x*500./480.)*.5),Vector2(r.size.x,r.size.x*500./480.)),false)
func s_house()->void:
	var s:=z();var r:=Rect2(s.x*.5-260,s.y*.5-195,520,390);title(r,"%s's house"%G.S.name);var y:=r.position.y+72
	for i in 2:u.btn(Rect2(r.position.x+18+i*114,r.position.y+44,110,22),["Rooms","Colors"][i],func():house_tab=i,{"sel":house_tab==i})
	tabs(2,house_tab,func(i):house_tab=i)
	if house_tab==1:
		u.inset(Rect2(r.position.x+262,y,240,270));house_draw(Rect2(r.position.x+264,y+2,236,266));var H:=house_look()
		for q in[["roof","Roof"],["door","Door"],["banner","Banner"]]:
			u.txt(Vector2(r.position.x+20,y+2),q[1]+", "+H[q[0]],16,GOLD);y+=22;var i:=0
			for k in PAINT:
				var b:=Rect2(r.position.x+20+(i%6)*38,y+int(i/6)*28,32,24);u.C.draw_rect(b,Color.html(PAINT[k][2]));u.C.draw_rect(Rect2(b.position,Vector2(32,7)),Color.html(PAINT[k][3]));u.C.draw_rect(b,GOLD if H[q[0]]==k else Color(.05,.03,.06),false,2.)
				u.btn(b,"",func():H[q[0]]=k;G.S["home"]=H;G.stat("paint");G.audio.play("equip");G.save(),{"bare":true,"start":i==0});i+=1
			y+=68
		u.para(Vector2(r.position.x+20,r.end.y-42),"The house with the round tower and the gold star is yours.",370,14,DIM);close_btn(r);return
	for a in range(1,7):
		var on:bool=G.S.house.has(str(a));var c:={"w"+str(a):50,"m"+str(a):50};u.inset(Rect2(r.position.x+18,y,484,44));u.txt(Vector2(r.position.x+28,y+6),HOUSE[a-1][0],16,GOLD if on else INK);u.txt(Vector2(r.position.x+28,y+24),HOUSE[a-1][1],13,DIM)
		if on:u.txt(Vector2(r.end.x-70,y+14),"Built",16,GRN,1)
		else:
			cost_row(Vector2(r.end.x-240,y+1),c,228.);u.btn(Rect2(r.end.x-104,y+20,76,20),"Build",func():pay(c);G.S.house[str(a)]=true;G.audio.play("craft");G.save();u.shut();G.go("in_home","trophy"),{"off":not have(c)})
		y+=48
	close_btn(r)
# ---- map
const PIN:={"starbrook":[1,0],"bellridge":[2,0],"threadwell":[3,0],"dimwick":[4,0],"afterglow":[5,0],"longshot":[6,0]}
# a painted map in a frame: the wheel or the buttons zoom, the mouse or the right stick moves it
var mv:={"k":"","z":1.,"c":Vector2.ZERO};var mgrab:=false;var mlast:=Vector2.ZERO
const ZOOM:=[1.,1.7,2.8,4.5]
func mapview(q:Rect2,tex:Texture2D,size:Vector2,fit_:Vector2,key:String,me:Vector2)->Callable:   ## gives back where a point of the map stands on the screen
	if mv.k!=key:mv={"k":key,"z":1.,"c":me};mgrab=false
	var I:=G.input;var dt:float=minf(u.get_process_delta_time(),.05);var k0:=minf(q.size.x/fit_.x,q.size.y/fit_.y);var lim:=func(c:Vector2,k:float)->Vector2:
		var h:=q.size*.5/k;return Vector2(size.x*.5 if h.x*2.>=size.x else clampf(c.x,h.x,size.x-h.x),size.y*.5 if h.y*2.>=size.y else clampf(c.y,h.y,size.y-h.y))
	var zoom_to:=func(z_:float,at:Vector2):
		z_=clampf(z_,1.,ZOOM[-1]);var c:Vector2=lim.call(mv.c,k0*mv.z);var o=(at-q.get_center())/(k0*mv.z)
		if mv.z==1.:c=mv.c if at==q.get_center() else size*.5
		mv.c=c+o-(at-q.get_center())/(k0*z_);mv.z=z_
	u.mapping=true
	if u.wheel!=0.:
		if q.has_point(u.mouse):zoom_to.call(mv.z*pow(1.22,u.wheel),u.mouse)
		u.wheel=0.
	var next:=func(d:int):
		var i:=0;for j in ZOOM.size():if ZOOM[j]<=mv.z+.01:i=j
		zoom_to.call(ZOOM[clampi(i+d,0,ZOOM.size()-1)],q.get_center())
	if I.pad and not I.test:
		var s:=Vector2(Input.get_joy_axis(0,JOY_AXIS_RIGHT_X),Input.get_joy_axis(0,JOY_AXIS_RIGHT_Y));mgrab=false
		if s.length()>.2:mv.c=lim.call(mv.c,k0*mv.z)+s*dt*420./(k0*mv.z)
		if I.hit("zoom"):
			if mv.z>=ZOOM[-1]-.01:mv.z=1.;mv.c=me
			else:next.call(1)
	elif not I.test:
		if not I.held("attack"):mgrab=false
		elif mgrab:mv.c=lim.call(mv.c,k0*mv.z)-(u.mouse-mlast)/(k0*mv.z)
		elif I.hit("attack") and q.has_point(u.mouse) and not u.hot.any(func(h):return h[0].has_point(u.mouse)):mgrab=true
		mlast=u.mouse
	if mv.z==1.:mv.c=me
	var k:float=k0*mv.z;var c:Vector2=lim.call(mv.c,k) if mv.z>1. else size*.5;var h:=q.size*.5/k;var v:=Rect2(c-h,h*2.).intersection(Rect2(Vector2.ZERO,size));var tk:=tex.get_size()/size
	var P:=func(p:Vector2)->Vector2:return q.get_center()+(p-c)*k
	u.C.draw_texture_rect_region(tex,Rect2(P.call(v.position),v.size*k),Rect2(v.position*tk,v.size*tk))
	for i in 2:u.btn(Rect2(q.position.x+6,q.end.y-54+i*25,23,23),["+","-"][i],next.bind([1,-1][i]),{"off":mv.z>=ZOOM[-1]-.01 if i==0 else mv.z<=1.01})
	return P
func tag(q:Rect2,at:Vector2,s:String,size:int,c:Color,al:=1)->void:   ## a name on the map, kept inside the frame
	if not q.has_point(at):return
	var w=u.width(s,size);var x=at.x-(w*.5 if al==1 else w if al==2 else 0.);u.over=true;u.txt(Vector2(clampf(x,q.position.x+4,q.end.x-w-4),clampf(at.y,q.position.y+2,q.end.y-size-2)),s,size,c);u.over=false
func s_map()->void:
	var r:=paged()
	var nt:=4 if G.dev() else 2
	if map_tab>=nt:map_tab=0
	u.panel(r);u.txt(Vector2(r.get_center().x+(0 if nt==2 else 90),r.position.y+16),[G.world.j.name,"The land","Every place","Every boss"][map_tab],24,GOLD,1)
	subtabs(r,["Here","The land","Anywhere","Bosses"].slice(0,nt),map_tab,func(i):map_tab=i)
	parts(nt,map_tab,"Here, the land",func(i):map_tab=i)
	if map_tab==2:_anywhere(r);return
	if map_tab==3:_bosses(r);return
	var q:=Rect2(r.position.x+18,r.position.y+45,r.size.x-36-162,r.size.y-62);u.inset(q,Color("241a26"));q=q.grow(-2)
	if map_tab==0:_here(q)
	else:_land(q)
	var x:=q.end.x+14;var y:=q.position.y;if G.can_home():u.btn(Rect2(x,y,150,24),"Go home" if G.map_id!="in_home" else "Back to where you were",func():u.shut();G.go_home(),{"size":15 if G.map_id!="in_home" else 13,"off":G.map_id=="in_home" and G.S.get("back",{}).is_empty()});y+=31
	u.txt(Vector2(x,y),"Travel to",17,GOLD);y+=22;var no_:=G.travel_no();var can:=no_==""
	for a in range(1,7):
		var on:bool=G.S.towns.has(str(a));u.btn(Rect2(x,y,150,22),DB.TOWNS[a] if on else "?",func():u.shut();G.travel(DB.TOWN_MAP[a],"plaza",Vector3.INF,true),{"off":not on or not can or G.map_id==DB.TOWN_MAP[a],"start":a==1});y+=24
	if not can:var h_=u.pheight(no_,150,14);u.para(Vector2(x,y+2),no_,150,14,Color("ffb090"));y+=h_+4
	elif G.S.towns.size()>0:u.para(Vector2(x,y+2),"Any time you are not in a fight or a dungeon.",150,13,DIM);y+=32
	y+=4;G.town_gather()
	for a in G.S.towns:u.txt(Vector2(x,y),"%s cart: %d"%[DB.TOWNS[int(a)],G.cart_most(a)],13,DIM);y+=13
	var T:Array=G.quest.taken();var act:String=G.quest.active()
	if T.size()>1:
		y+=6;u.txt(Vector2(x,y),"Follow",17,GOLD);u.hud.cap(Vector2(x+138,y+8),"quest");y+=20
		for t in T.slice(0,int((r.end.y-46-y)/20)):u.btn(Rect2(x,y,150,18),u.hud.clip(t.t,140,13),func():
			if G.quest.follow(t.id) and G.changing:u.shut(),{"sel":t.id==act,"size":13});y+=20
	close_btn(r)
func _here(q:Rect2)->void:
	var W=G.world;var m:Texture2D=W.mini;var size:=Vector2(W.gw,W.gh*World.MZ);var in_:=func(p:Vector3)->Vector2:return Vector2(p.x,p.z*World.MZ)+size*.5
	var V:=mapview(q,m,size,Vector2(W.j.w,W.j.h*World.MZ)+Vector2(4,4),G.map_id,in_.call(G.player.position));var P:=func(p:Vector3)->Vector2:return V.call(in_.call(p))
	if W.spots.has("door_home") and G.home_open():
		var a:Vector2=P.call(W.spot("door_home")-Vector3(0,0,3.));if q.grow(-10).has_point(a):u.hud.house(a,1.5)
		tag(q,a+Vector2(0,13),"Your house",15,GOLD)
	for e in W.j.exits:
		if not e.has("spawn"):
			var a:Vector2=P.call(Vector3(e.x,0,e.z));if q.has_point(a):u.hud.dot(a,3.4,INK)
			tag(q,a+Vector2(0,-19 if e.dz>=0 else 6),place(e.to),16,INK)
	for g in u.hud.gathers():
		var a:Vector2=P.call(g[0]);if q.grow(-6).has_point(a):u.hud.gather_mark(a,g[1],g[2],1.15)
	if W.j.kind=="town":
		var cn:="Cart, %d"%G.cart_most(str(area_here())) if G.S.towns.has(str(area_here())) else "Cart";var d=8.+4.*mv.z
		for n in[["work","Work table",0,-1.],["board","Notice board",0,.4],["cart",cn,0,-1.],["fire","Fire",0,.3],["forge","Forge",0,.4],["ench","Enchanting table",0,-1.3]]:
			var p=W.spot(n[0]) if W.spots.has(n[0]) else null
			if p!=null and (mv.z>1.5 or n[0] in["cart","fire"]) and (n[0]!="ench" or G.open_to("ench")):tag(q,P.call(p)+Vector2(0,-9.-d if n[3]<0. else d*n[3]),n[1],14,Color("ffe9b0"))
	for j in G.S.jobs:
		if j.get("map","")==G.map_id and j.has("p") and not j.get("ok",false):
			var a:Vector2=P.call(Vector3(j.p[0],0,j.p[1]));if q.has_point(a):u.hud.dot(a,3.4,GOLD)
			tag(q,a+Vector2(0,6),"Parcel" if j.k=="carry" else "Lost thing",14,GOLD)
	var gv:Vector3=u.hud.grave_at()
	if gv!=Vector3.INF:
		var a:Vector2=P.call(gv);if q.has_point(a):u._arrow(a-Vector2(0,10+sin(u.t*4.+1.)*2.),PI*.5,1.,u.hud.ICE)
		if G.S.graves.any(func(g):return g.map==G.map_id):tag(q,a+Vector2(0,5),"Your gravestone",14,u.hud.ICE)
	var mk:Vector3=G.quest.marker();if mk!=Vector3.INF:_mark(q,P.call(mk))
	var y_:Vector2=P.call(G.player.position);if q.has_point(y_):u.C.draw_circle(y_,9.,Color(.05,.03,.06,.55));u._arrow(y_,-G.player.yaw+PI*.5,1.1,Color.WHITE)
func _mark(q:Rect2,a:Vector2)->void:   ## where the quest goes on: an arrow over it, or at the edge of the frame
	var i:=q.grow(-14)
	if q.has_point(a):u._arrow(a-Vector2(0,10+sin(u.t*4.)*2.),PI*.5,1.2)
	else:var b:=Vector2(clampf(a.x,i.position.x,i.end.x),clampf(a.y,i.position.y,i.end.y));u._arrow(b,(a-b).angle(),1.2)
func on_land(m:="")->Vector2:   ## where you are on the big map, or where another place is
	if m=="":m=G.map_id
	var a:int=int(G.quest.graph[m].area) if G.quest.graph.has(m) else area_here();var t:Array=Land.PIN["qrlghp"[a-1]+"1"];var o:=Vector2(t[3],t[4])
	if not G.quest.graph.has(m) or G.quest.graph[m].kind in["inside","town"]:return o
	for c in G.quest.list:
		if Land.PIN.has(c.id):
			for st in c.steps:if str(st.get("map",""))==m:o=Vector2(Land.PIN[c.id][3],Land.PIN[c.id][4]);if not G.quest.is_done(c.id):return o
	return o
var land:LandMap   ## the page "The land", in landmap.gd
func _land(q:Rect2)->void:
	if land==null:land=LandMap.new();land.sc=self;land.u=u
	land.draw(q)
func _anywhere(r:Rect2)->void:   ## dev mode: a button for every map of the game
	var g:Dictionary=G.quest.graph;var w:=(r.size.x-36)/6.;var kinds:=["town","wild","dungeon"]
	for a in range(1,7):
		var x:=r.position.x+18+(a-1)*w;var y:=r.position.y+50;u.txt(Vector2(x+2,y),DB.AREAS[a],15,GOLD);y+=22;var L:=[]
		for k in kinds:
			for m in g:
				if int(g[m].area)==a and g[m].kind==k:L.append(m)
		if a==1:L.append("in_home")
		for m in L:
			u.btn(Rect2(x,y,w-6,26),u.hud.clip(g[m].name,w-12,13),func():u.shut();G.go(m,"plaza" if g[m].kind=="town" else ""),{"off":G.map_id==m,"size":13});y+=30
	u.txt(Vector2(r.position.x+20,r.end.y-32),"A quest starts when you come to the place where it plays.",13,DIM);close_btn(r)
var harder:=false
func _bosses(r:Rect2)->void:   ## dev mode: every boss, as often as you like
	var w:=(r.size.x-36)/6.;var N:Object=G.quest.night2
	for a in range(1,7):
		var x:=r.position.x+18+(a-1)*w;var y:=r.position.y+50;u.txt(Vector2(x+2,y),DB.AREAS[a],15,GOLD);y+=24;var L:=[]
		for m in N.MINI:if N.MINI[m][0]==a:L.append([N.MINI[m][2],m])
		L.append([N.LAIR[a],"d%d"%a])
		for q in L:
			var b:=Rect2(x,y,w-6,62);var pr:float=u.pheight(DB.foe[q[0]].n,w-14,14);u.btn(b,"",func():u.shut();N.arena(q[0],q[1],harder));u.para(Vector2(x+4,y+31-pr*.5),DB.foe[q[0]].n,w-14,14,INK,-1,1);y+=68
	u.btn(Rect2(r.position.x+20,r.end.y-74,22,22),"x" if harder else "",func():harder=not harder);u.txt(Vector2(r.position.x+50,r.end.y-70),"The harder ones from the starless night",16)
	u.txt(Vector2(r.position.x+20,r.end.y-38),"A boss comes back a few seconds after you beat it. You can leave at any time.",13,DIM);close_btn(r)
func place(id:String)->String:
	if not names.has(id):names[id]=JSON.parse_string(FileAccess.get_file_as_string("res://data/maps/%s.json"%id)).name
	return names[id]
var names:={}
# ---- menu, options, help
func s_menu()->void:
	var s:=z();var L:=[["Continue",u.shut],["Go home",func():u.shut();G.go_home()],["Bag",u.open.bind("bag")],["Map",u.open.bind("map")],["Quests",func():qtab=mini(qtab,1);u.open("quests")],["Moves and perks",u.open.bind("moves")],["Achievements",func():qtab=2;u.open("quests")],["Settings",func():back_to="menu";u.open("options")],["Help",func():back_to="menu";u.open("help")],["Save and leave",func():G.game.to_title()]]
	if not G.can_home() or G.map_id=="in_home":L.remove_at(1)
	var on:=G.dev();var h:=66.+L.size()*30.+(98. if on else 58.);var r:=Rect2(s.x*.5-130,s.y*.5-h*.5,260,h);title(r,"Paused");var y:=r.position.y+50
	for q in L:u.btn(Rect2(r.position.x+35,y,190,27),q[0],q[1],{"size":17});y+=30
	u.C.draw_rect(Rect2(r.position.x+35,y+3,190,1),Color("6a4a30"));y+=11
	u.btn(Rect2(r.position.x+35,y,22,22),"x" if on else "",func():
		if on:u.shut();G.dev_off()
		else:G.dev_on();u.toasts.clear();u.toast("Dev mode is on. Your real game waits until you turn it off."));u.txt(Vector2(r.position.x+66,y+4),"Dev mode",17,GOLD if on else INK);y+=25
	if on:u.btn(Rect2(r.position.x+35,y+2,93,25),"Go anywhere",func():map_tab=2;u.open("map"),{"size":14});u.btn(Rect2(r.position.x+132,y+2,93,25),"Fight a boss",func():map_tab=3;u.open("map"),{"size":14});y+=32
	u.txt(Vector2(r.get_center().x,y),"Best stats and gear, every place open" if not on else "Turn it off to get your real game back",12,DIM,1)
# ---- every move of your class, with what opens it
func s_moves()->void:
	var r:=paged();title(r,"Your moves");var x:=r.position.x+22;var y:=r.position.y+52;var cw:=(r.size.x-44.-8.)*.5;var c:String=G.S.cls;var k:=G.skill(c)
	var L:Array=u.hud.moves().filter(func(m):return m.a!="special" and m.n!="Swap");var W:=G.weapon()
	for i in L.size():
		var m:Dictionary=L[i];var q:=Rect2(x+(i%2)*(cw+8.),y+int(i/2)*62,cw,56);var shut:bool=m.get("lock","")!="";u.inset(q);u.fit(m.icon,Rect2(q.position+Vector2(6,8),Vector2(40,40)),Color(.35,.33,.4) if shut else Color.WHITE,1.2)
		if shut:u.hud.lock(q.position+Vector2(26,26),1.2)
		u.txt(q.position+Vector2(54,5),m.n,16,GOLD if not shut else DIM);u.hud.cap(Vector2(q.end.x-24-(14. if u.width(G.input.name(m.a),13)>24 else 0.),q.position.y+13),m.a,not shut);u.para(q.position+Vector2(54,22),m.d,cw-62.,13,INK if not shut else DIM)
	y+=134;var n:int=G.S.kills[c];var goal:int=[10,30,60,100,100][k-1]
	u.txt(Vector2(x,y),"Special moves",18,GOLD);u.hud.cap(Vector2(x+132,y+9),"special");u.txt(Vector2(r.end.x-22,y+2),"%s skill %d"%[DB.CNAME[c],k]+("" if k>=5 else ". Beat %d more enemies for skill %d"%[maxi(0,goal-n),k+1]),14,INK,2);y+=24
	var S_:=DB.WEAPON.keys().filter(func(w):return DB.WEAPON[w].c==c);var i:=0
	for w in S_+["boss"]:
		var B:Array=DB.BOSSW[c];var D:Dictionary=DB.WEAPON[w] if w!="boss" else {"n":B[1],"sp":B[2],"spd":B[3],"sk":0};var shut:bool=k<int(D.sk);var why:="Skill %d"%D.sk
		if w=="boss" and not G.S.flags.has("bw_"+c) and not G.dev():shut=true;why="Beat the last boss"
		var now:bool=(W.w==w and not W.has("boss")) or (w=="boss" and W.has("boss"));var tr:=clampi(maxi(1,G.tier()),1,6);var q:=Rect2(x+(i%2)*(cw+8.),y+int(i/2)*56,cw,51)
		u.inset(q,Color(.07,.05,.07,.85),GOLD if now else Color("6a4a30"));u.fit(DB.icon({"k":"weapon","w":w if w!="boss" else B[0],"t":tr,"c":c}),Rect2(q.position+Vector2(6,5),Vector2(38,38)),Color(.35,.33,.4) if shut else Color.WHITE,1.2)
		if shut:u.hud.lock(q.position+Vector2(25,22),1.1)
		u.txt(q.position+Vector2(52,4),D.sp,15,GOLD if not shut else DIM);u.txt(Vector2(q.end.x-8,q.position.y+5),why if shut else D.n,13,RED if shut else DIM,2);u.para(q.position+Vector2(52,20),D.spd,cw-60.,13,INK if not shut else DIM);i+=1
	u.btn(Rect2(r.end.x-92,r.end.y-38,72,22),"Close",u.shut,{"start":true})
func toggle(p:Vector2,k:String,label:String,def:bool,note:="")->void:
	var o:Dictionary=G.game.opt;var on:bool=o.get(k,def);var f:=func(_d:=1):o[k]=not on;G.game.apply()
	u.btn(Rect2(p,Vector2(22,20)),"x" if on else "",f);u.txt(p+Vector2(30,3),label,16);if note!="":u.txt(p+Vector2(30,19),note,13,DIM)
func slider(p:Vector2,k:String,label:String,def:float,st:=.1)->void:
	var o:Dictionary=G.game.opt;var v:float=o.get(k,def);u.txt(p+Vector2(0,3),label,16);var f:=func(d:int):o[k]=clampf(v+st*d,0,1);G.game.apply()
	u.btn(Rect2(p+Vector2(96,0),Vector2(156,20)),"",f.bind(1),{"bare":true,"adj":f});u.btn(Rect2(p+Vector2(96,0),Vector2(22,20)),"-",f.bind(-1),{"skip":true});u.C.draw_rect(Rect2(p+Vector2(124,6),Vector2(100,8)),Color(.05,.03,.06));u.C.draw_rect(Rect2(p+Vector2(125,7),Vector2(98*v,6)),GOLD);u.btn(Rect2(p+Vector2(230,0),Vector2(22,20)),"+",f.bind(1),{"skip":true})
func s_options()->void:
	var s:=z();var r:=Rect2(s.x*.5-300,s.y*.5-212,600,424);title(r,"Settings");var x:=r.position.x+24;var y:=r.position.y+54
	slider(Vector2(x,y),"music","Music",.6);slider(Vector2(x,y+28),"sound","Sounds",.8);toggle(Vector2(x,y+64),"full","Full screen",true);toggle(Vector2(x,y+96),"arrow","Arrow to the next place",true);toggle(Vector2(x,y+128),"assist","Shots bend to the closest enemy",true);toggle(Vector2(x,y+160),"numbers","Damage numbers",true);toggle(Vector2(x,y+192),"bars","Bars over enemies",true);toggle(Vector2(x,y+224),"hide_helm","Hide your helmet",false);toggle(Vector2(x,y+256),"pixels","The old look, with big pixels",false)
	var O:Dictionary=G.game.opt;var gx:=clampi(int(O.get("gfx",2)),0,2);u.txt(Vector2(x,y+285),"Graphics",16);u.btn(Rect2(x+96,y+282,156,22),["Low, the fastest","Medium","High"][gx],func():O["gfx"]=(gx+2)%3;G.game.apply())
	var fp:=clampi(int(O.get("fps",0)),0,4);u.txt(Vector2(x,y+309),"Frames",16);u.btn(Rect2(x+96,y+306,156,22),["As many as fit","30 a second","60 a second","120 a second","240 a second"][fp],func():O["fps"]=(fp+1)%5;G.game.apply())
	var aa:=clampi(int(O.get("aa",1)),0,2);u.txt(Vector2(x,y+333),"Anti-aliasing",15);u.btn(Rect2(x+96,y+330,156,22),["Off","Normal","Best, needs a fast card"][aa],func():O["aa"]=(aa+1)%3;G.game.apply(),{"off":bool(O.get("pixels",false))})
	x+=300;u.txt(Vector2(x,y),"Help",18,GOLD);toggle(Vector2(x,y+28),"slowwarn","Big moves are slower",false,"Warnings last 40% longer");toggle(Vector2(x,y+70),"clear","Clearer warning colors",false);toggle(Vector2(x,y+102),"bigtext","Bigger talk text",false);toggle(Vector2(x,y+134),"calm","Shake the screen less",false)
	toggle(Vector2(x,y+166),"keep","Keep your things when you fall",false,"No gravestone, nothing is lost")
	var sp:=clampi(int(O.get("spiders",0)),0,2);u.txt(Vector2(x,y+213),"Spiders look like",16);u.btn(Rect2(x+122,y+210,120,22),["Spiders","Cats","Blobs"][sp],func():O["spiders"]=(sp+1)%3;G.game.apply())
	if G.in_game and Ak.open_():u.btn(Rect2(x,y+242,22,20),"x" if G.S.get("ak",false) else "",Ak.toggle);u.txt(Vector2(x+30,y+245),Ak.nm(),16);if not G.S.get("ak_has",{}).is_empty():u.btn(Rect2(x+122,y+242,120,22),"Change",Ak.next_)
	if G.in_game and Ak.open_() and G.S.get("ak_has",{}).is_empty():u.txt(Vector2(x+30,y+261),"The dev weapon, for every class",13,DIM)
	var wk:=clampi(int(O.get("walk",0)),0,3);u.txt(Vector2(x,y+285),"Walk speed",16);u.btn(Rect2(x+122,y+282,120,22),["Normal","1.5 times","2 times","3 times"][wk],func():O["walk"]=(wk+1)%4;G.game.apply())
	u.btn(Rect2(r.end.x-112,r.end.y-36,92,22),"Back",func():u.open(back_to) if back_to!="" else u.shut())
var htab:=0
func s_help()->void:
	var s:=z();var r:=Rect2(s.x*.5-390,s.y*.5-226,780,452);title(r,"Help");subtabs(r,["Controls","On you","On enemies"],htab,func(i):htab=i);parts(3,htab,"Controls, effects",func(i):htab=i)
	if htab>0:
		more.effects(r,more.FX_YOU if htab==1 else more.FX_FOE,"These words show up over your health bar. Here is what they do to you." if htab==1 else "What your moves and your element do to enemies, and what some of them do to protect themselves.")
		u.btn(Rect2(r.end.x-112,r.end.y-36,92,24),"Back",func():u.open(back_to) if back_to!="" else u.shut());return
	var y:=r.position.y+58;var I:=G.input;u.txt(Vector2(r.position.x+330,y),"Keyboard and mouse",15,DIM);u.txt(Vector2(r.position.x+540,y),"Controller",15,DIM);y+=20
	for q in[["move","Move"],["","Aim",["Mouse","Right stick"]],["attack","Attack"],["block","Block, with a shield"],["dash","Dash, to dodge"],["special","Special move"],["flask","Drink from the flask"],["use","Talk, open, chop, mine"],["bag","Bag"],["map","Map"],["menu","Pause"],["zoom","Closer or farther"],["w1","First weapon, out of a fight"],["w2","Second weapon"],["quest","Follow another quest"]]:
		var n:Array=Pad.NAMES.get(q[0],q[2] if q.size()>2 else ["",""]);u.txt(Vector2(r.position.x+60,y),q[1],16);u.txt(Vector2(r.position.x+330,y),n[0],16,GOLD);u.txt(Vector2(r.position.x+540,y),n[1],16,GOLD);y+=21
	u.btn(Rect2(r.end.x-112,r.end.y-38,92,24),"Back",func():u.open(back_to) if back_to!="" else u.shut())

# ---- the credits, once the story is told
var cr_t:=0.
const CREDITS:=[["Long Live the Thief",40,1],["A tale of stolen light",17,2],["",30,0],["Created by",15,2],["Dale",26,0],["",20,0],["Story, world, classes, creatures and rules",15,2],["from Dale's own design board",18,0],["",20,0],["Written in code, drawn and set to music by",15,2],["Claude",22,0],["",34,0],["With",15,2],["Remy Dee, who counted",18,0],["Corvin Vale, who apologized",18,0],["Wren Vale, who said good night back",18,0],["Nodd, who stayed awake",18,0],["Button, who asked you to keep it down",18,0],["Captain Nullblade, who asked three times",18,0],["Queen Maren, who carried a lamp",18,0],["",16,0],["Carol Brooks of Starbrook",18,0],["Doug Bellows of Bellridge",18,0],["Polly Esther of Threadwell",18,0],["Wick Waxman of Dimwick",18,0],["Phil Ament of Afterglow",18,0],["Seymour Skye of Longshot",18,0],["",16,0],["Himothy, the Last Star",18,0],["and Alden, who held it",20,1],["",34,0],["Made with the Godot Engine",16,2],["",30,0],["Thank you for playing",24,1],["",40,0],["LONG LIVE THE THIEF",32,1]]
func s_credits()->void:
	var s:=z();u.C.draw_rect(Rect2(Vector2.ZERO,s),Color(.02,.02,.05))
	cr_t+=u.get_process_delta_time()*(4. if G.input.held("use") or G.input.held("attack") else 1.);var y:=s.y-cr_t*34.;var P:=[INK,GOLD,DIM]
	for i in 60:   # stars, a few more with every line that goes by
		if i<cr_t*1.4:var p:=Vector2(fmod(i*197.3,s.x),fmod(i*83.7,s.y));u.C.draw_rect(Rect2(p.floor(),Vector2(2,2)),Color(1,.96,.8,.35+.3*sin(cr_t*1.3+i)))
	for l in CREDITS:
		if l[0]!="" and y>-60. and y<s.y+20.:u.txt(Vector2(s.x*.5,y),l[0],l[1],P[l[2]],1)
		y+=l[1]*1.55+4.
	if y<s.y*.45 or (G.in_test and cr_t>1. and not G.game.args.get("test","")=="ui"):cr_t=0.;u.shut()
