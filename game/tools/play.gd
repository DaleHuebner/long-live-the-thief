extends Node
## Plays the game by itself, for testing. --test=story --from=q1 --cls=melee [--pics=dir --every=60]
var new_;var a:={};var t:=0;var last:="";var same:=0;var busy_t:=0;var stuckp:=Vector3.ZERO;var stuck:=0;var side_t:=0;var sidev:=Vector3.ZERO;var pic:=0;var used:=0;var log_:=[];var kos:=0;var t0:=0;var acted:=false
func setup(x:Dictionary)->Node:a=x;return self
func _ready()->void:
	G.in_test=not a.has("save");process_priority=-10;G.input.test=true;Engine.max_fps=0
	get_window().size=Vector2i(960,540)
	if a.has("w"):get_window().mode=Window.MODE_WINDOWED;get_window().size=Vector2i(int(a.w),int(a.get("h","540")))
	await get_tree().process_frame
	await get_tree().process_frame
	var S:=G.fresh("Robin",a.get("cls","melee"),{"body":a.get("body","neither"),"skin":a.get("skin","fair"),"hair":a.get("hc","brown"),"style":a.get("style","short"),"eyes":"blue","beard":a.get("beard","none"),"cloth":a.get("cloth","red")});G.S=S;S.opt={};G.start_gear(S.cls);G.in_game=true;G.changing=false;G.busy=false
	if a.has("from"):prep(a.from)
	if a.has("ck"):for c_ in str(a.ck).split(","):G.quest.ck[c_]=true
	if a.has("ak"):Ak.toggle()
	if a.has("step"):S.step=int(a.step)
	if a.has("lv"):S.lv[S.cls]=int(a.lv)
	if a.has("slot"):G.slot=int(a.slot);G.in_test=false
	if a.has("hits"):G.set_meta("hits",true)
	if a.has("gear"):gear(int(a.gear))
	if a.has("jobs"):for j in G.quest.board_jobs(1):var q:Dictionary=j.duplicate(true);q.map="brook_road";S.jobs.append(q)
	if a.has("follow"):S.track=a.follow
	if a.has("hurt"):G.player.hp*=.3
	if a.has("padlook"):G.input.pad=true
	if a.has("side"):S.side=a.side
	for f in str(a.get("flags","")).split(",",false):S.flags[f.get_slice(":",0)]=f.get_slice(":",1) if ":" in f else true
	G.player.revive();G.player.refresh(true);G.ui.screen=""
	if a.has("walk"):G.game.opt["walk"]=int(a.walk)
	if a.has("spiders"):G.game.opt["spiders"]=int(a.spiders);G.game.apply()
	if a.has("pixels"):G.game.opt["pixels"]=true;G.game.apply()
	if a.test=="arena":arena();return
	if a.test in["new","n23"]:new_=load("res://tools/%s.gd"%("new22" if a.test=="new" else "new23")).new();new_.go(self);return
	if a.test=="ui":ui_();return
	if a.test=="gather":gath();return
	if a.test=="ench":ench_();return
	if a.test=="faces":faces();return
	if a.test=="tour":tour();return
	if a.test=="above":above();return
	if a.test=="mapshots":mapshots();return
	if a.test=="feel":feel();return
	if a.test=="looks":looks();return
	if a.test=="place":load("res://tools/place.gd").new().run(self);return
	if a.test=="probe":probe();return
	if a.test=="offmap":offmap();return
	if a.test=="routes":routes();return
	if a.test=="edges":edges();return
	if a.test=="monkey":monkey();return
	if a.test=="jobs":jobs();return
	if a.test=="dev":dev_();return
	if a.test=="follow":follow_();return
	if a.test=="pad":padtest();return
	if a.test=="starless":   # after the credits: --area=1..6 --lv= [--day]
		var ar:=int(a.get("area","1"));prep("p7");S.q=G.quest.list.size();S.starless=true;S.night=not a.has("day");S.lv[S.cls]=int(a.get("lv","50"));gear(DB.tier(G.lv()));S.weapons[0]=DB.boss_weapon(S.cls,1000) if a.has("bw") else S.weapons[0];if a.has("bw"):S.weapons[0]["sl"]=true
		for x in 6:S.beaten["b%d"%(x+1)]=true;S.towns[str(x+1)]={"n":0.,"t":Time.get_unix_time_from_system()};S.flags["opend%d"%(x+1)]=true
		if a.has("keys"):S.sl_keys[str(ar)+"l"]=true;S.sl_keys[str(ar)+"r"]=true
		G.player.refresh(true);G.player.revive();G.enter(a.get("map","d%d"%ar if a.has("keys") or a.has("day") else ["","broken_trees","cliff_nest","great_loom","keep","towers","dark_island"][ar]),a.get("spot",""));S.safe={"map":G.map_id,"spot":"fire" if G.world.spots.has("fire") else ""};G.quest.arrived();stage_="go";return
	if a.has("side"):   # one of the side quests: --side=collectors --si=0
		G.S.side=a.side;var si:=int(a.get("si","0"));G.S.q=int(G.quest.sides[a.side][si].from);prep(G.quest.list[G.S.q].id);G.S.flags["sides_open"]=true;G.S.side_q={"i":si,"step":0};G.S.track="side";G.player.refresh(true)
	if a.has("load"):G.S=G.fix(JSON.parse_string(FileAccess.get_file_as_string(a.load)));print("loaded ",G.S.q," ",G.quest.list[G.S.q].id);G.player.refresh(true)   # --load=FILE: go on from a save, also one of an older version (--dump writes one)
	var st:Dictionary=G.quest.step();var m:String=a.get("map",st.get("map","starbrook"));G.enter(m,a.get("spot",st.get("at","")));G.quest.arrived();stage_="go"
var stage_:="";var asked:=0
func gear(tr:int)->void:
	var S:=G.S;var c:String=S.cls
	for k in["helm","chest","legs","gloves","boots"]:S.wear[k]=DB.item(k,c,tr)
	S.wear.shield=DB.item("shield",c,tr);S.weapons[0]=DB.item("weapon",c,tr,a.get("wep",{"melee":"sword","ranged":"slingshot","magic":"wand"}[c]))
	for k in["melee","ranged","magic"]:S.kills[k]=20*tr
func prep(id:String)->void:   ## as if everything before had been played
	var S:=G.S;var i:int=G.quest.find_q(id);if i<0:push_error("no quest "+id);return
	S.q=i;var ar:=int(G.quest.list[i].area)
	for k in i:
		var c:Dictionary=G.quest.list[k];S.done.append(c.id);if k>0 and int(c.area)<=ar and str(c.id).ends_with("_x"):pass
	for x in range(1,ar+1):
		if x<ar or i>G.quest.find_q(first_town(x)):S.towns[str(x)]={"n":0.,"t":Time.get_unix_time_from_system()}
		if x<ar:S.beaten["b%d"%x]=true;S.keys[str(x)+"l"]=true;S.keys[str(x)+"r"]=true;S.flags["opend%d"%x]=true
	for c in G.quest.list:   # the boss of this area, when its quest is already behind us
		if int(c.area)==ar and G.quest.find_q(c.id)<i:
			for st in c.get("steps",[]):if str(st.get("map",""))=="d%d"%ar:S.beaten["b%d"%ar]=true;S.flags["opend%d"%ar]=true
	S.elems=["poison","fire","ice","lightning"].slice(0,mini(4,ar-1));S.elem=S.elems[-1] if S.elems.size()>0 else "";S.flags.table=true;var into:=0.;var n:=0;var tot:=0
	for c in G.quest.list:
		if int(c.area)==ar and not c.get("scene",false):
			tot+=1;if G.quest.find_q(c.id)<i:n+=1
	into=float(n)/maxf(1.,tot);var lo:int=[0,0,10,20,30,40,49][ar];var hi:int=[0,10,20,30,40,49,50][ar];S.lv[S.cls]=clampi(int(lerpf(lo,hi,into)+1),1 if i>1 else 0,50)
	if ar>1 or n>=4:gear(ar if n>=4 else ar-1)
	for x in range(1,ar+1):for k in"mhcw":S.mats[k+str(x)]=60
	S.tools={"hatchet":G.tool_most(),"pickaxe":G.tool_most()};if G.quest.past("t1"):S.flags["tools0"]=true
	for x in[["1l","q5"],["1r","q6"],["2l","r4"],["2r","r6"],["3l","l5"],["3r","l6"],["4l","g5"],["4r","g6"],["5l","h6"],["5r","h7"],["6l","p4"],["6r","p5"]]:if G.quest.find_q(x[1])<i:S.keys[x[0]]=true
	if G.quest.has_method("prep"):G.quest.prep(id)
func first_town(x:int)->String:
	for c in G.quest.list:if int(c.area)==x and not c.get("scene",false):return c.id
	return ""
func ui_()->void:
	var U:Ui=G.ui;var S:=G.S;var sc=U.sc;S.towns["1"]={"n":340.,"t":Time.get_unix_time_from_system()};S.elems=["poison","fire"];S.elem="poison";S.sparks=23;S.parts=["quill","horn"];G.enter("starbrook","plaza");G.quest.arrived()
	S.inv=[DB.item("weapon","melee",2,"sword"),DB.item("chest","ranged",2),DB.item("ring","",1),DB.item("neck","",2),DB.item("weapon","magic",6,"staff"),DB.item("weapon","ranged",3,"bow"),DB.item("helm","magic",4),DB.item("cape","",5),DB.boss_weapon("melee",1100)];S.wear.cape=DB.item("cape","",4);S.wear.ring1=DB.item("ring","",2);S.wear.neck=DB.item("neck","",1);S.weapons[1]=DB.item("weapon",S.cls,2,{"melee":"dagger","ranged":"bow","magic":"tome"}[S.cls]);S.weapons[0].tm=3;S.weapons[0].en=["bite",1];for k in S.mats:S.mats[k]=randi()%180
	G.player.refresh(true);var L:=[["bag",func():sc.bag_tab=0],["bag",func():sc.bag_tab=1],["quests",null]]
	for i in 2:L.append(["craft",func():sc.ctab=i;sc.sel={}])
	L.append(["forge",func():sc.sel={}])
	for i in 3:L.append(["ench",func():sc.etab=i;sc.sel={}])
	L.append(["craft",func():sc.ctab=0;sc.cset=S.cls;sc.ct=1;sc.sel=DB.item("weapon",S.cls,1,"sword" if S.cls=="melee" else "bow" if S.cls=="ranged" else "wand")]);L.append(["forge",func():sc.sel=S.weapons[0]]);L.append(["ench",func():sc.etab=0;sc.sel=S.weapons[0]]);L.append(["ench",func():sc.etab=1;sc.sel=S.inv[1]]);L.append(["craft",func():sc.ctab=1;sc.sel=S.inv[1]])
	L.append_array([["map",func():sc.map_tab=0],["map",func():sc.map_tab=1],["menu",null],["options",null],["help",null],["board",null],["cart",null],["trade",null],["mirror",func():sc.mir=0],["mirror",func():sc.mir=1],["mirror",func():sc.mir=2],["house",func():sc.house_tab=0],["house",func():sc.house_tab=1],["class",null],["new",func():sc.letters=false],["new",func():sc.letters=true;sc.nm="Robin"],["credits",func():sc.cr_t=9.],["credits",func():sc.cr_t=22.],["title",null]])
	L.append(["ench",func():
		sc.etab=1;S.parts=[]
		for p in DB.PART:S.parts.append(DB.PART[p][0])
		var C:=DB.item("chest",S.cls,6);C.id=77;S.inv.append(C);sc.sel=C])
	L.append_array([["follow",null],["perks",null],["moves",null],["quests",func():sc.qtab=2;G.feats.got={"town1":1,"m1a":1,"m1b":1,"b1":1,"set":1,"town2":1,"end_give":1}],["quests",func():sc.qtab=1],["bag",func():sc.qtab=0;G.feats.show_=[[G.feats.L[7],0.6]]],["menu",func():G.dev_on()],["map",func():sc.map_tab=2],["map",func():sc.map_tab=3],["bag",func():sc.bag_tab=0]])
	L.append_array([["forge",func():S.towns["2"]={"n":3.,"t":Time.get_unix_time_from_system()};S.tools={"hatchet":1,"pickaxe":0};S.mats.m2=3;sc.ftab=1],["help",func():sc.htab=1],["help",func():sc.htab=2],["craft",func():sc.ctab=1;sc.sel=S.wear.get("chest") if S.wear.get("chest") and DB.can_raise(S.wear.chest) else {}],["craft",func():sc.ctab=1;var N_:=DB.item("ring","",2);N_.id=901;N_.tm=3;N_.en=["study",1];S.inv.append(N_);sc.sel=N_],["forge",func():S.rare=DB.RARE.keys();sc.ftab=4;sc.rsel="cragjaw";sc.sel=S.weapons[0]],["forge",func():S.rare=DB.RARE.keys();sc.ftab=4;sc.rsel="fallen-titan"],["bag",func():var A_:=DB.item("ring","",3);A_.id=902;S.inv.append(A_);S.wear["ring1"]=DB.item("ring","",2);S.wear["ring2"]=DB.item("ring","",1);sc.equip(A_)],["closet",func():S["closet"]=[DB.item("chest","magic",2)]],["options",null]])
	var from:=int(a.get("i","0"));var n:=int(a.get("n","99"))
	for i in range(from,mini(L.size(),from+n)):
		var q=L[i];if q[1]:q[1].call()
		if q[0]=="title":G.in_game=false
		if q[0]!="house" or sc.has_method("s_house"):U.open(q[0])
		for k in int(a.get("fr","5")):await get_tree().process_frame
		if a.has("nav") and U.hot.is_empty():print("reach %02d %s has no buttons"%[i,q[0]]);continue
		if a.has("nav"):   # every button must be reachable with a stick
			var H:Array=U.hot;var seen:={};var todo:=[U._first()];seen[todo[0]]=0
			while todo.size()>0:
				var c:int=todo.pop_front()
				for d in[Vector2(0,-1),Vector2(0,1),Vector2(-1,0),Vector2(1,0)]:
					if H[c][2].has("adj") and d.x!=0.:continue
					U.focus=c;U._move(d);if not seen.has(U.focus):seen[U.focus]=seen[c]+1;todo.append(U.focus)
			var far:=0;for k in seen:far=maxi(far,seen[k])
			var no:=[];for k in H.size():if U._can(k) and not seen.has(k):no.append(H[k][0])
			print("reach %02d %s buttons %d, farthest %d steps, first %s, not reachable %s"%[i,q[0],H.size(),far,H[U._first()][0].position,no]);U.focus=-1
			continue
		if a.has("pad"):G.input.pad=true;for k in 12:await get_tree().process_frame
		await RenderingServer.frame_post_draw;snap("%02d-%s"%[i,q[0]])
	get_tree().quit()
## --test=jobs : every kind of notice board job in every area, walked and handed in
func faces()->void:   ## --test=faces [--ids=remy,bram] [--shots=3] : the pictures in the chat boxes, one row per moment
	var U:Ui=G.ui;G.enter("starbrook","plaza");G.quest.arrived();var L:Array=Array(str(a.ids).split(",")) if a.has("ids") else Ui.WHO.keys()+["you"];var n:=int(a.get("shots","3"));U.face_n=int(a.get("n","212"));U.face_size();var sz=U.face_vp.size;var im:=Image.create_empty(sz.x*L.size(),sz.y*n,false,Image.FORMAT_RGBA8)
	for i in L.size():
		U.face(L[i])
		if U.face_rig==null:continue
		for k in n:

			for f in int(a.get("gap","17")):U.face_rig.talk=0. if k==0 else 1.;U.face_rig.tick(1./60.)
			RenderingServer.render_loop_enabled=true;await get_tree().process_frame
			await RenderingServer.frame_post_draw;var q=U.face_vp.get_texture().get_image();q.convert(Image.FORMAT_RGBA8);im.blit_rect(q,Rect2i(0,0,sz.x,sz.y),Vector2i(i*sz.x,k*sz.y))
	im.save_png(a.get("pics","/tmp")+"/faces.png");print("ids ",L);get_tree().quit()
func gath()->void:   ## --test=gather --map= : chops a tree and mines a rock, a picture every few frames
	var S:=G.S;gear(int(a.get("gear","1")));G.enter(a.get("map","south_woods"),"mid");G.quest.running=true;G.god=true;S.tools={"hatchet":int(a.get("tools","6")),"pickaxe":int(a.get("tools","6"))}
	for i in 20:await get_tree().process_frame
	for e in G.enemies.duplicate():e.position=Vector3(0,0,-999)
	for tr in[true,false]:
		var L:=G.things.filter(func(t):return t.has("late") and (t.label=="Chop the tree")==tr)
		if L.is_empty():print("none");continue
		var t=L[int(a.get("i","0"))%L.size()];var side:=float(a.get("side","-1"));G.player.warp(G.world.slide(t.pos+Vector3(side*(1.05 if tr else 1.75),0,.55),Vector2(.01,0),.3));G.player.aim=(t.pos-G.player.position).normalized()
		for i in 30:await get_tree().process_frame
		print("near ",G.near.get("label","-")," at ",G.player.position.distance_to(t.pos));snap("%s-0"%("t" if tr else "r"));t.cb.call()
		for i in 175:
			await get_tree().process_frame
			if i%int(a.get("every","5"))==0:
				await RenderingServer.frame_post_draw;snap("%s-%03d"%["t" if tr else "r",i+1])
		print("mats ",S.mats.w1," ",S.mats.m1," tool '",G.player.tool,"' job ",G.player.job)
	get_tree().quit()
func jobs()->void:
	var S:=G.S;for x in 6:S.towns[str(x+1)]={"n":0.,"t":Time.get_unix_time_from_system()};S.beaten["b%d"%(x+1)]=true
	S.q=G.quest.list.size();S.lv[S.cls]=50;gear(6);G.player.refresh(true);G.player.revive();var maps=G.quest.graph.keys().filter(func(m):return G.quest.graph[m].kind=="wild")
	for m in maps:
		S.jobs=[{"id":"carry%d"%(randi()%99),"k":"carry","a":int(G.quest.graph[m].area),"map":m,"give":{"w1":1},"title":"x"},{"id":"find%d"%(randi()%99),"k":"find","a":int(G.quest.graph[m].area),"map":m,"give":{"w1":1},"title":"x"}]
		G.enter(m,"");G.quest.arrived();await get_tree().process_frame;var t0_:=G.things.filter(func(x):return x.label in["Hand over the parcel","Pick it up"]);var far:=""
		for x in t0_:
			var p:Vector3=x.pos;if G.world.path_dir(G.player.position,p)==Vector3.ZERO and p.distance_to(G.player.position)>3.:far+=" NO WAY to "+x.label
			if G.world.raw(p.x,p.z)>-.2:far+=" BLOCKED "+x.label
			G.player.warp(p)
			for k in 3:await get_tree().process_frame
			x.cb.call()
			for k in 90:
				await get_tree().process_frame
				if U_talk():G.input.fake_hit={"ok":true}
		print(m," ",t0_.size()," ok ",S.jobs.map(func(j):return j.get("ok",false)),far)
	get_tree().quit()
func U_talk()->bool:return G.ui.talk.size()>0
## --test=pad : a pretended controller
func joy(b:int,sec:=.1)->void:
	for on in [true,false]:
		var e:=InputEventJoypadButton.new();e.button_index=b;e.pressed=on;Input.parse_input_event(e);Input.flush_buffered_events()
		for i in int(sec*60.)+2:await get_tree().process_frame
func stick(ax:int,v:float,sec:=.0)->void:
	var e:=InputEventJoypadMotion.new();e.axis=ax;e.axis_value=v;Input.parse_input_event(e);Input.flush_buffered_events()
	for i in int(sec*60.)+1:await get_tree().process_frame
func padtest()->void:
	G.input.test=false;G.quest.running=true;G.enter("south_woods","mid");gear(2);G.player.refresh(true);var P:=G.player;var p:=P.position
	for i in 30:await get_tree().process_frame
	await stick(JOY_AXIS_LEFT_X,1.,1.);print("stick walks ",P.position-p," pad ",G.input.pad);await stick(JOY_AXIS_LEFT_X,.45,.5);print("gently: speed ",P.vel.length());await stick(JOY_AXIS_LEFT_X,0.,.4)
	await stick(JOY_AXIS_RIGHT_Y,-1.,.5);print("aim ",P.aim);await stick(JOY_AXIS_TRIGGER_RIGHT,1.,.15);print("attack '",P.atk,"'");await stick(JOY_AXIS_TRIGGER_RIGHT,0.,.8)
	await stick(JOY_AXIS_TRIGGER_LEFT,1.,.3);print("block ",P.blocking);await stick(JOY_AXIS_TRIGGER_LEFT,0.,.3);await stick(JOY_AXIS_RIGHT_Y,0.,.1)
	p=P.position;await joy(JOY_BUTTON_A,.05);print("dash left ",P.dash_n);P.hp=500;await joy(JOY_BUTTON_LEFT_SHOULDER,1.6);print("flask ",P.flask," health ",P.hp);await joy(JOY_BUTTON_RIGHT_SHOULDER,.05);print("special wait ",P.spec_cd)
	for i in 90:await get_tree().process_frame
	for q in [[JOY_BUTTON_START,"menu"],[JOY_BUTTON_BACK,"map"]]:
		await joy(q[0]);var s1=G.ui.screen;var f0=G.ui.focus;await joy(JOY_BUTTON_DPAD_DOWN);await joy(JOY_BUTTON_DPAD_RIGHT);var f1=G.ui.focus;await joy(JOY_BUTTON_B);print(q[1]," opens '",s1,"' focus ",f0,">",f1," closes '",G.ui.screen,"'")
	get_tree().quit()
## --test=monkey --n=4000 : presses random buttons on every screen and looks for impossible numbers
func monkey()->void:
	G.S["closet"]=[]
	seed(int(a.get("seed","1")));var U:Ui=G.ui;var S:=G.S;var sc=U.sc;for x in 6:S.towns[str(x+1)]={"n":randf()*900.,"t":Time.get_unix_time_from_system()}
	S.elems=["poison","fire","ice","lightning"];S.elem="poison";S.parts=["quill","horn","moss"];S.sparks=60;S.lv={"melee":50,"ranged":34,"magic":12};S.starless=true;S.elem2="fire";for k in S.mats:S.mats[k]=400
	G.quest.running=false;G.enter("starbrook","plaza");G.quest.arrived();G.player.refresh(true);var made:={};var pressed:={};var had:={}
	for c in ["melee","ranged","magic"]:S.inv.append(DB.boss_weapon(c,1000));S.inv.append(DB.boss_weapon(c,405,2))
	for r in int(a.get("n","3000")):
		if r%40==0:
			for k in S.mats:S.mats[k]=maxi(int(S.mats[k]),randi()%300)
			S.sparks=maxi(S.sparks,randi()%60);if r%400==0:var tw:String=DB.TOWN_MAP[randi()%6+1] if randf()<.7 else "in_home";S.house["1"]=true;G.busy=false;G.enter(tw,"");U.shut()
			for q in S.jobs:if randf()<.5:q.n=5;q.ok=true
		if U.screen=="" or randf()<.04:
			if U.talk.size()==0:U.open(["bag","craft","forge","ench","ench","cart","trade","board","mirror","mirror","house","map","options","bag","help","stand","closet","stand"][randi()%18])
		await get_tree().process_frame
		if U.talk.size()>0:
			if U.talk.has("ask"):U.picked.emit(randi()%U.talk.ask.size())
			else:G.input.fake_hit={"ok":true}
			continue
		if U.screen=="" or U.hot.size()==0:continue
		var ok:=[]
		for i in U.hot.size():if not U.hot[i][2].get("off",false):ok.append(i)
		if ok.is_empty():U.shut();continue
		var n0=U.screen;U._press(ok[randi()%ok.size()]);pressed[n0]=int(pressed.get(n0,0))+1
		if U.screen=="title" or not G.in_game:G.in_game=true;U.screen="";G.enter("starbrook","plaza")
		for k in S.mats:if int(S.mats[k])<0:print("NEGATIVE ",k," ",S.mats[k]," on ",n0);S.mats[k]=0
		if S.sparks<0:print("NEGATIVE sparks on ",n0);S.sparks=0
		var all:=[];for g in S.inv:all.append(g)
		for g in S.weapons:if g:all.append(g)
		for g in S.wear:if S.wear[g]:all.append(S.wear[g])
		all.append_array(S.get("closet",[]))
		for q in S.gear:if q!=S.cls and not S.gear[q].is_empty():all.append_array(S.gear[q].wear.values().filter(func(x):return x!=null)+S.gear[q].weapons.filter(func(x):return x!=null and int(x.t)>0))
		if S.closet.size()>20 or S.inv.size()>26:print("TOO MANY ",S.closet.size()," ",S.inv.size())
		var ids:={}
		for g in all:
			if ids.has(g.id) and g.id!=0:print("TWICE ",g," on ",n0)
			ids[g.id]=1;made[g.k+str(g.t)]=1;if int(g.get("tm",0))>5:print("TEMPER ",g)
			if g.has("en"):had["en "+str(g.en[0])]=1
			if g.get("so","")!="":had["so "+str(g.so)]=1
		if S.weapons[0]==null and S.weapons[1]==null:print("NO WEAPON after ",n0);S.weapons[0]=DB.item("weapon",S.cls,1,{"melee":"sword","ranged":"bow","magic":"wand"}[S.cls])
	print("pressed ",pressed);print("kinds of things made ",made.size()," ",had);print("stats ",S.stats," class ",S.cls," bag ",S.inv.size()," elem ",S.elem," jobs ",S.jobs.size()," house ",S.house);get_tree().quit()
# ---- a walk along places: --test=tour --at=map:spot,map:spot --towns (all saved) --talk=id
func above()->void:   ## --test=above --at=starbrook,bellridge [--far=3.9] [--tod=night]: a whole place seen from high up, without the screen on top
	for i in 6:G.S.towns[str(i+1)]={"n":400.,"t":Time.get_unix_time_from_system()}
	G.game.opt["dev"]=true;G.quest.running=true;G.stage.cam.near=-60.;G.stage.cam.far=140.;var f:=float(a.get("far","3.9"));var c:=str(a.get("mid","0,3")).split(",")
	for m in str(a.at).split(","):
		var q:=m.split(":");G.enter(q[0],"");G.busy=false
		for k in 20:await get_tree().process_frame
		G.stage.view=f;G.stage.view_to=f;G.stage._scale();G.stage.fogged=false;G.game.set_process(false);G.player.visible=false;G.ui.visible=false
		for l in G.ui.get_children():if l is CanvasLayer:l.visible=false
		G.stage.focus=Vector3(float(c[0]),0,float(c[1]))
		for k in 3:G.stage.place(0.);await get_tree().process_frame
		await RenderingServer.frame_post_draw;snap("top-"+q[0]);G.game.set_process(true);G.ui.visible=true
	get_tree().quit()
func mapshots()->void:   ## --test=mapshots --at=id,id : pictures for the map page, exactly as large as each place. bake/mapshots.sh makes all of them
	for i in 6:G.S.towns[str(i+1)]={"n":400.,"t":Time.get_unix_time_from_system()}
	G.game.opt["dev"]=true;G.quest.running=true;G.stage.cam.near=-90.;G.stage.cam.far=190.;G.game.opt["pixels"]=false
	for m in str(a.at).split(","):
		RenderingServer.render_loop_enabled=false;G.enter(m,"");G.busy=false;for k in 12:await get_tree().process_frame
		var W=G.world;var want:=minf(minf(1920./W.gw,1080./(W.gh*World.MZ)),26.);G.stage.fogged=false;G.game.set_process(false);G.player.visible=false;G.ui.visible=false
		for l in G.ui.get_children():if l is CanvasLayer:l.visible=false
		for n in G.npcs+G.enemies:if is_instance_valid(n):n.visible=false
		G.stage.focus=Vector3.ZERO;var f:=3.9
		for q in 5:
			G.stage.view=f;G.stage.view_to=f;G.stage._scale();G.stage.place(0.);await get_tree().process_frame
			var s:=(G.stage.screen(Vector3(10,0,0)).x-G.stage.screen(Vector3.ZERO).x)/10.;f*=s/want
		var o:=G.stage.screen(Vector3.ZERO);var s:=(G.stage.screen(Vector3(10,0,0)).x-o.x)/10.;RenderingServer.render_loop_enabled=true;for k in 3:await get_tree().process_frame
		await RenderingServer.frame_post_draw;snap("m-"+m);print("map %s %.4f %.2f %.2f %.1f %.1f"%[m,s,o.x,o.y,W.gw,W.gh]);G.game.set_process(true);G.ui.visible=true;G.player.visible=true
	get_tree().quit()
func tour()->void:
	for i in 6:if a.has("towns"):G.S.towns[str(i+1)]={"n":40.,"t":Time.get_unix_time_from_system()}
	for f in str(a.get("flags","")).split(",",false):G.S.flags[f]=true
	G.quest.running=true;var i:=0
	for m in str(a.at).split(","):
		var q:=m.split(":");G.enter(q[0],q[1] if q.size()>1 else "");G.busy=false;G.player.position=G.world.slide(G.player.position+Vector3(0,0,.01),Vector2(.8,.9),.4)
		for k in int(a.get("wait","50")):await get_tree().process_frame
		if a.has("talk"):
			for n in G.npcs:if n.id==a.talk:G.quest.chat(n)
			for k in 60:await get_tree().process_frame
		await RenderingServer.frame_post_draw;snap("%02d-%s-%s"%[i,q[0],q[1] if q.size()>1 else ""]);i+=1
		print("%s: %d thousand triangles, %d draws"%[m,RenderingServer.get_rendering_info(RenderingServer.RENDERING_INFO_TOTAL_PRIMITIVES_IN_FRAME)/1000,RenderingServer.get_rendering_info(RenderingServer.RENDERING_INFO_TOTAL_DRAW_CALLS_IN_FRAME)])
		if a.has("talk"):for k in 40:I_ok();await get_tree().process_frame
	get_tree().quit()
func fr(n:int)->void:
	RenderingServer.render_loop_enabled=false
	for i in n:await get_tree().process_frame
	RenderingServer.render_loop_enabled=true
	for i in 3:await get_tree().process_frame
	await RenderingServer.frame_post_draw
func feel()->void:   ## --test=feel --part=grave|cover|zoom|talk|boss|set : what came new in 1.8
	var S:=G.S;var U:Ui=G.ui;var P:=G.player;G.quest.running=true;S.towns["1"]={"n":40.,"t":Time.get_unix_time_from_system()}
	match str(a.get("part","grave")):
		"grave":
			prep("q3");G.player.refresh(true);G.enter("south_woods","mid");G.quest.arrived();await fr(20);S.mats.w1=5;G.give("w1",7);G.give("sparks",2);P.warp(G.world.slide(P.position+Vector3(4,0,2),Vector2(.01,0),.5));var m0=S.mats.duplicate();print("before ",m0.w1," ",S.sparks);P.hp=0;P.ko=true;G.player_down()
			await fr(420);print("ko: ",S.mats.w1," ",S.sparks," map ",G.map_id," graves ",S.graves," toast ",U.get("toasts"));snap("1-after")
			G.enter(S.graves[0].map,"mid");G.quest.arrived();await fr(60);snap("2-far");P.warp(G.world.slide(Vector3(S.graves[0].x-1.2,0,S.graves[0].z+.6),Vector2(.01,0),.4));await fr(40);print("near ",G.near.get("label","-"));snap("3-near");U.open("map");await fr(4);snap("4-map");U.shut();G.near.cb.call();await fr(50);snap("5-back");print("back: ",S.mats.w1," ",S.sparks," graves ",S.graves)
			for q in[["d1","x"],["d3","x"],["in_healing",""],["stag_hollow",""]]:
				if q[0]!="d1" and q[0]!="d3" and not FileAccess.file_exists("res://data/maps/%s.json"%q[0]):continue
				G.enter(q[0],"");await fr(5);G.picked={"w1":2};S.mats.w1=9;G._bury();print(q[0]," -> ",S.graves[-1] if S.graves.size()>0 else "none")
		"cover":
			G.enter(a.get("map","south_woods"),"mid");G.quest.arrived();await fr(20);var n:=0;var hid:=0;var seen_:=0;seed(3)
			for k in 400:
				var p:=P.position+Vector3(randf_range(-14,14),0,randf_range(-14,14));if G.world.raw(p.x,p.z)>-.5:continue
				G.world.hide_t=0.;G.world.look_for(p,.1);var c:=1. if G.world.hidden else 0.;G.world.hidden=false
				if c>.5:hid+=1
				else:seen_+=1
				if c>.5 and n<4:
					var o:=P.position;P.warp(p);await fr(40);snap("%d-hidden"%n);n+=1;P.warp(o)
			print("hidden ",hid," seen ",seen_)
		"zoom":
			for m in["starbrook","shrine_snow","black_pond"]:
				G.enter(m,"");G.quest.arrived();G.game.opt["view"]=1.15
				for v in[.85,1.15,1.4]:G.stage.view_to=v;await fr(70);snap("%s-%.2f"%[m,v])
		"talk":
			G.enter("starbrook","plaza");G.quest.arrived();await fr(30)
			for pad in[false,true]:
				G.input.pad=pad;G.quest.chat(G.npcs[0]);await fr(6);snap("%s-1"%pad);await fr(200);snap("%s-2"%pad);I_ok();await fr(5);I_ok()
				for k in 12:I_ok();await fr(3)
				await fr(30);snap("%s-3"%pad)
			U.talk={};G.busy=false;U.say([["remy","Which one?"],{"ask":["The first","The second"]}]);await fr(90);I_ok();await fr(5);I_ok();await fr(30);snap("ask")
		"set":
			G.enter("starbrook","plaza");G.quest.arrived();G.dev_on();await fr(10)
			for pad in[false,true]:
				G.input.pad=pad
				for q in["options","help","moves","quests"]:U.open(q);await fr(4);snap("%s-%s"%[q,pad])
				U.sc.map_tab=3;U.open("map");await fr(4);snap("bosses-%s"%pad);U.shut()
			for g in 3:G.game.opt["gfx"]=g;G.game.apply();await fr(30);snap("gfx%d"%g);print("gfx ",g," ",RenderingServer.get_rendering_info(RenderingServer.RENDERING_INFO_TOTAL_PRIMITIVES_IN_FRAME)/1000," thousand, ",RenderingServer.get_rendering_info(RenderingServer.RENDERING_INFO_TOTAL_DRAW_CALLS_IN_FRAME)," draws, size ",G.stage.vp.size)
		"boss":   # each boss comes, falls, and comes back
			G.enter("starbrook","plaza");G.dev_on();var N=G.quest.night2;var L:=[]
			for m in N.MINI:L.append([N.MINI[m][2],m])
			for i in range(1,7):L.append([N.LAIR[i],"d%d"%i])
			var part:=int(a.get("i","0"));var of:=int(a.get("of","1"))
			for i in L.size():
				if i%of!=part:continue
				var q=L[i];for hard in[false,true]:
					N.arena(q[0],q[1],hard);var out:="";G.god=true;for k in 90:await get_tree().process_frame
					out+=" (%.1f away)"%P.position.distance_to(N.dev_at)
					for w in 2:
						var b=null;P.warp(G.world.slide(P.position.move_toward(N.dev_at,4.),Vector2(.01,0),.5))
						for k in 1500:
							await get_tree().process_frame;b=G.boss
							if U.talk.size()>0:I_ok()
							if b and is_instance_valid(b) and b.st!="wait" and b.alive():break
						if b==null or not is_instance_valid(b):out+=" NOT THERE";break
						out+=" %s%s"%[b.slug,"*" if b.star else ""]
						for k in 200:
							await get_tree().process_frame
							if k==60 and w==0 and a.has("pics") and not hard:await fr(4);snap("%02d"%i)
						for k in 4000:
							if not is_instance_valid(b) or not b.alive():break
							b.immune=false;if k%30==0:b.take(b.hp*1000.+99999.,P.position)
							await get_tree().process_frame
						if is_instance_valid(b) and b.alive():out+=" (did not fall)";break
						for k in 480:
							await get_tree().process_frame
							if U.talk.size()>0:I_ok()
					print(q[1],":",out," at ",G.map_id," talk ",U.talk.size()," busy ",G.busy)
			await G.dev_off()
	get_tree().quit()
func edges()->void:   ## [--far=1.4] --test=edges --part=0 --of=4 : the view at the far edge of every open map
	if a.has("far"):G.stage.view_to=float(a.far);G.stage.view=float(a.far);G.game.opt["view"]=float(a.far)
	var n:=0
	for f in DirAccess.get_files_at("res://data/maps"):
		if not f.ends_with(".json"):continue
		var j=JSON.parse_string(FileAccess.get_file_as_string("res://data/maps/"+f))
		if not j.kind in["wild","town"]:continue
		n+=1
		if n%int(a.get("of","1"))!=int(a.get("part","0")):continue
		G.quest.running=true;G.enter(f.get_basename(),"");G.busy=false;var W=G.world;var L:=[]
		for sx in[-1.,0.,1.]:   # the farthest place you can stand at the left, in the middle and at the right
			var z:=-float(j.gh)*.5
			while z<float(j.gh)*.5:
				var hit:=false
				for k in 40:
					var x=float(j.gw)*(sx*.33+(k-20)/120.)
					if W.clear(x,z)>.5:L.append(Vector3(x,0,z));hit=true;break
				if hit:break
				z+=.5
		for i in L.size():
			for e in G.enemies:e.queue_free()
			G.enemies.clear();G.player.position=L[i];G.stage.focus=L[i]
			for k in 6:await get_tree().process_frame
			await RenderingServer.frame_post_draw;snap("%s-%d"%[f.get_basename(),i])
	get_tree().quit()
func offmap()->void:   ## --test=offmap : things that stand where nobody can walk
	for f in DirAccess.get_files_at("res://data/maps"):
		if not f.ends_with(".json"):continue
		G.quest.running=true;G.enter(f.get_basename(),"");var L:=[]
		for p in G.world.props:
			var r:float=G.world.raw(p.position.x,p.position.z);if r>-.3:L.append("%s(%d,%d r%.1f)"%[p.get_meta("n"),p.position.x,p.position.z,r])
		if L.size()>0:print(f.get_basename(),": ",", ".join(L))
	get_tree().quit()
func routes()->void:   ## --test=routes : can the player get from every exit to every other exit, and how tight is the narrowest spot
	for f in DirAccess.get_files_at("res://data/maps"):
		if not f.ends_with(".json") or (a.has("map") and f!=a.map+".json"):continue
		G.quest.running=true;G.enter(f.get_basename(),"");var W=G.world;var j:Dictionary=JSON.parse_string(FileAccess.get_file_as_string("res://data/maps/"+f));var E:Array=[]
		for x in j.exits:E.append(Vector2(x.x-x.dx*2.,x.z-x.dz*2.))
		for n in j.spots:if not str(n).begins_with("g"):E.append(Vector2(j.spots[n][0],j.spots[n][1]))
		if E.size()<2:continue
		var bad:={}
		for r in[.42,.36,.3]:
			var seen:={};var s0:=Vector2i((E[0]*4.).round());var q:=[]
			for x in range(-6,7):for y in range(-6,7):
				var c:=s0+Vector2i(x,y);if W.clear(c.x/4.,c.y/4.)>r:seen[c]=true;q.append(c)
			var i:=0
			while i<q.size():
				var c:Vector2i=q[i];i+=1
				if absf(c.x)>j.gw*2. or absf(c.y)>j.gh*2.:continue   # never past the edge of the ground
				if i%20000==0:print("  ",f," ",r," ",i," of ",q.size()," ",Time.get_ticks_msec())
				for o in[Vector2i(1,0),Vector2i(-1,0),Vector2i(0,1),Vector2i(0,-1)]:
					var n:Vector2i=c+o
					if not seen.has(n) and W.clear(n.x/4.,n.y/4.)>r:seen[n]=true;q.append(n)
			var miss:=[]
			for k in E.size():
				var ok:=false;var e:=Vector2i((E[k]*4.).round())
				for x in range(-12,13):for y in range(-12,13):if seen.has(e+Vector2i(x,y)):ok=true
				if not ok:miss.append(E[k])
			if miss.size()>0:bad[r]=miss
		print(f.get_basename()," ","ok" if bad.is_empty() else "BLOCKED "+str(bad))
	get_tree().quit()
func probe()->void:   ## --test=probe --map= --x= --z= : what blocks the ground here
	G.enter(a.map,"");var cx:=float(a.x);var cz:=float(a.z)
	for z in range(-9,10):
		var l:=""
		for x in range(-14,15):
			var r:float=G.world.raw(cx+x,cz+z);var s:float=G.world.near_solid(cx+x,cz+z,0.)[0];l+="#" if r>0. else "o" if s<.38 else "."
		print("%5.1f %s"%[cz+z,l])
	for p in G.world.props:if is_instance_valid(p) and Vector2(p.position.x-cx,p.position.z-cz).length()<12.:print(p.get_meta("n")," ",p.position)
	if a.has("tx"):
		var W=G.world;var v=W.path_dir(Vector3(cx,0,cz),Vector3(float(a.tx),0,float(a.tz)));print("dir ",v," flood ",0," here ",0," clear at target ",W.clear(float(a.tx),float(a.tz)))
		if a.has("fl"):
			for z in range(-76,76):
				var l:="";for x in range(-46,46):l+="+" if false else "#" if W.raw(x,z)>0. else "."
				print("%4d %s"%[z,l])
	get_tree().quit()
func I_ok()->void:G.input.fake_hit={"ok":true}
# ---- one room, one enemy
func arena()->void:
	G.enter(a.get("map","south_woods"),a.get("spot","mid"));G.quest.running=true;for e in G.enemies:e.queue_free()
	G.enemies.clear();var L:=[]
	for s in a.foe.split(","):L.append(G.spawn(s,G.player.position+Vector3(randf_range(-3,3),0,-6.),{"awake":true}))
	for e in L:if e is Boss:e.begin()
	stage_="arena";t0=t
func snap(n:String)->void:
	if DisplayServer.get_name()=="headless":return
	get_viewport().get_texture().get_image().save_png("%s/%s.png"%[a.get("pics","/tmp/p"),n])
func say_(s:String)->void:print("%6.1f s  %s"%[t/60.,s])
func _process(_dt:float)->void:
	if stage_=="":return
	t+=1;var P:=G.player;var I:=G.input;I.fake_move=Vector2.ZERO;I.fake={}
	if a.has("weak") and G.boss and is_instance_valid(G.boss) and not G.boss.immune:G.boss.hp=minf(G.boss.hp,G.boss.maxhp*float(a.weak))   # --weak=.6: short boss fights, to see the scene behind them
	var ev:=int(a.get("every","60"));var on_:=t>=60*int(a.get("skip","0"))   # --skip=20: no pictures for the first 20 seconds
	if a.has("pics"):RenderingServer.render_loop_enabled=on_ and (t%ev>=ev-3 or t%ev==0)
	if a.has("pics") and on_ and t%ev==0:snap("%04d"%(t/ev))
	if a.has("trace") and t%600==0:print("  trace %d s at %v goal %s atk %s foes %s"%[t/60,P.position.snapped(Vector3.ONE*.1),G.quest.marker(),P.atk,G.enemies.filter(func(e):return e.alive() and e.position.distance_to(P.position)<14.).map(func(e):return "%s %d %.0f %s"%[e.slug,e.hp,e.position.distance_to(P.position),e.st])])
	air()
	if stage_=="arena":
		if P.ko:say_("KO");finish();return
		if G.enemies.filter(func(e):return e.alive()).is_empty():say_("won with %d of %d health"%[P.hp,P.maxhp]);finish();return
		_fight(P,I);if t-t0>60*int(a.get("max","150")):say_("time over");finish()
		return
	var ob:Array=G.quest.objective();var s:="[%s] %s | %s | %s"%[G.map_id,ob[0] if ob.size()>0 else "",ob[1].replace("\n"," / ") if ob.size()>0 else "",G.quest.step_i()]
	var key:=s.split(" / ")[0]
	if key!=last:last=key;same=0;say_(s+"  lv%d hp%d/%d"%[G.lv(),P.hp,P.maxhp])
	else:same+=1
	if P.ko and busy_t==0:kos+=1;busy_t=1;say_("KO number %d by %s"%[kos,near_foe()])
	if not P.ko:busy_t=0
	if kos>int(a.get("kos","6")) or same>60*int(a.get("max","240")):say_("STUCK, pos %s, marker %s, enemies %d %s"%[P.position,G.quest.marker(),G.enemies.size(),G.enemies.map(func(e):return [e.slug,e.position,e.hp,e.st,e.stun,e.tgt,e.group.size(),G.busy,P.hp,I.fake_aim,G.world.sees(P.position,e.position)])]);finish();return
	if a.has("side") and int(G.S.side_q.i)>int(a.get("si","0")):say_("done with "+a.side+" "+a.get("si","0"));finish();return
	if a.has("until") and G.quest.past(a.until):say_("done with "+a.until);finish();return
	if a.test=="starless":
		if G.S.sl_beaten.size()>0 or G.S.stats.has("starless") or a.has("one") and G.S.sl_keys.size()>0:
			if same>150:say_("won. keys %s beaten %s bag %s second %s"%[G.S.sl_keys,G.S.sl_beaten,G.S.inv.map(func(i):return DB.iname(i)),G.S.elem2]);finish();return
	elif G.S.q>=G.quest.list.size():say_("the whole story is done");finish();return
	if t>60*int(a.get("total","6000")):say_("out of time");finish();return
	var U:Ui=G.ui
	if U.screen=="class":U.shut();U.picked.emit(DB.CLASS.find(a.get("cls","melee")));return
	if U.screen!="":
		if t%30==0:U.shut()
		return
	if not U.talk.is_empty():
		if t%4==0:
			if U.talk.has("ask"):var an:Array=str(a.get("ans","0")).split(",");U.picked.emit(int(an[mini(asked,an.size()-1)]));asked+=1
			else:I.fake_hit={"ok":true}
		return
	if G.busy or G.changing or P.ko:
		if t%20==0:I.fake_hit={"ok":true}
		return
	I.fake_hit.erase("ok");need(P)
	if t%60==0:   # the towns gather by the clock on the wall, and a person takes about three times as long as this player
		for T in G.S.towns.values():T.t=float(T.t)-3.
		var ak:=str(int(G.world.j.area))
		if G.world.j.kind=="town" and G.S.towns.has(ak):
			G.town_gather();var T:Dictionary=G.S.towns[ak];var n:=int(T.n)
			for k in["m","w"]:G.S.mats[k+ak]=int(G.S.mats[k+ak])+n
			T.n=float(T.n)-n
	if a.has("weak"):for e in G.enemies:if e is Boss and e.st!="wait" and e.hp>float(a.weak):e.hp=float(a.weak)
	var foes:=G.enemies.filter(func(e):return e.alive() and e.st in["chase","act","rest","hold","wait"] and e.position.distance_to(P.position)<13. and not e.passive)
	if foes.size()>0 and not (foes.size()==1 and foes[0].st=="wait") and not custom(P,I):_fight(P,I);acted=true
	elif not custom(P,I):_go(P,I)
	if a.has("dbg") and t%30==0:print(P.position," mv ",I.fake_move," fake ",I.fake," foes ",foes.map(func(e):return [e.slug,e.st,e.position]), " busy ",G.busy," mk ",G.quest.marker()," vel ",P.vel," lock ",P.locked," hold ",P.hold_t," haz ",G.fx.haz.map(func(h):return [h.o.k,h.o.w-h.t]))
var air_:={}
func air()->void:   ## nobody of the story may stand or walk where there is no ground
	var W=G.world
	if W==null or not is_instance_valid(W) or not W.visible or G.changing:return
	for n in G.npcs:
		if not is_instance_valid(n) or not n.visible or n.lie:continue
		var r:float=W.raw(n.position.x,n.position.z);var k:="%s %s"%[G.map_id,n.id]
		if r>.15 and (not air_.has(k) or r>air_[k]+1.):
			air_[k]=r;say_("NO GROUND %s (%s) at %.1f %.1f, %.1f outside, border %s, quest %s"%[k,n.slug,n.position.x,n.position.z,r,W.j.border,str(G.quest.cur().get("id","-"))])
func near_foe()->String:
	var e:=G.nearest(G.player.position,20.);return e.slug if e else "?"
func lesson(k:String)->void:   ## what the short quests of the story wait for
	var S:=G.S
	match k:
		"cart":G.stat("cart")
		"tools":tools_()
		"build":S.house["1"]=true
		"paint":G.stat("paint")
		"perk":S.perks[S.cls]["5"]="first"
		"board":G.quest.job_take(G.quest.board_jobs(2)[0]);G.quest.follow("")
		"elem":S.elem=S.elems[0] if S.elem!=S.elems[0] else S.elems[1];G.stat("elem")
		"socket":for i in S.wear.values():if i and i.k=="chest" and S.parts.size()>0:i.so=S.parts.pop_back()
func tools_()->void:   ## at the forge: every step of the tools that can be paid
	for k in["hatchet","pickaxe"]:if G.tool_due(k):G.ui.sc.pay(G.tool_cost(k));G.tool_up(k);say_("%s level %d"%[k,G.tool_lv(k)])
func need(P:Player)->void:   ## crafting as a sensible player would
	if t%241!=0 or not (G.world.spots.has("work") or true):return
	var S:=G.S;var c:String=S.cls;var tr:=G.tier();var sc=G.ui.sc
	if G.quest.has_meta("lesson"):lesson(str(G.quest.get_meta("lesson")))
	if G.world.j.kind!="town":return
	if G.world.spots.has("forge") and G.tool_lv("hatchet")>0:tools_()
	for k in["m","w","h","c"]:if a.has("rich"):S.mats[k+str(tr)]=maxi(200,int(S.mats[k+str(tr)]))
	if not G.quest.past("q3") or S.lv[c]<1:return
	var w=S.weapons[0]
	if w==null or int(w.t)<tr:
		var it:=DB.item("weapon",c,tr,{"melee":"sword","ranged":"bow","magic":"wand"}[c] if tr<6 else {"melee":"scythe","ranged":"crossbow","magic":"staff"}[c]);if sc.have(DB.cost(it)):sc.pay(DB.cost(it));S.weapons[0]=it;S.cur=0;say_("made "+DB.iname(it))
	w=S.weapons[0]
	if w and int(w.t)>0 and int(w.get("tm",0))<1 and sc.have({DB.main_mat(w):5}):sc.pay({DB.main_mat(w):5});w.tm=1
	if w and int(w.t)>0 and G.S.flags.has("remy_table") and not w.has("en") and sc.have({"sparks":5,DB.main_mat(w):5}):sc.pay({"sparks":5,DB.main_mat(w):5});w.en=["bite",1]
	for k in["chest","legs","helm","gloves","boots","shield"]:
		var o=S.wear.get(k)
		if o==null or int(o.t)<tr:
			var it:=DB.item(k,c,tr);if sc.have(DB.cost(it)):sc.pay(DB.cost(it));S.wear[k]=it;say_("made "+DB.iname(it))
	P.refresh()
var seen_:={}
func human(o:Object,age:float)->bool:   ## --human=.45 : somebody at the keyboard. Sees a thing that late, and overlooks one in eight
	if not a.has("human"):return true
	var k:=o.get_instance_id()
	if not seen_.has(k):seen_[k]=float(a.human)*randf_range(.75,1.35) if randf()>.12 else 99.
	return age>=seen_[k]
func danger(p:Vector3)->Haz:
	for h in G.fx.haz:
		if not human(h,h.t):continue
		if h.o.has("info") and not h.o.info.get("none",false) and not h.dead and h.t<float(h.o.w)+.05 and float(h.o.w)-h.t<(2.3 if h.o.k=="circ" and float(h.o.get("rad",1.))>3.4 else .9) and h.o.k!="wave" and h.inside(p,.55):return h
	return null
func incoming(P:Player)->Vector3:   ## sidestep a shot that would hit
	for e in G.enemies:   # close by: step around the one that is about to shoot
		if e.alive() and e.st=="act" and e.t>float(a.get("human","0")) and e.atk.get("k","")=="charge" and e.t<float(e.atk.ww)+float(e.atk.get("h",.2)):
			var q:Vector3=P.position-e.position;q.y=0;var v:Vector3=e.atk.dir;var side:=q-v*q.dot(v)
			if q.dot(v)>-.5 and q.length()<float(e.atk.len)+2. and side.length()<e.rad+.8:
				var u:=side.normalized() if side.length()>.05 else Vector3(-v.z,0,v.x)
				if G.world.clear(P.position.x+u.x*1.5,P.position.z+u.z*1.5)<.4:u=-u
				return u
		if e.alive() and e.st=="act" and e.t>float(a.get("human","0")) and e.atk.get("k","")=="bolt" and int(e.atk.get("done",0))==0:
			var q:Vector3=P.position-e.position;q.y=0
			if q.length()<6.5 and e.t>float(e.atk.ww)*(.45 if q.length()<5.5 else .8):
				var v:Vector3=e.atk.dir;var side:=q-v*q.dot(v)
				if side.length()<1.5 and q.dot(v)>0.:
					var u:=side.normalized() if side.length()>.05 else Vector3(-v.z,0,v.x)
					if G.world.clear(P.position.x+u.x,P.position.z+u.z)<.4:u=-u
					return u
	for s in G.fx.shots:
		if not s.get("foe",false) or a.has("human") and s.gone<float(s.spd)*float(a.human)*.6:continue
		var q:Vector3=P.position-s.p;q.y=0;var v:Vector3=s.dir;var al:=q.dot(v)
		if al<0. or al>float(s.spd)*.75:continue
		var side:=q-v*al
		if side.length()<.85:
			var u:=side.normalized() if side.length()>.05 else Vector3(-v.z,0,v.x)
			if G.world.clear(P.position.x+u.x,P.position.z+u.z)<.4:u=-u
			return u
	return Vector3.ZERO
func _fight(P:Player,I)->void:
	var e:Enemy=null;var d:=1e9
	for x in G.enemies:
		if x.alive() and not (x is Boss and x.fake_of):
			var l:float=x.position.distance_to(P.position)*(1. if x.st!="idle" else 3.);if x.tgt!=null:l*=1.2
			if l<d:d=l;e=x
	if e==null:return
	var q:=e.position-P.position;q.y=0;var l:=q.length();var dir:=q/maxf(l,.01);I.fake_aim=dir;var wd:Dictionary=DB.wp(G.weapon().w);var rng:float=float(wd.r)*1.4;var mv:=Vector3.ZERO;var ml:bool=wd.c=="melee"
	var h:=danger(P.position)
	if h:
		var best:=Vector3.ZERO;var bs:=-1.
		for i in 16:
			var v:=Vector3.RIGHT.rotated(Vector3.UP,i*TAU/16);var s:=0.
			for r in[1.,2.,3.,4.2]:
				var p=P.position+v*r
				if G.world.clear(p.x,p.z)<.4:break
				if danger(p)==null:s=6.-r;break
			if s>bs:bs=s;best=v
		mv=best
		if P.dash_n>0 and P.dash_t<=0. and float(h.o.w)-h.t<.45:I.fake_hit["dash"]=true
		if G.has_shield() and P.dash_n==0:I.fake["block"]=true
	else:
		var want:=rng*.75+e.rad if ml else rng*.7
		if l>want or not G.world.sees(P.position,e.position):mv=G.world.path_dir(P.position,e.position)
		elif ml and e is Boss and e.shield>0. and l<e.rad+1.6:mv=-dir
		elif not ml and l<3.4:
			mv=-dir
			for x in G.world.j.exits:if Vector2(P.position.x-x.x,P.position.z-x.z).length()<6. and mv.dot(Vector3(x.dx,0,x.dz))>.2:mv=Vector3(-dir.z,0,dir.x)
		if l<rng+e.rad+(.2 if ml else 0.):
			var gl:bool=e is Boss and (e.riposte or e.has_meta("blinking")) or e.guard>0. or (e.st=="act" and e.atk.get("k","")=="guard")
			if not gl:I.fake["attack"]=true
			if not gl and P.spec_cd<=0. and t%20==0:I.fake_hit["special"]=true
	for w in G.fx.haz:   # hide behind a pillar
		if w.o.has("cover") and e is Boss and not w.dead:
			var bp=null;var bd:=1e9
			for p in e.pillars():
				var v:Vector3=p.position-w.o.pos;v.y=0;var sp:Vector3=p.position+v.normalized()*1.15
				if G.world.clear(sp.x,sp.z)>.1 and sp.distance_to(P.position)<bd and sp.distance_to(e.center)<(7.2 if e.slug=="solmarch" else 99.):bd=sp.distance_to(P.position);bp=sp
			if bp!=null:
				var g:Vector3=bp-P.position;g.y=0;I.fake_move=Vector2.ZERO if g.length()<.15 else Vector2(g.x,g.z).normalized() if g.length()<1.5 else Vector2(G.world.path_dir(P.position,bp).x,G.world.path_dir(P.position,bp).z)
				if g.length()>.6:I.fake.erase("attack")
				if P.hp<P.maxhp*.4 and P.flask>0 and P.drink<=0.:I.fake_hit["flask"]=true
				return
	for w in G.fx.haz:   # jump over a wave
		if w.o.k=="wave" and w.t>float(w.o.w) and human(w,w.t):
			var rr:float=float(w.o.spd)*(w.t-float(w.o.w));var dd:=Vector2(w.o.pos.x-P.position.x,w.o.pos.z-P.position.z).length()
			if dd-rr>0. and dd-rr<1.3 and P.dash_n>0 and P.dash_t<=0.:I.fake_hit["dash"]=true;mv=(Vector3(w.o.pos.x,0,w.o.pos.z)-P.position).normalized()
	if h==null and t%60<int(a.get("eye","42")):
		var w=incoming(P)
		if w!=Vector3.ZERO:
			mv=w;I.fake.erase("attack")
			if P.dash_n>0 and P.dash_t<=0. and P.atk!="":I.fake_hit["dash"]=true
			if G.has_shield():I.fake["block"]=true
	if P.hp<P.maxhp*.4 and P.flask>0 and P.drink<=0.:I.fake_hit["flask"]=true
	I.fake_move=Vector2(mv.x,mv.z)
var way_:=[]
func _go(P:Player,I)->void:
	if P.job!=null:I.fake_move=Vector2.ZERO;return
	var e0:=G.nearest(P.position,30.)
	if e0 and e0.passive:_fight(P,I);return
	var m=G.quest.marker()
	if m==Vector3.INF:m=G.quest.way(G.quest.step().map) if G.quest.step().size()>0 else m
	if not G.near.is_empty() and (m==Vector3.INF or (G.near.get("node").position if G.near.has("node") and is_instance_valid(G.near.node) else G.near.get("pos",Vector3.INF)).distance_to(m)<1.8):
		used+=1;if used>12:I.fake_hit["use"]=true;used=0
	if m==Vector3.INF and G.quest.has_meta("goal") and G.world.spots.has(G.quest.get_meta("goal")):m=G.world.spot(G.quest.get_meta("goal"))
	if m==Vector3.INF:return
	var d=m-P.position;d.y=0
	if t%40==0:
		if P.position.distance_to(stuckp)<.5 and d.length()>1.6:stuck+=1
		else:stuck=0
		stuckp=P.position
	if stuck>2:side_t=30;sidev=Vector3(randf()-.5,0,randf()-.5).normalized();stuck=0
	if side_t>0:side_t-=1;I.fake_move=Vector2(sidev.x,sidev.z);return
	if d.length()<.35:return
	var v=G.world.path_dir(P.position,m) if d.length()>1.3 else d.normalized();I.fake_move=Vector2(v.x,v.z)
func custom(P:Player,I)->bool:   ## small games a marker cannot explain
	if not G.quest.guards.is_empty():return sneaky(P,I)
	if G.quest.has_meta("quietly"):
		_go(P,I)
		if G.quest.get_meta("quietly").call():I.fake_move=Vector2.ZERO;stuck=0
		return true
	if G.quest.has_meta("bot"):return G.quest.get_meta("bot").call(P,I,self)
	return false
func seen(p:Vector3,m:float)->bool:
	for g in G.quest.guards:
		if not is_instance_valid(g.n):continue
		var d:Vector3=p-g.n.position;d.y=0;var l:=d.length()
		if l<2.4 or (l<g.far+m and absf(angle_difference(atan2(d.x,d.z),g.n.rig.shown_yaw))<deg_to_rad(g.ang)*.5+.35):return true
	return false
func sneaky(P:Player,I)->bool:
	I.fake={};_go(P,I);var v:=Vector3(I.fake_move.x,0,I.fake_move.y)
	if seen(P.position+v*1.6,1.2):
		var best:=Vector3.ZERO;var bs:=-1e9 if seen(P.position,1.) else 0.
		if bs<0.:
			for i in 12:
				var q:=Vector3.RIGHT.rotated(Vector3.UP,i*TAU/12);var p:=P.position+q*2.;if G.world.clear(p.x,p.z)<.4:continue
				var s:=0. if seen(p,1.) else 5.
				for g in G.quest.guards:if is_instance_valid(g.n):s+=minf(6.,g.n.position.distance_to(p))
				if s>bs:bs=s;best=q
			I.fake={}
		I.fake_move=Vector2(best.x,best.z)
	return true
func finish()->void:
	if a.has("dump"):G.S.stamp=0;var f_:=FileAccess.open(a.dump,FileAccess.WRITE);f_.store_string(JSON.stringify(G.S));f_.close()
	stage_="";print("KOs %d, level %d, time %d s, stats %s"%[kos,G.lv(),t/60,G.S.stats]);get_tree().quit()
func alike(x,y,p:="")->String:   ## where two saves differ
	if x is Dictionary and y is Dictionary:
		for k in x:
			if k in["stamp","opt","time"]:continue
			if not y.has(k):return p+"/"+str(k)+" is gone"
			var r:=alike(x[k],y[k],p+"/"+str(k))
			if r!="":return r
		for k in y:if not x.has(k) and not k in["stamp","opt","time"]:return p+"/"+str(k)+" is new"
		return ""
	if (x is int or x is float) and (y is int or y is float) and absf(x-y)<.2:return ""
	if x is Array and y is Array and x.size()==y.size():
		for i in x.size():
			var r:=alike(x[i],y[i],p+"[%d]"%i)
			if r!="":return r
		return ""
	return "" if JSON.stringify(x)==JSON.stringify(y) else "%s: %s -> %s"%[p,JSON.stringify(x).left(80),JSON.stringify(y).left(80)]
func dev_()->void:   ## --test=dev --from=q5 --part=0 --of=2 : dev mode on, every place, off again, and the save must be as before
	var st:Dictionary=G.quest.step();G.enter(st.get("map","starbrook"),st.get("at",""));G.quest.arrived()
	for k in 30:await get_tree().process_frame
	G.busy=false;var S0:Dictionary=G.S.duplicate(true);var q0:int=G.S.q
	G.dev_on();var P:=G.player;print("dev on: level %d, skill %d, health %d, defense %s, weapon %s, places open %s"%[G.lv(),G.skill(G.S.cls),P.maxhp,G.defense(),DB.iname(G.weapon()),G.travel_no()==""])
	if a.has("save"):var j=JSON.parse_string(JSON.stringify(G.S));G.S=G.fix(j);G.S.dev=G.fix(j.dev);print("saved and read again, real level ",G.S.dev.lv)
	var L:Array=G.quest.graph.keys();var n:=0
	for i in L.size():
		if i%int(a.get("of","1"))!=int(a.get("part","0")):continue
		var m:String=L[i];G.changing=false;G.busy=false;G.quest.stop();G.go(m,"");var t0:=0
		while (G.changing or G.map_id!=m) and t0<400:t0+=1;await get_tree().process_frame
		for k in 25:await get_tree().process_frame
		if G.map_id!=m:print("  NOT reached ",m," at ",G.map_id)
		elif G.world.raw(P.position.x,P.position.z)>.2:print("  outside in ",m)
		else:n+=1
	print("places seen: %d"%n);G.quest.stop();G.changing=false;G.busy=false;G.dev_off()
	for k in 240:await get_tree().process_frame
	print("dev off: level %d, quest %d of before %d, on %s, map %s"%[G.lv(),G.S.q,q0,G.dev(),G.map_id]);var d:=alike(S0,G.S);print("the save is the same" if d=="" else "DIFFERENT "+d);get_tree().quit()
func follow_()->void:   ## --test=follow : jobs, a side quest and the story, one after the other
	G.S.side="lamplighters";G.S.q=int(G.quest.sides.lamplighters[0].from);prep(G.quest.list[G.S.q].id);G.S.flags["sides_open"]=true;G.S.side_q={"i":0,"step":0};G.S.track="side"
	for j in G.quest.board_jobs(1):var q:Dictionary=j.duplicate(true);q.map="brook_road";G.S.jobs.append(q)
	G.player.refresh(true);G.enter("starbrook","plaza");G.quest.arrived()
	for k in 60:await get_tree().process_frame
	for i in 7:
		var ob:Array=G.quest.objective();var mk:Vector3=G.quest.marker();print("%s | %s | %s | mark %s"%[G.quest.active(),ob[0] if ob.size() else "-",ob[1] if ob.size() else "-",mk]);var T_:Array=G.quest.taken();var i_:=0;for w in T_.size():if T_[w].id==G.quest.active():i_=w
		G.quest.follow(T_[(i_+1)%T_.size()].id)
		for k in 90:await get_tree().process_frame
	G.enter("brook_road","cross");G.quest.arrived();G.quest.follow("job:hunt1")
	for k in 60:await get_tree().process_frame
	print("in the woods: ",G.quest.objective()," ",G.quest.marker());G.S.jobs[0].n=5;print("done: ",G.quest.objective());G.enter("starbrook","plaza");G.quest.arrived();print("board at ",G.quest.marker()," ",G.world.spot("board"));G.quest.job_done(G.S.jobs[0]);print("after: ",G.quest.active()," ",G.quest.objective());get_tree().quit()

func looks()->void:   ## --test=looks --part=orbs|weapon|special|home [--cls --wpn=sword|boss --el=fire] : what came new in 1.9
	var S:=G.S;var U:Ui=G.ui;var P:=G.player;G.quest.running=true;S.towns["1"]={"n":40.,"t":Time.get_unix_time_from_system()}
	match str(a.get("part","orbs")):
		"orbs":
			G.enter(a.get("map","starbrook"),"plaza");await fr(20);G.game.opt["view"]=.85;P.visible=false;var L:=["ffd070","70d8ff","b880ff","9ffcff","ff5ac8","ffe08a"]
			for k in int(a.get("shots","3")):
				for s in G.fx.shots:s.node.queue_free()
				G.fx.shots.clear();var o:=P.position+Vector3(-5.,1.,-3.)
				for i in 6:
					var n:=G.fx.orb(Color.html(L[i]),.32);n.position=o+Vector3(i*2.,0,0);G.fx.shape(n,i+1,.32,Vector3(1,0,0).rotated(Vector3.UP,k*.9))
				for i in 8:
					var c:Color=[Color("ff9a3a"),Color("c8d8e8"),Color("8fd05a"),Color("e0d8ff"),Color("b45aff"),Color("b8f070"),Color("ffd84a"),Color("8fd8c0")][i];var n:=G.fx.orb(c,.32);n.position=o+Vector3(i*1.8,0,3.4);G.fx.shape(n,10+i,.32,Vector3(1,0,0).rotated(Vector3.UP,k*.9))
				var old:=G.fx.orb(Color("ffd070"),.32);old.position=o+Vector3(10.6,0,0)
				await fr(14);snap("orbs%d"%k);for n in G.fx.get_children():if n is MeshInstance3D and n.mesh is QuadMesh:n.queue_free()
		"weapon","special":
			G.enter(a.get("map","south_woods"),"mid");await fr(20);S.kills[S.cls]=100;S.lv[S.cls]=50;if a.has("gear"):gear(int(a.gear))
			var w:String=a.get("wpn","sword");S.weapons[0]=G.dev_item("weapon",S.cls,int(a.get("tier","4")),w) if w!="boss" else DB.boss_weapon(S.cls,int(a.get("num","1000")));S.cur=0;S.elem=a.get("el","");P.refresh(true)
			G.game.opt["view"]=.85;G.stage.view_to=.85;P.warp(P.position);var e:=G.spawn("briar-boar",P.position+Vector3(2.6,0,.4));e.hp=1e6;e.maxhp=1e6;e.stun=99.;await fr(40);P.aim=Vector3(1,0,.1);snap("a-still")
			if a.part=="weapon":
				P.buf=.2;P._attack();for i in 9:await fr(4);snap("b-hit%d"%i)
			else:
				P._special();for i in 14:await fr(4);snap("c-sp%02d"%i)
		"decor":
			for m in str(a.get("maps","south_woods")).split(","):
				G.enter(m,"mid");await fr(20);P.visible=false;var L:Array=str(a.names).split(",");var o:=P.position
				for q in G.world.props.duplicate():if q.position.distance_to(o)<14.:G.world.drop_prop(q)
				for i in L.size():G.world.prop(L[i],o.x-8.4+(i%int(a.get("cols","7")))*float(a.get("dx","2.8")),o.z-3.6+(i/int(a.get("cols","7")))*float(a.get("dz","3.4")),0.,1.)
				await fr(20);snap("dec-"+m)
		"screens":   # quests, the enchanting page, the small map, the health bar
			S.q=7;S.flags["sides_open"]=true;for j in G.quest.board_jobs(1):var q_:Dictionary=j.duplicate(true);q_.map="brook_road";S.jobs.append(q_)
			S.q=G.quest.find_q("q6");S.lv[S.cls]=int(a.get("lv","30"));gear(int(a.get("tier","3")));P.refresh(true);G.enter(a.get("map","brook_road"),"mid");await fr(50);P.hp=P.maxhp*.64;await fr(30);snap("s1-play");P.hp=P.maxhp*.31;await fr(9);snap("s2-hit");await fr(20);P.hp=P.maxhp*.2;await fr(16);snap("s3-low")
			U.open("follow");await fr(6);snap("s4-follow");U.shut();U.open("quests");await fr(6);snap("s5-quests");U.sc.qsel=str(G.quest.taken()[-1].id);await fr(4);snap("s6-quests");U.shut()
			U.sc.map_tab=0;U.open("map");await fr(6);snap("s7-map");U.shut();S.flags["table"]=true;S.sparks=99;U.sc.etab=0;U.open("ench");U.sc.sel=S.weapons[0];await fr(6);snap("s8-ench");U.shut();G.quest.running=false;print(G.quest.hints())
		"tele":   # travel by light, and the elements
			S.lv[S.cls]=35;gear(4);S.elems=["poison","ice","fire","lightning"];S.elem=str(a.get("el","lightning"));P.refresh(true);G.enter("south_woods","mid");await fr(50);for q_ in G.enemies.duplicate():q_.queue_free()
			G.enemies.clear();P.warp(P.position);for i in 4:var e:=G.spawn("briar-boar",P.position+Vector3(1.6+(i%2)*1.6,0,-1.6+i*1.1));e.maxhp=1e5;e.hp=1e5;e.stun=99.
			P.aim=Vector3(1,0,0);await fr(10)
			for i in 4:P.buf=.2;P._attack();await fr(9);snap("e%d"%i);await fr(24)
			G.enemies.map(func(e):e.queue_free());G.enemies.clear();P.fight_t=99.;print("travel: '",G.travel_no(),"'");await fr(60);G.go_home()
			for i in 16:await fr(7);snap("t%02d-%s"%[i,G.map_id])
			await fr(60);print("now ",G.map_id," busy ",G.busy);U.sc.map_tab=1;U.open("map");await fr(6);snap("z-map")
		"saves":   # an older save lands at the same quest as before
			var old:Array=G.quest.list.filter(func(c):return not c.id in G.Lessons.IDS);var bad:=0
			for i in old.size()+1:
				for st in (old[i].steps.size() if i<old.size() else 1):
					var j:={"ver":1,"q":i,"step":st};G.Lessons.move_save(j,G.quest.list);var now:String=G.quest.list[int(j.q)].id if int(j.q)<G.quest.list.size() else "end";var was:String=old[i].id if i<old.size() else "end"
					if now!=was or int(j.step)!=st:print(was," step ",st," -> ",now," step ",j.step);bad+=1
			print("moved: ",bad," of ",old.size())
			if a.has("file"):var j=JSON.parse_string(FileAccess.get_file_as_string(a.file));print("before: q %s step %s"%[j.q,j.step]);j=G.fix(j);print("after: q %d %s step %d"%[j.q,G.quest.list[j.q].id if j.q<G.quest.list.size() else "end",j.step]);G.S.merge(j,true);G.enter(j.get("map","starbrook"),"");G.quest.arrived();for i_ in 60:await get_tree().process_frame
			print(G.quest.objective())
		"speed":   # how long the game thinks per picture, and which part of it (run without a screen)
			for m in str(a.get("maps","starbrook,south_woods,bellridge,afterglow,garden")).split(","):
				G.enter(m,"");for i_ in 90:await get_tree().process_frame
				var r:=[];var nodes:=0;for x in G.world.get_children():nodes+=1
				for k in 4:
					G.ui.C.visible=k!=1;G.npcs.map(func(n):n.process_mode=Node.PROCESS_MODE_INHERIT if k!=2 else Node.PROCESS_MODE_DISABLED);G.world.process_mode=Node.PROCESS_MODE_INHERIT if k!=3 else Node.PROCESS_MODE_DISABLED
					var t0:=Time.get_ticks_usec();for i_ in 240:await get_tree().process_frame
					r.append("%.2f"%((Time.get_ticks_usec()-t0)/240000.))
				G.world.process_mode=Node.PROCESS_MODE_INHERIT;print("%-12s ms a picture: all %s, no screen %s, no people %s, no world %s; %d nodes, %d people, %d enemies"%[m,r[0],r[1],r[2],r[3],nodes,G.npcs.size(),G.enemies.size()])
		"flora":
			for m in str(a.get("maps","south_woods,camps")).split(","):
				G.enter(m,"");await fr(20);var n:=0
				for x in G.world.get_children():
					if x is Gatherable and (n==0 and x.tree or n==1 and not x.tree):
						n+=1;P.warp(G.world.slide(x.position+Vector3(-1.6,0,1.2),Vector2(.01,0),.4));await fr(66);snap("%s-%d"%[m,n])
				G.enter(m,"mid");await fr(60);snap(m+"-mid")
		"maps":
			S.towns={"1":{"n":640.,"t":Time.get_unix_time_from_system()},"2":{"n":0.,"t":Time.get_unix_time_from_system()}}
			for m in str(a.get("maps","starbrook,north_road,in_home")).split(","):
				var t0:=Time.get_ticks_usec();Ui.map_c=[];Ui.map_tex(m);print("load ",m," ",(Time.get_ticks_usec()-t0)/1000," ms")
				G.enter(m,"plaza" if G.quest.graph[m].kind=="town" else "");await fr(50);G.ui.sc.map_tab=0;G.ui.open("map");await fr(6);snap(m);G.ui.sc.mv.z=2.8;await fr(4);snap(m+"-z");G.ui.shut();await fr(4);snap(m+"-mini")
			G.ui.sc.map_tab=1;G.ui.open("map");await fr(6);snap("land");G.ui.sc.mv.z=2.2;await fr(4);snap("land-z");G.ui.sc.mv.z=4.5;await fr(4);snap("land-zz")
		"rooms":
			for m in str(a.get("maps","in_home,in_shop1,in_heal")).split(","):
				S.house={"1":true};S.towns["1"].n=float(a.get("cart","640"));G.enter(m,"in" if m.begins_with("in") else "plaza");await fr(50);snap(m)
				if not m.begins_with("in"):P.warp(G.world.slide(Vector3(7,0,-4.6),Vector2(.01,0),.4));await fr(70);snap(m+"-e");P.warp(G.world.slide(Vector3(-9,0,-5),Vector2(.01,0),.4));await fr(300);snap(m+"-w")
		"acc":   # the rings and necklaces of all six tiers in the bag, and one of each at the work table
			var t0:=int(a.get("tier","6"));gear(t0);S.inv=[];G.enter("starbrook","plaza");await fr(20)
			for i in range(1,7):S.inv.append(DB.item("ring","",i));S.inv.append(DB.item("neck","",i))
			S.wear.cape=DB.item("cape","",t0);S.wear.neck=DB.item("neck","",t0);S.wear.ring1=DB.item("ring","",t0);S.wear.ring2=DB.item("ring","",maxi(1,t0-1));P.refresh(true)
			for k in S.mats:S.mats[k]=120
			U.sc.bag_tab=0;U.open("bag");await fr(8);snap("bag");U.shut();S.wear.erase("ring1");S.wear.erase("neck");U.open("bag");await fr(8);snap("bag-empty");U.shut()
			U.sc.ctab=0;U.sc.cset=S.cls;U.sc.ct=t0;U.sc.sel=DB.item("neck","",t0);U.open("craft");await fr(8);snap("craft-neck");U.sc.sel=DB.item("ring","",t0);await fr(8);snap("craft-ring");U.shut()
		"bagpage":   # the bag of each class with good gear, for the board: --cls
			G.enter("starbrook","plaza");G.quest.running=true;var c:String=S.cls;S.lv[c]=49;gear(5);var kind:String={"melee":"sword","ranged":"bow","magic":"wand"}[c];S.wear.cape=DB.item("cape","",5);S.wear.neck=DB.item("neck","",5);S.wear.ring1=DB.item("ring","",5);S.wear.ring2=DB.item("ring","",4);S.weapons=[DB.item("weapon",c,5,kind),DB.item("weapon",c,5,{"melee":"dagger","ranged":"slingshot","magic":"tome"}[c])];S.weapons[0].tm=3;S.cur=0;S.elem="ice";S.elems=["ice"]
			S.inv=[DB.item("weapon",c,6,kind),DB.item("helm",c,6),DB.item("chest",c,6),DB.item("boots",c,6),DB.item("ring","",6),DB.item("neck","",3),DB.item("cape","",4),DB.item("gloves",c,4),DB.item("shield",c,3)];S.look.hair={"melee":"spiky","ranged":"short","magic":"long"}[c] if a.has("hair") else S.look.hair;P.refresh(true);await fr(30);U.sc.bag_tab=0;U.open("bag");await fr(24);snap("bag-"+c)
		"make":   # the creation page and the mirror for each body
			for b in ["neither","man","woman"]:
				U.sc.naming=true;U.sc.nm="Robin";U.sc.nlook.body=b;U.sc.nlook.style=U.sc.HAIR0[b];U.sc.nlook.beard=a.get("beard","none");U.open("new");await fr(8);snap("m1-"+b);U.sc.naming=false
				U.shut();S.look=U.sc.nlook.duplicate();gear(int(a.get("tier","3")));P.refresh(true);G.enter("starbrook","plaza");await fr(20);U.sc.mir=0;U.open("mirror");await fr(8);snap("m2-"+b);U.shut();U.open("bag");await fr(8);snap("m3-"+b);U.shut()
		"run":   # capes and coats while running, seen from four sides
			S.look.body=a.get("body","woman");S.look.beard=a.get("beard","none");G.enter("starbrook","plaza");G.quest.running=true
			for tr in str(a.get("tiers","1,2,3")).split(","):
				gear(int(tr));S.lv[S.cls]=int(tr)*8;if a.has("bare"):S.wear.erase("helm")
				S.wear["cape"]=DB.item("cape","",int(tr));P.refresh(true);P.warp(P.position);await fr(6);G.game.opt["view"]=.7;G.stage.view_to=.7;var i:=0
				for d in [Vector2(1,0),Vector2(0,-1),Vector2(-1,0),Vector2(0,1)]:
					i+=1;for k in 20:G.input.fake_move=d;await get_tree().process_frame
					for k in 1:G.input.fake_move=d;await fr(1);snap("r%s-%d"%[tr,i])
				G.input.fake_move=Vector2.ZERO
		"grip":   # both hands on every weapon, up close: --cls --kinds=staff,wand --tier= [--gear=2] : standing, walking, in the middle of an attack
			G.enter(a.get("map","starbrook"),"plaza");await fr(10);S.kills[S.cls]=100;S.lv[S.cls]=50;gear(int(a.get("gear","2")));G.ui.visible=false;G.quest.running=true;var z:=float(a.get("zoom",".34"))
			if a.has("try"):   # --try=x,y,z,dx,dy,dz,nx,ny,nz,turn : a pose to look at
				var q:PackedFloat64Array=str(a["try"]).split_floats(",");Moves.over=Moves.k(0,Vector3(q[0],q[1],q[2]),Vector3(q[3],q[4],q[5]),Vector3(q[6],q[7],q[8]),Vector3(8.6,0,4),q[9])
			for w in str(a.kinds).split(","):
				S.weapons[0]=G.dev_item("weapon",S.cls,int(a.get("tier","4")),w);S.cur=0;S.elem="";S.wear.erase("shield");P.refresh(true);P.warp(P.position);G.game.opt["view"]=z;G.stage.view=z;G.stage.view_to=z;G.stage._scale();G.stage.lift=.75
				for d in [Vector3(0,0,1),Vector3(1,0,.55),Vector3(-1,0,.55)]:
					P.aim=d.normalized();P.yaw=atan2(d.x,d.z);await fr(30);snap("%s-0%d"%[w,int(d.x+2)])
				for k in int(a.get("walk","26")):G.input.fake_move=Vector2(1,.25);await get_tree().process_frame
				G.stage.focus=P.position;G.stage.place(0.);await fr(1);snap(w+"-1walk");G.input.fake_move=Vector2.ZERO;await fr(24);P.aim=Vector3(.8,0,.6);P.buf=.2;P._attack();for h in int(a.get("hits","1")):await fr(int(a.get("gap","9")));G.stage.focus=P.position;G.stage.place(0.);await RenderingServer.frame_post_draw;snap(w+"-2hit%d"%h)
				await fr(40)
		"rail":   # walks against both railings of every bridge, and says how close the hero gets: --cls [--gear=6]
			for b in [["starbrook",-16.4,-5.],["brook_road",-35.6,4.]]:
				G.enter(b[0],"");await fr(10);gear(int(a.get("gear","6")));S.wear["cape"]=DB.item("cape","",6);S.lv[S.cls]=50;P.refresh(true);G.ui.visible=false;G.quest.running=true;var i:=0;G.game.opt["view"]=.5;G.stage.view=.5;G.stage.view_to=.5;G.stage._scale()
				for d in[Vector2(0,1),Vector2(0,-1),Vector2(.7,.7),Vector2(-.7,-.7),Vector2(-1,.3),Vector2(1,-.3)]:
					P.warp(Vector3(b[1],0,b[2]));var lo:=P.position;var hi:=P.position
					for k in 56:
						G.input.fake_move=d;await get_tree().process_frame
						if absf(P.position.x-b[1])<3.4:lo=lo.min(P.position);hi=hi.max(P.position)
						if k==30:await RenderingServer.frame_post_draw;snap("%s-%d"%[b[0],i])
					G.input.fake_move=Vector2.ZERO;print("%s %s z from %.2f to %.2f, ends at %.2f %.2f"%[b[0],d,lo.z-b[2],hi.z-b[2],P.position.x-b[1],P.position.z-b[2]]);i+=1
		"flow":   # the cape while standing, walking, turning, stopping and rolling: --cls --tier --gear
			G.enter(a.get("map","starbrook"),"plaza");await fr(10);gear(int(a.get("gear","3")));S.wear["cape"]=DB.item("cape","",int(a.get("tier","3")));S.lv[S.cls]=40;P.refresh(true);G.ui.visible=false;G.quest.running=true;var z:=float(a.get("zoom",".5"));P.warp(P.position);G.game.opt["view"]=z;G.stage.view=z;G.stage.view_to=z;G.stage._scale();G.stage.lift=.75;var n:=0
			for step in [[Vector2.ZERO,8],[Vector2(1,0),40],[Vector2(0,-1),22],[Vector2(-1,0),28],[Vector2.ZERO,32]]:
				for k in int(step[1]):
					G.input.fake_move=step[0];await get_tree().process_frame
					if k%4==3:G.stage.focus=P.position;G.stage.place(0.);await RenderingServer.frame_post_draw;snap("f%03d"%n);n+=1
			for d in [Vector2(1,0),Vector2(0,1)]:   # and two rolls
				for k in 12:G.input.fake_move=d;await get_tree().process_frame
				G.input.fake_hit["dash"]=true
				for k in 48:
					G.input.fake_move=d if k<30 else Vector2.ZERO;await get_tree().process_frame
					if k%4==3:G.stage.focus=P.position;G.stage.place(0.);await RenderingServer.frame_post_draw;snap("r%03d"%n);n+=1
			G.input.fake_move=Vector2.ZERO
		"moves":   # the big moves step by step: --foes=solmarch:d5:Z,skyrend:arena_island:mid [--steps=12 --gap=18 --basic=1]
			for f in str(a.foes).split(","):
				var q:PackedStringArray=f.split(":");G.enter(q[1],"");await fr(10);var c:Vector3=G.world.spot(q[2]);gear(int(a.get("gear","5")));P.refresh(true);P.warp(c+Vector3(-3.4,0,2.6)*float(a.get("far","1")));G.ui.visible=false;G.quest.running=true
				for e in G.enemies:e.queue_free()
				G.enemies.clear();var b:=G.spawn(q[0],c,{"awake":true});b.maxhp=1e6;b.hp=4e5 if a.has("late") else 1e6;if b is Boss:b.begin();b.mt=.1 if not a.has("basic") else 99.
				for i in int(a.get("steps","12")):
					for k in int(a.get("gap","18")):P.hp=P.maxhp;G.stage.focus=c;await get_tree().process_frame
					await RenderingServer.frame_post_draw;snap("%s-%02d"%[q[0],i])
		"foes":
			G.enter(a.get("map","south_woods"),"mid");await fr(20);G.game.opt["view"]=.7;G.stage.view_to=.7;var o:=P.position;P.visible=false;var L:Array=str(a.names).split(",")
			for i in L.size():var e:=G.spawn(L[i],o+Vector3(-3.+i*3.,0,0));e.maxhp=1e6;e.hp=1e6;e.stun=99.
			await fr(50);snap("f")
		"spiders":   # the weavers as spiders, cats and blobs, switched while they stand there: --map=, also the portrait, the bag and the hat
			G.game.opt["spiders"]=0;G.game.apply();G.enter(a.get("map","great_loom"),"mid");await fr(20);G.game.opt["view"]=.7;G.stage.view_to=.7;var o:=P.position;var E:=[]
			for e in G.enemies.duplicate():if is_instance_valid(e):e.queue_free()
			G.enemies.clear();await fr(4)
			for q in[["silkweaver",Vector3(-2.6,0,-1.4)],["loom-mother",Vector3(.6,0,-3.)],["silkweaver",Vector3(3.6,0,-1.4)]]:var e:=G.spawn(q[0],o+q[1]);e.maxhp=1e6;e.hp=1e6;e.stun=99.;e.yaw=.3;e.rig.yaw=.3;e.rig.shown_yaw=.3;E.append(e)
			for i in 3:
				U.shut();P.visible=true;await fr(4);G.game.opt["spiders"]=i;G.game.apply();await fr(30);snap("%d-a"%i)
				U.say([["loom","You put my picture back together."]]);await fr(60);snap("%d-b-talk"%i);U.talk={};U.face_off();G.busy=false;await fr(4)
				E[0].hurt_test() if E[0].has_method("hurt_test") else P.strike(E[0],1.,{});await fr(6);snap("%d-c-hit"%i);U.open("bag");await fr(8);snap("%d-d-bag"%i);U.shut();print(i," ",DB.spider_word()," ",DB.spider_word(true)," ",E[0].rig.shown_as," size ",E[1].rig.scale)
		"folk":   # everybody of one map, up close
			for m in str(a.get("maps","starbrook")).split(","):
				G.enter(m,"plaza");G.quest.arrived();await fr(20);G.game.opt["view"]=.75;G.stage.view_to=.75;P.visible=false;var k:=0
				for n in G.npcs.duplicate():
					if is_instance_valid(n) and k<int(a.get("max","8")):k+=1;P.warp(n.position+Vector3(0,0,.1));G.quest.chat(n);await fr(40);I_ok();await fr(8);snap("%s-%d"%[m,k]);U.talk={};G.busy=false;await fr(4)
		"room":   # your house with everything built, from outside and inside
			S.name="Dale";U.visible=not a.has("noui")
			if not a.has("bare"):
				for b in 6:S.house[str(b+1)]=true;S.beaten["b%d"%(b+1)]=true
				S.elems=["ice"];S.flags.ench=true
			G.enter("starbrook","door_home");await fr(30);G.game.opt["view"]=.8;G.stage.view_to=.8;await fr(40);snap("1-house");G.enter("in_home","in");await fr(30);G.game.opt["view"]=float(a.get("view","1.15"));G.stage.view_to=float(a.get("view","1.15"));P.warp(Vector3(float(a.get("px","0")),0,float(a.get("pz","1.5"))));await fr(50);snap("2-in")
		"wolf":   # the old wolf's pack chases the Collectors down the road
			prep("r3");G.enter("wolf_slope","mid");await fr(10);G.quest.running=true;var t3:RefCounted=G.quest.holders[1];P.warp(t3.walkable(G.world.spot("wolf")+Vector3(1.6,0,2.4)));for e in G.enemies.duplicate():e.queue_free()
			G.enemies.clear();var w_:Vector3=t3.walkable("wolf");var pk:=[];for i in 4:pk.append(G.quest.npc("bloodmane-wolf","pack%d"%i,t3.walkable(w_+[Vector3(4,0,-3.9),Vector3(-4.7,0,3.4),Vector3(-5.8,0,-2.2),Vector3.ZERO][i]),0.))
			t3.wolf_off(w_,pk)
			for i in int(a.get("shots","30")):
				for k in int(a.get("gap","18")):
					if k%4==0:I_ok()
					await get_tree().process_frame
				air();await RenderingServer.frame_post_draw;snap("w%02d"%i)
		"road":   # the families who come along the lit road
			G.enter("light_wall","start");await fr(10);G.quest.running=true;var sd:RefCounted=G.quest.holders.filter(func(h):return h.has_method("_folk"))[0]
			for sp_ in["start","t2","low"]:
				P.warp(sd.walkable(G.world.spot(sp_)+Vector3(1.6,0,.5)));for e in G.enemies.duplicate():e.queue_free()
				G.enemies.clear();RenderingServer.render_loop_enabled=false;await fr(20);sd._folk(P.position,["start","t1","t2","t3","boss","low"])   # needs --fixed-fps
				for i in 3:RenderingServer.render_loop_enabled=false;await fr(90);RenderingServer.render_loop_enabled=true;await fr(5);snap("%s%d"%[sp_,i])
				for k in 5:G.quest.bye(G.quest.get_npc("wk%d"%k))
		"words":   # the longest lines of the story in the speech box
			G.enter("starbrook","plaza");await fr(20);var all:=[]
			for f_ in["story1","story2","story3","story4","story5","story6","sides"]:
				var rx:=RegEx.create_from_string("\"([a-z0-9]*\\|[^\"]*)\"")
				for m_ in rx.search_all(FileAccess.get_file_as_string("res://scripts/%s.gd"%f_)):all.append(m_.get_string(1))
			all.sort_custom(func(x,y):return x.length()>y.length())
			for i in 4:G.S.opt["bigtext"]=i%2==1;G.quest.say([all[i]]);await fr(20);U.talk.n=999;await fr(20);snap("words%d"%i);U.talk={};G.busy=false;await fr(4)
		"spar":   # the fight at the two camps, picture by picture
			G.enter("camps","start");await fr(10);G.quest.running=true;G.ui.visible=false;var m:Vector3=G.world.slide(G.world.spot("mid"),Vector2(.01,0),.45);P.warp(G.world.slide(m+Vector3(0,0,4.5),Vector2(.01,0),.4));var z:=float(a.get("zoom",".7"));G.game.opt["view"]=z;G.stage.view=z;G.stage.view_to=z;G.stage._scale();for e in G.enemies.duplicate():e.queue_free()
			G.enemies.clear();var t0:RefCounted=G.quest.holders[1];var n:=[];for q_ in[["collector","ca",-3.2,1.7],["collector","cb",1.4,-1.5],["collector","cc",-1.7,-2.3],["voidsteel-knight","va",-1.2,1.7],["voidsteel-knight","vb",3.4,-1.5]]:n.append(G.quest.npc(q_[0],q_[1],t0.walkable(m+Vector3(q_[2],0,q_[3])),0.))
			var sp:=Spar.new(G.quest,[true]);sp.pair(n[0],n[3],t0.walkable(m+Vector3(-2.2,0,1.7)),.1);sp.pair(n[1],n[4],t0.walkable(m+Vector3(2.4,0,-1.5)),1.);sp.fan(n[2],m)
			for i in int(a.get("shots","30")):
				for k in int(a.get("gap","5")):G.stage.focus=m;await get_tree().process_frame
				await RenderingServer.frame_post_draw;snap("sp%02d"%i)
		"home":
			S.name="Dale";G.enter("starbrook","plaza");await fr(20);S["home"]={"roof":a.get("roof","blue"),"door":"red","banner":"gold"};G.enter("starbrook","door_home");await fr(40);snap("1-house");P.warp(P.position+Vector3(5,0,3));await fr(60);snap("2-side");U.open("map");await fr(4);snap("3-map");U.shut();await fr(4)
			U.sc.house_tab=1;U.open("house");await fr(6);snap("4-colors");U.open("menu");await fr(4);snap("5-menu");U.shut();G.enter("south_woods","mid");await fr(20);var p0:=P.position;G.go_home();await fr(120);print("home: ",G.map_id," back ",S.get("back"));snap("6-home");U.open("map");await fr(4);snap("7-map");U.shut();G.go_home();await fr(120);print("back: ",G.map_id," off by ",P.position.distance_to(p0));snap("8-back")
	get_tree().quit()

## does every enchantment do what it says? Each one is measured without and with rank 3
func ench_()->void:
	S_=G.S;var P:=G.player;G.quest.running=true;S_.lv[S_.cls]=30;S_.elem="ice";gear(4);G.enter("south_woods","mid");for i_ in 20:await get_tree().process_frame
	pass;P.refresh(true);var bad:=0;print("start")
	var foe:=func(share:float,n:="briar-boar")->Enemy:
		for e in G.enemies.duplicate():if is_instance_valid(e):e.queue_free()
		G.enemies.clear();var e:=G.spawn(n,P.position+Vector3(1.2,0,0),{"awake":true});e.maxhp=1e6;e.hp=1e6*share;return e
	var dmg:=func(share:float,o:={},nh:=1,pre:=Callable(),n:="briar-boar")->float:
		var e:Enemy=foe.call(share,n);P.hits25=nh-1;P.hp=P.maxhp;P.cloak=false;P.helping=0.;P.streak=0;P.hitback=false;P.haze=false;P.curse=0;P.grudge=0.
		if pre.is_valid():pre.call()
		var h:=e.hp;P.strike(e,1.,o);return h-e.hp
	var hurt:=func(i:Dictionary,pre:=Callable(),share:=1.)->float:
		var e:Enemy=foe.call(.5);P.hp=P.maxhp*share;P.since_d=9.;P.blocking=false;P.ghost=0.;P.dash_t=0.;P.got25=0;P.fight_shield=0.;P.once={};P.fight_t=0.;P.held_safe=0.;P.hold_t=0.;P.knock=Vector3.ZERO
		if pre.is_valid():pre.call()
		var h:=P.hp;P.take({"d":300.,"c":"melee","m":1.,"src":e}.merged(i,true),e.position);return h-P.hp
	var bl:=func():P.blocking=true;P.yaw=PI*.5
	var M:={"bite":func():return dmg.call(.5),"start":func():return dmg.call(.9),"close":func():return dmg.call(.2),"charm":func():return dmg.call(.5,{},10),"showy":func():return dmg.call(.5,{"spec":true}),"game":func():return dmg.call(.5,{},1,Callable(),"mossback-toad"),
	"quick":func():var e:Enemy=foe.call(.5);S_.elem="poison";P.strike(e,1.);S_.elem="ice";return e.burn[0].dps*3.,"treat":func():var e:Enemy=foe.call(.5);P.hp=10.;G.foe_beaten(e);return P.hp-10.,"chill":func():var e:Enemy=foe.call(.5);P.hits25=9;P.strike(e,1.);return e.slow,"long":func():return P.mods.reach,
	"pad":func():return G.defense().melee,"heart":func():return P.maxhp,"echo":func():P.spec_cd=0.;P.atk="";P._special();return P.spec_cd,"clear":func():
		var n:=0
		for i in 300:
			P.haze=false;P.curse=0;hurt.call({"fx":"haze"});if P.haze:n+=1
		return float(n),
	"study":func():
		var c:String=S_.cls;S_.pts[c]=0;S_.lv[c]=30;var tot:=0.
		for i in 300:var b:float=S_.pts[c]+100*S_.lv[c];G.points(5);tot+=S_.pts[c]+100*S_.lv[c]-b;S_.lv[c]=30
		return tot,
	"thorny":func():hurt.call({});return 5e5-G.enemies[0].hp,"coat":func():return hurt.call({"big":true}),"rest":func():P.fight_t=9.;P.hp=100.;return -1.,"march":func():return -1.,"loose":func():P.held_safe=0.;P.ghost=0.;P.hold(2.);return P.hold_t,"firm":func():hurt.call({"big":true});return P.knock.length(),
	"nimble":func():P.quick=0.;return P.speed() if P.has_method("speed") else -1.,"steady":func():P.drink=0.;P.flask=3;P.hp=10.;P._flask();var d:=P.drink;P.drink=0.;return d,"neat":func():return P.en("neat"),"heel":func():return G.dash_back(),"soles":func():return P.en("soles"),"away":func():return -1.,
	"brace":func():return hurt.call({},bl),"walls":func():return hurt.call({},bl),"shove":func():hurt.call({},bl);return G.enemies[0].slow,"catch":func():return hurt.call({},bl,.5),
	"slip":func():P.dash_n=2;P.dash_t=0.;P.hold_t=0.;P.drink=0.;P._dash(Vector3(1,0,0));var d:=P.dash_far;P.dash_t=0.;return d,"cover":func():return hurt.call({},func():P.since_d=1.),"cloak":func():return dmg.call(.5,{},1,func():P.dash_n=2;P.dash_t=0.;P._dash(Vector3(1,0,0));P.dash_t=0.),"wind_":func():return -1.,
	"find":func():
		var n:=0
		for i in 400:n+=G.more(3)
		return float(n),
	"kind":func():P.drink=0.;P.flask=3;P.hp=10.;P._flask();P.drink=0.;return P.hp-10.,"pinky":func():return hurt.call({},Callable(),.4),"grit":func():return dmg.call(.5,{},1,func():P.helping=3.),"spare":func():return P.en("spare"),
	"wind":func():hurt.call({"d":90000.},Callable(),.1);var h:=P.hp;P.ko=false;P.revive();return h,"brave":func():return dmg.call(.5,{},1,func():P.hp=P.maxhp*.4),"back":func():hurt.call({"d":600.},Callable(),.27);return P.hp}
	for id in DB.ENCH:
		var E:Array=DB.ENCH[id];var slot:String=str(E[1]).split(" ")[0]
		if slot=="ring":slot="ring1"
		var it=S_.weapons[S_.cur] if slot=="weapon" else S_.wear.get(slot)
		if it==null:it=DB.item({"ring1":"ring"}.get(slot,slot),S_.cls,4);S_.wear[slot]=it
		var r:=[]
		for on in 2:
			for q in S_.weapons+S_.wear.values():if q:q.erase("en")
			if on:it.en=[id,3]
			P.ko=false;P.refresh(true)
			if id in["march","wind_","away"]:
				foe.call(1.);G.enemies.clear();P.warp(G.world.spot("mid"));P.fight_t=9. if id!="wind_" else 0.;P.since_d=1. if id=="away" else 9.;P.dash_t=0.;P.atk="";P.drink=0.;r.append(P.walk_speed() if P.has_method("walk_speed") else 0.)
			elif id=="rest":G.enemies.clear();P.fight_t=9.;P.hp=100.;for f in 60:P.fight_t=9.;await get_tree().process_frame
			else:r.append(M[id].call())
			if id=="rest":r.append(P.hp-100.)
		var ch:float=(r[1]/r[0]-1.)*100. if r[0]!=0. else 0.;var same:=is_equal_approx(r[0],r[1]);if same:bad+=1
		print("%-24s %-9s %-7s %9.2f -> %9.2f  %+6.1f%%  says %s %s"%[E[0],E[1].left(9),E[5],r[0],r[1],ch,DB.en_txt(id,3),"<<< NOTHING" if same else ""])
	print("enchantments that do nothing: ",bad);get_tree().quit()
var S_
