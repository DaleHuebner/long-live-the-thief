extends RefCounted
## --test=new --part=... : what play rules and menus came new in 2.2
var T;var a:Dictionary
func ok(what:String,yes:bool)->void:print(("ok   " if yes else "FAIL ")+what)
func f(n:int)->void:   # only the pictures are drawn, that is much faster
	RenderingServer.render_loop_enabled=false
	for i in n:await T.get_tree().process_frame
func shot(n:String)->void:
	if DisplayServer.get_name()=="headless":return
	RenderingServer.render_loop_enabled=true;
	for i in 3:await T.get_tree().process_frame
	await RenderingServer.frame_post_draw;T.snap(n)
func go(t)->void:
	T=t;a=t.a;G.S.towns["1"]={"n":40.,"t":Time.get_unix_time_from_system()}
	for p in str(a.get("part","dodge")).split(","):await call("p_"+p)
	T.get_tree().quit()
func place(m:="south_woods",at:="mid")->void:
	if a.has("pad"):G.input.pad=true
	G.quest.running=true;G.enter(m,at);await f(20)
	for e in G.enemies.duplicate():e.queue_free()
	G.enemies.clear();G.player.warp(G.player.position)
func p_dodge()->void:
	var P:=G.player;var S:=G.S;await place()
	for q in[[[],2],[["b1"],3],[["b1","b2","b3"],4],[["b1","b2","b3","b4","b5"],5]]:
		S.beaten={};for b in q[0]:S.beaten[b]=true
		ok("dodges after %s: %d"%[q[0],G.max_dash()],G.max_dash()==q[1])
		P.revive();ok("  full after a revive",P.dash_n==q[1]);P.dash_cd=0.
		for i in q[1]:P.dash_t=0.;P._dash(Vector3(1 if i%2 else -1,0,0));await f(26)
		ok("  all used up in a row",P.dash_n==0);var t:=0;var at:=[]
		while P.dash_n<q[1] and t<2000:
			var n:=P.dash_n;await f(1);t+=1;if P.dash_n!=n:at.append(t)
		print("  back after frames ",at);P.fight_t=99.;P.dash_n=mini(q[1],2);await shot("dodge-%d"%q[1])
	S.beaten={};G.quest.won("b1",0);await f(60);ok("the banner says so: "+str(G.ui.ban),G.ui.ban[0]!="" and G.max_dash()==3);await shot("dodge-banner")
func p_slip()->void:
	var P:=G.player;var S:=G.S;await place();S.kills.melee=100;S.weapons=[DB.item("weapon","melee",1,"dagger"),null];S.cur=0;P.refresh(true)
	var e:=G.spawn("briar-boar",P.position+Vector3(2.4,0,0));e.maxhp=1e6;e.hp=1e6;e.stun=99.;P.aim=Vector3(1,0,0);await f(5);var d0:float=S.stats.get("dodge",0.);P.hp=P.maxhp
	var info:={"d":300.,"c":"melee","m":1.,"p":0.,"big":false,"src":e,"fx":""};P.spec_cd=0.;P._special();var r:=[];var x0:=P.position.x;var land:=-1
	for i in 60:
		r.append(P.take(info,e.position));if land<0 and absf(P.position.x-x0)>.5:land=i
		await f(1)
	var last:=r.rfind("dodge");print("landed at frame ",land,", safe until ",last," first hit ",r.find("hit"));ok("safe from the first moment",r[0]=="dodge");ok("safe .3 s after landing",last-land>=17 and last-land<=21);ok("no gap",r.find("hit")==last+1);ok("counted once as a dodge",S.stats.get("dodge",0.)-d0==1.)
func p_health()->void:
	var P:=G.player;await place();var bad:=0
	for lv in range(1,51):
		G.S.lv.melee=lv;for t in[1,3,6]:
			G.S.wear.chest=DB.item("chest","melee",t);G.S.wear.chest.en=["heart",1+t/3];P.refresh(true)
			if ceil(P.hp)>int(P.maxhp) or P.maxhp!=floorf(P.maxhp):bad+=1
	ok("health never reads more than its most",bad==0)
func p_bar()->void:
	var P:=G.player;await place();P.fight_t=99.
	for q in[1.,.62,.3]:P.hp=P.maxhp*q;G.ui.lag=q;P.fight_t=0.;await f(70);await shot("bar-%d"%int(q*100))
func menu(n:String,k:="")->void:
	G.ui.open(n);await f(4);if k!="":await shot(k)
func p_tools()->void:
	var S:=G.S;var sc=G.ui.sc;S.towns={};S.tools={"hatchet":0,"pickaxe":0};S.mats.m1=0;S.mats.w1=0;await place()
	var trees:=G.things.filter(func(t):return t.has("need"));ok("trees and rocks: %d"%trees.size(),trees.size()>0);var no:=G.tool_no("hatchet",1);ok("says: "+no,no!="")
	var t=trees[0];G.player.warp(t.pos+Vector3(0,0,1.2));await f(8);t.cb.call();await f(3);ok("does not cut",G.player.job==null);ok("toast there",G.ui.toasts.size()>0 if "toasts" in G.ui else true);await shot("tools-no")
	await place("starbrook","forge");S.flags["tools0"]=true;G.quest.town(1);ok("metal and wood of the first quest: %d, %d"%[S.mats.m1,S.mats.w1],S.mats.m1>=20 and S.mats.w1>=10);await f(30)
	ok("forge is open",G.things.any(func(x):return x.label=="Forge" and x.on.call()));sc.ftab=1;await menu("forge","tools-rusty")
	for k in["hatchet","pickaxe"]:ok("can pay "+k,G.tool_due(k));sc.pay(G.tool_cost(k));G.tool_up(k)
	ok("both level 1, all spent",G.tool_lv("hatchet")==1 and G.tool_lv("pickaxe")==1 and S.mats.m1==0 and S.mats.w1==0);ok("no step beyond the towns",not G.tool_due("hatchet"));ok("area 1 allowed",G.tool_no("hatchet",1)=="");ok("area 2: "+G.tool_no("pickaxe",2),G.tool_no("pickaxe",2)!="")
	await f(4);await shot("tools-new");S.flags["remy_table"]=true;S.q=G.quest.find_q("q6");G.ui.shut();G.quest.town(2);S.mats.m2=4;S.towns["2"].n=30.;await f(10);sc.ftab=1;await menu("forge","tools-short");print(G.quest.hints());G.ui.shut()
	var j:Dictionary=JSON.parse_string(JSON.stringify(S));j.erase("tools");j.towns={"1":{"n":0,"t":0},"3":{"n":0,"t":0},"2":{"n":0,"t":0}};var o:Dictionary=G.fix(j);ok("old saves get their tools: "+str(o.tools),o.tools.hatchet==3 and o.tools.pickaxe==3 and o.tools.hatchet is int)
func p_forge()->void:   ## does the forge ever show another number than the bag has
	var S:=G.S;var sc=G.ui.sc;S.flags["remy_table"]=true;await place("starbrook","forge");S.q=G.quest.find_q("q6");for x in 3:S.towns[str(x+1)]={"n":55.,"t":Time.get_unix_time_from_system()}
	for c in["melee","ranged","magic"]:
		G.game.switch_class(c)
		for tr in[1,2,3]:
			for k in["m","w","h","c"]:S.mats[k+str(tr)]=randi()%9
			S.inv=[DB.item("weapon",c,tr,{"melee":"sword","ranged":"bow","magic":"wand"}[c]),DB.item("chest",c,tr),DB.item("neck","",tr)]
			for it in S.inv:
				var m:=DB.main_mat(it);ok("%s tier %d %s takes %s, have %d of 5 -> %s"%[c,tr,it.k,DB.mname(m),S.mats[m],sc.have({m:5})],sc.have({m:5})==(int(S.mats[m])>=5) and int(m.substr(1))==tr)
	S.mats.m1=0;S.mats.w1=9;S.mats.w3=2;S.inv=[DB.item("weapon","melee",1,"sword"),DB.item("weapon","magic",3,"wand")];sc.ftab=0;sc.sel=S.inv[0];await menu("forge","forge-short");sc.sel=S.inv[1];await f(3);await shot("forge-short2")
	G.town_gather();var before:=int(S.mats.m1);G.ui.shut();sc.sel={};await menu("cart","cart")
	for i in G.ui.hot.size():
		if G.ui.hot[i][2].has("main"):G.ui._press(i);break
	await f(2)
	var m1:=int(S.mats.m1);ok("after the cart: %d Copper"%m1,m1>before);G.ui.shut();sc.sel=S.inv[0];await menu("forge","forge-aftercart");ok("forge sees it",sc.have({"m1":5})==(m1>=5))
	var raw:Dictionary=JSON.parse_string(JSON.stringify(S));raw.mats["m1.0"]=7.;var j:Dictionary=G.fix(raw);m1+=7;print(j.mats.m1," ",type_string(typeof(j.mats.m1))," ",j.inv[0].t," ",DB.main_mat(j.inv[0])," ",DB.main_mat(j.inv[1])," / ",m1," ",DB.main_mat(S.inv[0])," ",DB.main_mat(S.inv[1]));ok("after loading the same",j.mats.m1==m1 and j.mats.m1 is int and DB.main_mat(j.inv[0])==DB.main_mat(S.inv[0]) and DB.main_mat(j.inv[1])==DB.main_mat(S.inv[1]))
func p_menus()->void:
	var S:=G.S;var sc=G.ui.sc;S.flags["remy_table"]=true;S.q=G.quest.find_q("q6");await place("starbrook","forge");for x in 6:S.towns[str(x+1)]={"n":12.,"t":Time.get_unix_time_from_system()}
	for k in S.mats:S.mats[k]=int(randi()%400)
	G.found("m1");for k in S.mats:S.seen[k]=1
	S.tools={"hatchet":3,"pickaxe":2};S.sparks=44;for p in DB.PART:S.parts.append(DB.PART[p][0])
	S.parts.append(S.parts[0]);sc.bag_tab=1;await menu("bag","mats");for p in[Vector2(634,120),Vector2(440,362),Vector2(565,362),Vector2(505,389)]:await point(p);await shot("mats-%d-%d"%[p.x,p.y])
	G.ui.shut();sc.cset="magic";sc.ct=2;sc.sel=DB.item("weapon","magic",2,"wand");await menu("craft","craft");G.ui.shut();await menu("board","board");G.ui.shut();await menu("ench","ench");sc.ctab=0;G.ui.shut()
func point(p:Vector2)->void:   ## as if the mouse pointed there
	var U:Ui=G.ui
	for i in U.hot.size():if U.hot[i][0].has_point(p):U.focus=i;U.away=false
	await f(3)
func p_lines()->void:   ## every spoken line of the scripts against the size of the talk box
	var R:=RegEx.create_from_string("\"([a-z_0-9]*)\\|([^\"]+)\"");var L:=[]
	for n in DirAccess.get_files_at("res://scripts"):
		if n.ends_with(".gd"):for m in R.search_all(FileAccess.get_file_as_string("res://scripts/"+n)):L.append([m.get_string(1),m.get_string(2)])
	for big in[18,21]:
		var c:={};var top:=0.;var tl:=""
		for l in L:
			var h:float=G.ui.pheight(l[1],484,big);c[h]=c.get(h,0)+1
			if h>top:top=h;tl=l[1]
		print(big," ",L.size()," lines, heights ",c," longest ",tl)
func p_chat()->void:
	await place("starbrook","plaza");G.quest.running=false
	for b in [false,true]:
		G.S.opt["bigtext"]=b;G.quest.say(["bram|You need wood and copper for that, and I've got a hatchet and a pickaxe that are just getting rusty. Take them. The forge makes them like new."]);await f(240);await shot("chat-%s"%b);G.ui.advance.emit()
	G.quest.ask(["ivy|We put in whatever wood and copper we can spare. Is that all right with you?"],["That is more than enough.","No, keep it for the houses."]);await f(240);G.ui.advance.emit();await f(10);await shot("chat-ask")
func p_fx()->void:
	await place();var P:=G.player;var S:=G.S;S.told={}
	for i in 8:P.take({"d":1.,"c":"magic","fx":["haze","curse","mark"][i%3],"holdt":3.},P.position+Vector3(1,0,0));P.ghost=0.;P.miss_t=-9.
	await f(3);ok("one line for each: "+str(G.ui.toasts),G.ui.toasts.size()==3);P.quick=8.;P.hold(9.);await f(30);await shot("fx-row");P.haze=false;P.take({"d":1.,"c":"magic","fx":"haze"},P.position+Vector3(1,0,0));G.ui.toasts.clear();await f(5);ok("not told twice",G.ui.toasts.size()==0)
	for i in 3:G.ui.sc.htab=i;await menu("help","help-%d"%i)
	G.ui.shut();G.dev_on();await menu("options","options");G.ui.shut();S=G.S;G.game.opt.erase("spiders");G._spiders("threadwell",true);await f(300);G.ui.advance.emit();await f(8);await shot("spiders");G.ui.picked.emit(1);await f(20);print(G.S.opt," ",G.game.opt);ok("kept: "+str(S.opt.get("spiders")),S.opt.get("spiders")==1)
func p_ak()->void:
	var S:=G.S;var real:=JSON.stringify([S.weapons,S.wear,S.lv]);ok("no dev weapon in the real story",not Ak.on());G.dev_on();await place("south_woods");S=G.S;ok("off by default",not Ak.on());Ak.toggle();var P:=G.player
	ok("in hand: "+G.weapon().w,G.weapon().w=="ak" and P.rig.weapon==Ak.model());P.aim=Vector3(1,0,0)
	for q in[["briar-boar",60],["goldhorn-ram",120],["hollow-stag",1500]]:
		var e:=G.spawn(q[0],P.position+Vector3(4.5,0,0));if e is Boss:e.st="chase"
		var i:=0;var n0:=0
		while is_instance_valid(e) and e.alive() and i<q[1]:
			P.hp=P.maxhp;P.ko=false;P.aim=(e.position-P.position).normalized()
			if P.atk=="":P._attack();n0+=1
			await f(1);i+=1
			if i==14 and q[0]!="briar-boar" or i==4:await shot("ak-"+q[0])
		ok("%s gone after %.1f s, %d shots"%[q[0],i/60.,n0],not is_instance_valid(e) or not e.alive());P.revive();P.warp(G.world.spot("mid"));await f(100)
	var done:=[0];var foes:=[]
	for i in 7:foes.append(G.spawn(["briar-boar","candle-wisp","mossback-toad"][i%3],P.position+Vector3(cos(i)*5.,0,sin(i)*4.-1.),{"cb":func(_e):done[0]+=1}))
	P.hp=P.maxhp;P.spec_cd=0.;P._special();await f(24)
	for i in 3:await f(30);await shot("nuke-%d"%i);await f(30)
	for i in 9:
		if i==1:ok("player unharmed, %d of 7 counted at half a second"%done[0],not P.ko)
		await shot("nuke-b%d"%i);await f(8 if i<2 else 24 if i<4 else 50)
	ok("all 7 counted: %d"%done[0],done[0]==7);G.save();ok("the real story in the save knows nothing of it",not S.dev.has("ak"));ok("gear untouched",JSON.stringify([S.dev.weapons,S.dev.wear,S.dev.lv])==real)
	Ak.toggle();ok("old weapon back: "+P.rig.weapon,G.weapon().w!="ak");Ak.toggle();G.dev_off();await f(200);ok("dev mode off: "+str(G.weapon().w),not Ak.on() and not G.S.has("ak") and JSON.stringify([G.S.weapons,G.S.wear,G.S.lv])==real)
func p_akreal()->void:   ## the same weapon in the real story: ticked, saved, loaded, unticked, and through dev mode
	var S:=G.S;var real:=JSON.stringify([S.weapons,S.wear,S.lv]);await place("south_woods");S=G.S;ok("off by default",not Ak.on() and not G.dev());Ak.toggle();var P:=G.player
	ok("in hand",G.weapon().w=="ak" and P.rig.weapon==Ak.model());G.in_game=true;await menu("options","real-options");G.ui.shut()
	var done:=[0]
	for i in 7:G.spawn(["briar-boar","candle-wisp","mossback-toad"][i%3],P.position+Vector3(cos(i)*5.,0,sin(i)*4.-1.),{"cb":func(_e):done[0]+=1})
	P.hp=P.maxhp;P.spec_cd=0.;P._special();await f(300);ok("nuke in the real story: %d of 7"%done[0],done[0]==7 and not P.ko)
	var t=JSON.parse_string(JSON.stringify(G.S));ok("the tick is saved",t.get("ak",false)==true);G.S=G.fix(t);P.refresh(true);await f(5);ok("still in hand after loading",G.weapon().w=="ak")
	G.dev_on();ok("goes along into dev mode",Ak.on());G.dev_off();await f(200);ok("and back",Ak.on() and not G.dev())
	Ak.toggle();await f(5);ok("unticked: "+str(G.weapon().w),not Ak.on() and G.weapon().w!="ak");ok("gear untouched",JSON.stringify([G.S.weapons,G.S.wear])==JSON.stringify(JSON.parse_string(real).slice(0,2)) or JSON.stringify([G.S.weapons,G.S.wear,G.S.lv])==real)
	P.spec_cd=0.;Ak.toggle();P._special();await f(60);Ak.toggle();await f(200);ok("unticked during the countdown: it stops, and can start again",not Ak.busy_)
func p_walk()->void:   ## the walk speed from the settings
	G.game.opt.erase("walk");var S:=G.S;S.house={"1":true,"2":true,"3":true,"4":true,"5":true,"6":true};S.q=G.quest.find_q("q6");G.quest.running=true;G.enter("in_home","in");await f(40);await shot("home")
	for at in[[7.2,3.35],[-7.6,3.7],[9.4,3.6]]:G.player.warp(Vector3(at[0],0,at[1]));await f(8);print("at ",at," you can: ",G.near.get("label","-"));await shot("at%d"%int(at[0]))
	await menu("options","options");G.ui.shut();await place("brook_road","start");var P:=G.player;var v0:=0.
	for k in 4:
		G.game.opt["walk"]=k;P.warp(G.world.spot("start"));P.fight_t=9.;G.stage.focus=P.position;await f(6);var x0:=P.position
		for i in 60:G.input.fake_move=Vector2(1,.02);await f(1)
		var d:=x0.distance_to(P.position);if k==0:v0=d
		ok("setting %d: %.1f m in a second, %.2f times, camera %.1f m behind"%[k,d,d/v0,P.position.distance_to(G.stage.focus)],absf(d/v0-G.WALK[k])<.12);await shot("walk%d"%k);G.input.fake_move=Vector2.ZERO;await f(20)
func p_nukeboss()->void:   ## every boss, right after it woke up
	G.dev_on();await place("south_woods");Ak.toggle();var P:=G.player
	for s in DB.foe:
		if not DB.foe[s].has("mech"):continue
		var d:=[0];var e:=G.spawn(s,P.position+Vector3(4,0,-2),{"lv":50,"cb":func(_e):d[0]+=1});e.st="chase"
		for i in 260:P.hp=P.maxhp;await f(1)
		P.revive();P.spec_cd=0.;P._special();await f(330);ok("%s beaten, told once: %d"%[s,d[0]],d[0]==1);P.revive()
		for x in G.enemies.duplicate():if is_instance_valid(x):x.queue_free()
		G.enemies.clear();G.fx.reset();G.set_off=false;await f(30)
func p_home()->void:
	var S:=G.S;S.house={"1":true,"2":true,"3":true,"4":true,"5":true,"6":true};S.q=G.quest.find_q("q6");S.lv={"melee":25,"ranged":12,"magic":3};S.wear={"chest":DB.item("chest","melee",3),"legs":DB.item("legs","melee",3),"helm":DB.item("helm","melee",3),"boots":DB.item("boots","melee",2),"gloves":DB.item("gloves","melee",2),"cape":DB.item("cape","",3)}
	S.gear.ranged={"wear":{"chest":DB.item("chest","ranged",2),"helm":DB.item("helm","ranged",2),"legs":DB.item("legs","ranged",1)},"weapons":[DB.item("weapon","ranged",2,"bow"),null],"cur":0};S.inv=[DB.item("chest","magic",1),DB.item("helm","magic",1),DB.item("weapon","magic",1,"wand"),DB.item("boots","ranged",2),DB.item("chest","ranged",1),DB.item("ring","",1),DB.item("legs","melee",2)]
	G.input.pad=a.has("pad");G.quest.running=true;G.enter("in_home",a.get("spot","in"));await f(40);await shot("home")
	S["closet"]=[DB.item("helm","ranged",3),DB.item("weapon","magic",2,"tome")]
	for c in DB.CLASS:Stands.open(c);await f(4);await shot("stand-"+c)
	var n0:int=tot();for c in["magic","ranged","melee"]:print(c," changed ",Stands.best(c));ok("nothing lost, class stays",tot()==n0 and S.cls=="melee")
	ok("ranged wears the best helmet from the closet",int(S.gear.ranged.wear.helm.t)==3 and int(S.gear.ranged.wear.boots.t)==2);ok("again changes nothing",Stands.best("ranged")==0)
	Stands.open("ranged");await point(Vector2(410,125));await shot("stand-best");Stands.off("ranged","boots");ok("boots back in the bag",S.gear.ranged.wear.boots==null and tot()==n0)
	G.ui.shut();G.game.switch_class("ranged");for c in DB.CLASS:Stands.show_(c)
	ok("play as ranged with its own gear",S.cls=="ranged" and int(S.wear.helm.t)==3 and S.gear.melee.wear.chest.t==3);await f(20);await shot("home2");G.ui.open("closet");await f(4);await shot("closet")
	G.dev_on();Ak.toggle();Stands.open("melee");await f(4);ok("page works with the dev weapon",G.weapon().w=="ak");G.ui.shut()
func tot()->int:   ## every piece you own
	var S:=G.S;var n:int=S.inv.size()+S.closet.size()
	for c in DB.CLASS:var g:=Stands.gear(c);n+=g.wear.values().filter(func(x):return x!=null).size()+g.weapons.filter(func(w):return w!=null and int(w.t)>0).size()
	return n
