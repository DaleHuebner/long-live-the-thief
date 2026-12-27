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
func p_screen()->void:
	var S:=G.S;var P:=G.player;S.beaten={"b1":true};S.flags["dash_seen"]=2;S.q=G.quest.find_q("q7")
	await place("south_woods","mid");var W=G.world;P.warp(W.slide(Vector3(0,0,W.gh*.5-4),Vector2(.01,0),.4));await f(30);await shot("edge")
	G.quest.meter=.6;G.quest.note="It's fast asleep. Go!";G.quest.meter_c=Color("ff9a50");await f(30);await shot("meter");G.quest.meter=-1.
	G.dash_won();await f(80);await shot("card");G.ui.carded.emit();await f(20);await shot("dot")
	await place("north_road","start");await f(40);G.changing=false;G.busy=false;G.quest.scene=false;P.locked=false
	var at:=P.position;S.towns["1"]=S.towns.get("1",{"n":0.,"t":0.});G.go_home();var t:=0
	while G.map_id!="in_home" and t<400:await f(1);t+=1
	await f(140);P.warp(Vector3(2.8,0,3.));await f(30);await shot("portal");ok("the way back is kept",S.back.get("map","")=="north_road")
	while G.busy or G.changing:await f(1)
	G.go_home();t=0
	while G.map_id!="north_road" and t<400:await f(1);t+=1
	await f(60);ok("back in the same spot (%.2f m)"%P.position.distance_to(at),G.map_id=="north_road" and P.position.distance_to(at)<.5)
func p_looks()->void:
	await place("south_woods","mid");var W=G.world;var P:=G.player;G.ui.visible=false;var c:Vector3=W.slide(Vector3(0,0,0),Vector2(.01,0),.4);P.warp(c+Vector3(0,0,5));await f(20)
	var K:=[["root","8a6a44"],["thorn","5a8a3a"],["rock","a0968c"],["flame","ff7a28"],["shard","c060ff"],["silk","e8f4ff"],["wind","9fe0ff"],["light","ffd050"]]
	for i in 8:
		Haz.new({"k":"circ" if i<7 else "line","len":5.,"wid":1.5,"dir":Vector3(1,0,.2).normalized(),"w":1.,"rad":1.9,"pos":c+Vector3(-7.5+(i%4)*4.8-(2. if i==7 else 0.),0,-3.4+(i/4)*4.4),"info":{},"look":K[i],"col":"ff4a28"})
	await f(50);await shot("hint");await f(12);await shot("up");await f(30)
	for i in 4:Haz.new({"k":"line","len":15.,"wid":1.8,"dir":Vector3(1,0,0),"w":.4,"pos":c+Vector3(-7.5,0,-4.+i*2.6),"info":{},"look":[["thorn","5a8a3a"],["flame","ff8a28"],["light","b48aff"],["wind","9fe0ff"]][i]})
	await f(24+9);await shot("lanes");await f(40)
	Haz.new({"k":"wave","w":0.,"spd":6.,"rad":15.,"pos":c+Vector3(0,0,-1),"info":{},"look":["rock","a0968c"]});await f(45);await shot("wave");await f(150)
	Haz.new({"k":"out","w":1.,"rad":4.4,"pos":c+Vector3(0,0,1),"info":{},"look":["flame","ff7a28"]});await f(50);await shot("ring1");await f(18);await shot("ring2");await f(40)
	Haz.new({"k":"beam","w":.4,"dur":2.,"a0":0.6,"a1":2.6,"len":13.,"wid":1.5,"dir":Vector3(0,0,1),"pos":c+Vector3(-4,0,-2),"info":{},"look":["light","ffb030"]});await f(70);await shot("beam")
## one boss does its move while you stand there: --foe= --map= [--hard] [--stay] pictures every --gap frames
func p_move()->void:
	var P:=G.player;G.S.q=G.quest.find_q("h8");await place(a.get("map","starbrook"),a.get("spot","Z"));G.S.night=a.has("hard");G.S.starless=a.has("hard");G.god=not a.has("mortal")
	var at:Vector3=G.world.spot(a.get("spot","Z"));P.warp(G.world.slide(at+Vector3(-3.5,0,3.),Vector2(.01,0),.4));var b=G.spawn(a.foe,at,{"lv":50});await f(10);b.begin();b.mt=.2;b.third=int(a.get("third","9"));b.hp=b.maxhp*float(a.get("hp","1"));G.changing=false;G.busy=false
	await f(int(a.get("lead","40")));print(b.slug," ",b.st," mt ",b.mt," clock ",b.clock," in_mech ",b.in_mech," busy ",G.busy," stun ",b.stun," inlist ",b in G.enemies)
	for i in int(a.get("n","9")):
		if a.has("hit"):G.input.test=true;G.input.fake["attack"]=true
		await f(int(a.get("gap","22")));await shot("m%02d"%i)
	print("end: ",b.st," clock ",b.clock," mt ",b.mt," now ",G.now," P ",P.position," ",is_instance_valid(b)," ",b.is_inside_tree()," tickable ",G.enemies.size()," screen '",G.ui.screen,"' stop ",G.get("stop_t"))
	b.tick(.1);print(b.clock)
func p_pieces()->void:
	var S:=G.S;var P:=G.player;S.starless=true;S.lv[S.cls]=50;S.q=G.quest.list.size();S.towns={"1":{"n":0.,"t":0.}};var N=G.quest.night2;await place("starbrook","forge");S.night=true
	var skip:=func():
		for k in 200:
			await f(1);if not G.ui.card.is_empty() and G.ui.card.t>.8:G.ui.carded.emit();return
	for i in 5:N._boss(1);await skip.call();await f(5)
	ok("five times the same boss: %d piece"%N.pieces(),N.pieces()==1)
	N._boss(3);await f(70);await shot("card");await skip.call();N._boss(4);await skip.call()
	await f(200);G.busy=false;G.ui.sc.ftab=2;G.ui.open("forge");await f(8);await shot("forge");G.ui.shut()
	for i in[2,5]:N._boss(i);await skip.call();await f(5)
	ok("five bosses: %d"%N.pieces(),N.pieces()==5);ok("cannot hurt him yet",not N.can_hurt());await f(200);G.ui.open("forge");await f(8);await shot("full");G.ui.shut()
	N.forge(S.cls);await f(230);await shot("made");await skip.call();ok("pieces are used up",N.pieces()==0);ok("a weapon in the bag",N.owns())
	var w=S.inv[-1];S.inv.erase(w);S.weapons[int(S.cur)]=w;P.refresh();ok("it can hurt him",N.can_hurt());print(DB.iname(w)," ",DB.idmg(w))
	var b=G.spawn("himothy",P.position+Vector3(2,0,-3),{"lv":50});b.begin();ok("star",b.star);var h0:float=b.hp;b.take(100,P.position);ok("hurt with it",b.hp<h0);S.weapons[int(S.cur)]=DB.boss_weapon(S.cls,1000);h0=b.hp;b.take(100,P.position);ok("not hurt without it",b.hp==h0)
	b.queue_free();G.enemies.clear();G.game.opt.erase("akopen");ok("toy closed",not Ak.open_());N._toy();await f(260);await skip.call();ok("toy open",Ak.open_())
func p_cross()->void:   ## how wide the ground is at --x= : from where to where
	await place(a.map,a.get("spot","start"));var W=G.world
	for x in str(a.x).split(","):
		var s:="";var on:=false;var z:float=-W.gh*.5
		while z<W.gh*.5:
			var i:bool=W.raw(float(x),z)<0.;if i!=on:s+=" %.1f"%z;on=i
			z+=.2
		print("x ",x," floor",s)
func p_drake()->void:
	await place("south_woods","mid");var P:=G.player;G.god=true;G.ui.visible=false;var c:Vector3=P.position;var e=G.spawn("sunscale-drake",c+Vector3(-4,0,-3));await f(20);e.stun=0.;e.notice();e.big_cd=0.
	for k in 400:
		await f(1)
		if e.cur_h.size()>0 and e.cur_h[-1].o.k=="beam":break
	for i in 5:await f(28);await shot("drake%d"%i)
func p_out()->void:
	for i in[1,2,3,4,6]:
		G.S.beaten["b%d"%i]=true;G.S.q=G.quest.find_q("h8");G.quest.running=false;G.enter("d%d"%i,"");await f(4);G.quest.running=false;for e in G.enemies.duplicate():e.queue_free()
		G.enemies.clear();G.player.warp(G.world.slide(G.world.spot("Z")+Vector3(3,0,.5),Vector2(.01,0),.5));await f(150);G.quest.running=false;await f(120);await shot("out%d"%i)
		var u=null
		for x in G.world.uses if "uses" in G.world else []:if "Back out" in str(x):u=x
		print(i," ",u)
func p_way()->void:
	G.quest.running=true;G.enter("widow_village","");await f(5);var W=G.world;var b:=Vector3(-36,0,7.43)
	for a_ in[Vector3(-19.96,0,-10.94),Vector3(-17.9,0,-11.7),Vector3(0,0,-4)]:
		for k in["wide","thin"]:var A=W.net(k);var s=W._open(A,a_);var e=W._open(A,b);print(a_," ",k," ",s,W._np(s)," ",e,W._np(e)," path ",A.get_id_path(s,e).size() if s.x>=0 and e.x>=0 else -1," clear ",W.clear(a_.x,a_.z))
		print(W.route(a_,b,.4))
	b=Vector3(-18,0,-5);print(W.clear(-18,-5))
func p_akfar()->void:   ## the toy rifle reaches every edge of the screen
	await place("afterglow","plaza");G.S.towns={};if not Ak.on():Ak.toggle()
	var P:=G.player;for m in["shrine_snow"]:
		await place(m,"");await f(30)
		for z in[1.15]:
			G.game.opt["view"]=z;G.stage.view_to=z;await f(60)
			for d in[Vector3(1,0,0),Vector3(-1,0,0),Vector3(0,0,1),Vector3(0,0,-1),Vector3(1,0,1).normalized()]:
				var s0:=G.fx.shots.size();Ak.fire(P,d);var s:Dictionary=G.fx.shots[-1];var q:=Vector2.ZERO;var n:=0
				while G.fx.shots.has(s) and n<200:q=G.stage.screen(s.p);await f(1);n+=1
				var w:=Vector2(P.get_window().size);print(m," view ",z," ",d," life %.1f flew %.1f, last at %s of %s %s"%[s.life,s.gone,q.round(),w,"" if s.gone>=s.life-1. else "HIT SOMETHING"])
	var c:Vector3=P.position;var e=G.spawn("briar-boar",G.world.slide(c+Vector3(13,0,0),Vector2(.01,0),.4));await f(4);Ak.fire(P,(e.position-P.position).normalized());await f(50);ok("a boar 13 m away",not is_instance_valid(e) or not e.alive() or e.hp<e.maxhp)
func p_cape()->void:   ## the two turning capes from behind, standing and running
	var P:=G.player;var S:=G.S;S.lv[S.cls]=50
	for k in[4,6]:
		await place("starbrook","plaza");S.wear["cape"]=DB.item("cape","",k);P.refresh(true);G.ui.visible=false;P.warp(G.world.slide(P.position+Vector3(0,0,6),Vector2(.01,0),.4));G.game.opt["view"]=.42;G.stage.view=.42;G.stage.view_to=.42;G.stage._scale();G.stage.lift=.75
		for i in 14:G.input.fake_move=Vector2(0,-1);await f(1)
		G.input.fake_move=Vector2.ZERO;await f(30)
		for i in 6:G.stage.focus=P.position;await f(80);await shot("c%d-%d"%[k,i])
		for i in 60:
			G.input.fake_move=Vector2(1,-.3) if i<30 else Vector2(-.2,-1);await f(1)
			if i in[25,55]:await shot("c%d-r%d"%[k,i])
		G.input.fake_move=Vector2.ZERO
func p_dash()->void:   ## the dash of one class frame by frame: --cls
	var P:=G.player;await place("starbrook","plaza");G.S.lv[G.S.cls]=40;P.refresh(true);G.ui.visible=false;G.game.opt["view"]=.55;G.stage.view=.55;G.stage.view_to=.55;G.stage._scale()
	for d in[Vector2(1,0),Vector2(0,1)]:
		G.input.fake_move=d;await f(12);G.input.fake_hit["dash"]=true
		for i in 44:
			await f(1)
			if i%4==0:await shot("%s%d-%02d"%[G.S.cls,int(d.y),i])
		G.input.fake_move=Vector2.ZERO;await f(30)
func p_dev()->void:   ## the dev weapon in the hotbar and in the settings
	await place("starbrook","plaza");G.S.lv[G.S.cls]=40;G.game.opt["akopen"]=true;G.S["ak"]=true;G.player.refresh(true);await f(30);await shot("bar")
func p_rim()->void:   ## where the ground is open at the rim of a map, and which way out is there
	for m in["starbrook","dimwick","threadwell","bellridge","longshot","afterglow","garden","north_road","camps"]:
		G.enter(m,"");await f(2);var W=G.world;var j:Dictionary=W.j;var hx:float=j.gw*.5-.5;var hz:float=j.gh*.5-.5;var L:=[]
		for i in range(-int(hx),int(hx)+1):for s in[-1,1]:if W.clear(i,s*hz)>.3:L.append(Vector2(i,s*hz))
		for i in range(-int(hz),int(hz)+1):for s in[-1,1]:if W.clear(s*hx,i)>.3:L.append(Vector2(s*hx,i))
		print("RIM ",m," ",j.gw,"x",j.gh," open ",L.slice(0,12)," exits ",j.exits.map(func(x):return Vector2(x.x,x.z)))
func p_forge()->void:   ## GH0ST and PAC: price, page, speed, colours, save
	var P:=G.player;var S:=G.S;await place("starbrook","plaza");S.lv[S.cls]=40;G.game.opt["akopen"]=true;S["ak"]=true;P.refresh(true);await f(10)
	var sc=G.ui.sc;var rate:=func()->int:
		var n:=0;var last:=-1.;P.aim=Vector3(1,0,0);G.input.fake["attack"]=true
		for i in 180:
			await f(1)
			if G.audio.gun_t>=0. and G.audio.gun_t!=last:n+=1;last=G.audio.gun_t
			if i==100:G.ui.visible=true;await shot("fire-"+Ak.nm())
		G.input.fake.erase("attack");await f(30);return n
	var press:=func(t:String)->bool:
		for h in G.ui.hot:if h[2].get("main","")==t and not h[2].get("off",false):h[1].call();return true
		return false
	var page:=func(v:String,n:String)->void:sc.ftab=3;sc.more.dv_=v;G.ui.open("forge");await f(6);await shot(n)
	var r0:int=await rate.call();S.mats["w4"]=499;S.inv=S.inv.filter(func(i):return i.k!="cape");S.wear["cape"]=null
	await page.call("ghost","page-499");ok("499 is not enough",not press.call("Make the GH0ST"));await page.call("pac","page-nocape");ok("no cape, no PAC",not press.call("Make the PAC"))
	S.mats["w4"]=620;await page.call("ghost","page-620");ok("made",press.call("Make the GH0ST"));await f(3);ok("GH0ST in hand, 120 left: %s %d"%[Ak.nm(),int(S.mats.w4)],Ak.nm()=="GH0ST" and int(S.mats.w4)==120 and P.rig.weapon=="ak");await page.call("ghost","page-ghost");G.ui.shut();await f(5)
	var r1:int=await rate.call()
	var worn:=DB.item("cape","",5);S.wear["cape"]=worn;var bag:=DB.item("cape","",5);S.inv.append(bag);await page.call("pac","page-cape");ok("made",press.call("Make the PAC"));ok("the one in the bag burned",is_same(S.wear.cape,worn) and not S.inv.any(func(i):return is_same(i,bag)));await page.call("pac","page-pac");G.ui.shut();await f(5)
	var r2:int=await rate.call();ok("shots in 3 s: DEV %d, GH0ST %d, PAC %d"%[r0,r1,r2],r1>=r0*1.9 and r2>=r0*1.9 and r1<=r0*2.1)
	S.ak_has.erase("pac");S.ak_v="";S.inv=S.inv.filter(func(i):return i.k!="cape");await page.call("pac","page-worn");ok("worn cape burns when it is the only one",press.call("Make the PAC") and S.wear.get("cape")==null);P.refresh(true);G.ui.shut()
	G.S=G.fix(JSON.parse_string(JSON.stringify(G.S)));P.refresh(true);await f(4);ok("kept in the save: "+Ak.nm(),Ak.nm()=="PAC" and Ak.has("ghost"));Ak.next_();ok("change: "+Ak.nm(),Ak.nm()=="DEV");G.ui.open("options");await f(5);await shot("options");G.ui.shut()
func p_gift()->void:   ## dev mode: the Starless Himothy leaves the dev weapon behind, once
	var P:=G.player;await place("starbrook","plaza");G.S.lv[G.S.cls]=50;G.dev_on();await f(10);G.god=true;ok("nothing in hand yet",not Ak.on());var N=G.quest.night2
	for r in 3:
		N.arena("himothy","d6",r>0);G.boss=null;await f(5)
		while G.changing:await f(1)
		var t:=0
		while (not is_instance_valid(G.boss) or not G.boss.alive()) and t<1500:
			t+=1;await f(1)
			if t%60==0:P.warp(G.world.slide(N.dev_at+Vector3(0,0,5),Vector2(.01,0),.4))
		ok("round %d: he stands there, starless: %s"%[r,str(is_instance_valid(G.boss) and G.boss.star)],is_instance_valid(G.boss))
		t=0
		while is_instance_valid(G.boss) and G.boss.alive() and t<900:t+=1;G.boss.loose(G.boss.hp+1.);await f(1)
		t=0
		while G.ui.card.is_empty() and t<400:t+=1;await f(1)
		ok("card %s, in hand %s"%[str(not G.ui.card.is_empty()),str(Ak.on())],(not G.ui.card.is_empty())==(r==1) and Ak.on()==(r>0))
		if not G.ui.card.is_empty():await f(50);await shot("gift");G.ui.carded.emit();await f(20)
		N.dev_b={}
	ok("the real story keeps its own weapon",not G.S.dev.has("ak") and G.game.opt.akopen)
func p_gift2()->void:   ## the real story: the same gift, also when dev mode was used before
	await place("starbrook","plaza");G.S.lv[G.S.cls]=40;G.S["sl_beaten"]={};G.game.opt["akopen"]=true;G.quest.night2._boss(6);var t:=0
	while G.ui.card.is_empty() and t<500:t+=1;await f(1)
	ok("card, still their own weapon in hand",not G.ui.card.is_empty() and not Ak.on());G.ui.carded.emit();await f(5);G.quest.night2._boss(6);await f(300);ok("only once",G.ui.card.is_empty())

func p_gfx()->void:   ## the same four pictures in both looks
	var W;var P:=G.player
	for q in[["plaza","starbrook","plaza",Vector3(-3,0,1),false,.62],["brook","starbrook","plaza",Vector3(-14.2,0,-1.5),false,.5],["dusk","starbrook","plaza",Vector3(-9.5,0,-7.2),true,.62],["cave","d1","mid",Vector3(0,0,0),false,.62],["wood","south_woods","mid",Vector3(-34,0,-14),false,.85],["folk","starbrook","plaza",Vector3(9.6,0,8.6),false,.42],["lamp","starbrook","plaza",Vector3(-10.2,0,-6.6),true,.42],["fire","starbrook","plaza",Vector3(-4.1,0,8.2),true,.42],["torch","d1","mid",Vector3(4.6,0,-1.2),false,.5],["dim","dimwick","plaza",Vector3(-3,0,2),false,.6],["thr","threadwell","plaza",Vector3(-3,0,2),false,.6],["glo","afterglow","plaza",Vector3(-3,0,2),false,.6],["far","starbrook","plaza",Vector3(-3,0,1),false,1.15]]:
		if a.has("one") and a.one!=q[0]:continue
		G.S.night=q[4];G.S.starless=q[4];G.S.lv[G.S.cls]=50;await place(q[1],q[2]);W=G.world;G.ui.visible=false;P.refresh(true)
		var at:Vector3=q[3]
		if q[0]=="cave":
			var best=null;for x in W.j.lights:if best==null or (str(x[3])<str(best[3])):best=x
			at=Vector3(best[0],0,best[1]+1.5)
		P.warp(W.slide(at,Vector2(.01,0),.4));G.stage.view=q[5];G.stage.view_to=q[5];G.game.opt["view"]=q[5];G.stage._scale();await f(50)
		if q[4]:G.stage.show.modulate=Color(.62,.66,.98)
		if a.has("gfx"):G.stage.gfx=int(a.gfx)
		if a.has("pix"):G.stage.pixels=true
		P.face(Vector3(.6,0,.8));await f(20);await shot(q[0])
func p_gfxm()->void:   ## the brook in motion
	var P:=G.player;G.S.lv[G.S.cls]=50;await place("starbrook","plaza");G.ui.visible=false;P.warp(G.world.slide(Vector3(-14.2,0,-1.5),Vector2(.01,0),.4));G.stage.view=.5;G.stage.view_to=.5;G.game.opt["view"]=.5;G.stage._scale();await f(60)
	for i in 48:await shot("m%03d"%i)
func p_curb()->void:   ## the edge stones where the paving bends: --at=map:x:z,...
	for q in str(a.at).split(","):
		var v:=q.split(":");await place(v[0],"");G.ui.visible=false;G.player.warp(G.world.slide(Vector3(float(v[1]),0,float(v[2])),Vector2(.01,0),.4));G.stage.view=.75;G.stage.view_to=.75;G.game.opt["view"]=.75;G.stage._scale();await f(40);await shot("%s_%s_%s"%[v[0],v[1],v[2]])
func p_sides():   # the town cart, the board and the work table answer from every side
	G.quest.running=true
	for i in range(1,7):G.S.towns[str(i)]={"n":20.,"t":Time.get_unix_time_from_system()}
	G.S.q=G.quest.find_q("g4");G.S.flags["table"]=true
	for m in["starbrook","bellridge","threadwell","dimwick","afterglow","longshot"]:
		G.enter(m,"");for k in 4:await T.get_tree().process_frame
		G.quest.running=true
		for s in[["cart","Town cart",1.8,1.5,1.05],["board","Notice board",1.6,1.1,.25],["work","Work table",1.5,1.25,.55]]:
			var c:Vector3=G.world.spot(s[0])-Vector3(0,0,s[2]);var o:=""
			for d in[[0,1],[1,1],[1,0],[1,-1],[0,-1],[-1,-1],[-1,0],[-1,1]]:
				var q:=c+Vector3(d[0]*(s[3]+.6),0,d[1]*(s[4]+.6));if G.world.slide(q,Vector2(.001,0),.35).distance_to(q)>.3:o+=" -";continue
				G.player.position=q;G._use();o+=" "+("ok" if G.near.get("label","")==s[1] else str(G.near.get("label","none")))
			print(m," ",s[1],":",o)
func p_house()->void:   ## the locked house, the warning at the portal, and the names between two places
	var S:=G.S;G.quest.running=true;S.q=G.quest.find_q("q4");await place("starbrook","plaza");ok("house shut before t3",not G.home_open() and not G.can_home())
	G.player.warp(G.world.spot("door_home")+Vector3(0,0,.4));await f(10);print("at the door: ",G.near.get("label","-"))
	if not G.near.is_empty():G.near.cb.call();await f(20);await shot("locked");ok("still outside",G.map_id=="starbrook")
	S.q=G.quest.find_q("q6");S.flags["house_gift"]=true;await place("south_woods","mid");ok("house open",G.can_home());G.in_test=false;G.game.opt["spiders"]=0
	G.go_home();await f(260);ok("home",G.map_id=="in_home" and not S.get("back",{}).is_empty())
	G.travel("starbrook","plaza");await f(200);G.ui.advance.emit();await f(8);await shot("warn");ok("asked",G.ui.talk.has("ask"));G.ui.picked.emit(0);await f(120);ok("stay",G.map_id=="in_home" and not G.changing)
	G.travel("starbrook","plaza");await f(200);G.ui.advance.emit();await f(5);G.ui.picked.emit(1);await f(260);ok("left, portal gone",G.map_id=="starbrook" and S.get("back",{}).is_empty())
	for q in[["south_woods","small"],["bell_road" if G.quest.graph.has("bell_road") else "camps","land"]]:
		G.go(q[0]);for k in 240:
			await f(1);if G.now_cross>0. and G.now_cross<.6:await shot(q[1]);break
		await f(200)
	G.in_test=true
func press(main:String)->bool:   ## presses the button with this name, if it can be pressed
	for h in G.ui.hot:if h[2].get("main","")==main and not h[2].get("off",false):h[1].call();return true
	return false
func p_raise()->void:   ## a piece goes up one tier and keeps everything; a rare part goes in, comes out for another, and comes back when the piece is broken down
	var S:=G.S;var sc=G.ui.sc;S.cls="melee";S.lv.melee=25;S.flags["table"]=true;S.towns={"1":{"n":4.,"t":Time.get_unix_time_from_system()},"2":{"n":4.,"t":Time.get_unix_time_from_system()}};S.q=G.quest.find_q("l5");await place("starbrook","plaza")
	for k in S.mats:S.mats[k]=300
	var it:=DB.item("chest","melee",2);it.tm=3;it.en=["thick" if DB.ENCH.has("thick") else DB.ENCH.keys()[0],2];S.wear.chest=it;G.player.refresh();var m0:Dictionary=S.mats.duplicate();var d0:float=float(DB.piece_def(it)[0])
	sc.sel=it;sc.ctab=1;G.ui.open("craft");await f(6);ok("raise pressed",press("Raise it"));await f(6);ok("tier 3, temper and enchantment kept",int(it.t)==3 and int(it.tm)==3 and it.has("en") and S.wear.chest==it);ok("more defense",float(DB.piece_def(it)[0])>d0)
	var paid:={};for k in m0:if S.mats[k]!=m0[k]:paid[k]=m0[k]-S.mats[k]
	print("paid ",paid," new costs ",DB.cost(it));await shot("raise");S.lv.melee=25;await f(4);ok("tier 4 needs level 31",not press("Raise it"));G.ui.shut()
	var ks:Array=DB.RARE.keys().filter(func(k):return DB.RARE[k][1]=="chest");if ks.is_empty():ok("no chest part",false);return
	S.rare=[ks[0]];sc.rsel=ks[0];sc.sel=it;sc.ftab=4;G.ui.open("forge");await f(6);await shot("rare");ok("part goes in",press("Work it in") and it.get("uq","")==ks[0] and S.rare.is_empty());G.player.refresh();ok("it works",G.rare_on().has(ks[0]));G.ui.shut();print("health ",G.player.maxhp)
