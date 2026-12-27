extends RefCounted
## --test=place --part=gates|loom|houses|wisps|land : pictures of places and of the big map
var p:Node
func run(me:Node)->void:
	p=me;p.set_meta("keep",self);var a:Dictionary=p.a;var S:=G.S;var U:Ui=G.ui;var P:=G.player;G.quest.running=true;S.towns["1"]={"n":40.,"t":Time.get_unix_time_from_system()}
	match str(a.get("part","gates")):
		"gates":   # [--i=1,2] [--open] [--far=1.15]: the boss doors, shut, with one half, and while they open
			U.visible=not a.has("noui")
			for i in str(a.get("i","1,2,3,4,5,6")).split(","):
				var m:String=["","north_road","shrine_snow","warden_halls","black_pond","light_wall","arena_island"][int(i)]
				if a.has("half"):S.keys[i+"l"]=true
				G.enter(m,"door");P.warp(P.position+Vector3(0,0,float(a.get("dz","1.2"))));G.game.opt["view"]=float(a.get("far","1.15"));G.stage.view_to=G.game.opt.view;await p.fr(40);p.snap("g%s-a"%i)
				if a.has("open"):
					S.keys[i+"l"]=true;S.keys[i+"r"]=true;S.lv[S.cls]=50;Fill._lair("d"+i,int(i))
					for k in 6:await p.fr(42);p.snap("g%s-o%d"%[i,k])
		"at":   # --at=map:x:z,... any place, [--noui]
			U.visible=not a.has("noui");var i:=0
			for q in str(a.at).split(","):
				var c:=q.split(":");G.enter(c[0],"");for k in 3:await p.get_tree().process_frame
				P.warp(Vector3(float(c[1]),0,float(c[2])));G.game.opt["view"]=float(a.get("far","1.15"));G.stage.view_to=G.game.opt.view;await p.fr(50);p.snap("%02d-%s"%[i,c[0]]);i+=1
		"wisps":   # wisps that need help beside wisps that fight, and shots in the air. [--map=]
			U.visible=false;G.enter(a.get("map","south_woods"),"mid");await p.fr(30);G.god=true;var o:=P.position;P.warp(o+Vector3(0,0,2.5))
			for i in 3:
				G.quest.npc("candle-wisp","w%d"%i,o+Vector3(-6.+i*1.8,0,-1.+(i%2)*1.6)).face_you=false;var e:=G.spawn("candle-wisp",o+Vector3(2.4+i*1.8,0,-1.+(i%2)*1.6));e.maxhp=1e6;e.hp=1e6;e.stun=99.
			await p.fr(60);p.snap("1");G.enemies[-1].stun=0.;G.enemies[-1].notice()
			for k in 14:await p.fr(12);p.snap("2-%02d"%k)
		"land":   # the big map as you see it on the way: [--q=q3,r5,g4 --near --lab]. Prints signs that cover each other
			G.enter("starbrook","plaza");await p.fr(10)
			for id in str(a.get("q","q3,r5,g4,p2")).split(","):
				var qi:int=G.quest.find_q(id);S.q=qi;S.step=0;S.done=[];S.towns={};S.wakes={"starbrook":true};S.flags={};var m:String="starbrook"
				for i in qi:
					S.done.append(G.quest.list[i].id)
					for st in G.quest.list[i].steps:if G.quest.graph.has(str(st.get("map",""))):m=str(st.map);S.wakes[m]=true
				for i in range(1,7):if S.done.has("qrlghp"[i-1]+"1"):S.towns[str(i)]={"n":20.,"t":Time.get_unix_time_from_system()}
				G.enter(m,"");G.quest.running=true;U.sc.map_tab=1;U.open("map");await p.fr(20);p.snap("%s-0"%id)
				for i in range(1,7):
					if not a.has("near") or not U.sc.land.known(i):continue
					if a.has("only") and str(i)!=str(a.only):continue
					U.sc.land.pick(i);await p.fr(70);p.snap("%s-%d"%[id,i]);var R:Array=U.sc.land.used
					for x in R.size():for y in x:if R[x].intersection(R[y]).get_area()>6.:print(id," area ",i," covers: ",R[x]," ",R[y])
					U.sc.land.pick(0);await p.fr(50)
				U.shut();await p.fr(4)
		"landinput":   # the big map with a real mouse and a real controller
			S.q=G.quest.find_q("g4");for i in S.q:S.done.append(G.quest.list[i].id)
			for i in range(1,5):S.towns[str(i)]={"n":20.,"t":Time.get_unix_time_from_system()}
			G.enter("dimwick","plaza");await p.fr(20);G.quest.running=false;U.sc.map_tab=1;G.input.test=false;G.input.pad=false;U.open("map");await p.fr(10);var L=U.sc.land
			var q:=Rect2(170,100,570,386);var tap:=func(b:int):   # not flushed at once, or the press would count for the frame that is over
				for on in[true,false]:var e:=InputEventJoypadButton.new();e.button_index=b;e.pressed=on;Input.parse_input_event(e);await p.fr(4)
			var move:=func(v:Vector2):
				var e:=InputEventMouseMotion.new();e.position=v*U.z;e.global_position=e.position;e.relative=Vector2(9,9);Input.warp_mouse(e.position);Input.parse_input_event(e)
			var but:=func(v:Vector2,b:int,on:bool):var e:=InputEventMouseButton.new();e.position=v*U.z;e.global_position=e.position;e.button_index=b;e.pressed=on;Input.parse_input_event(e)
			var click:=func(v:Vector2):move.call(v);await p.fr(4);but.call(v,1,true);await p.fr(3);but.call(v,1,false);await p.fr(50)
			await click.call(LandMap.P0(q,Land.PIN["l3"],L));print("mouse click on area 3: ",L.a);p.snap("mouse-3")
			move.call(Vector2(400,250));await p.fr(4);but.call(Vector2(400,250),1,true);await p.fr(3);move.call(Vector2(460,280));await p.fr(3);but.call(Vector2(460,280),1,false);await p.fr(6);print("dragged ",L.pan)
			await click.call(Vector2(113,118));print("click Whole land: ",L.a)
			await click.call(LandMap.P0(q,Land.PIN["h2"],L));print("click on an area that is not reached: ",L.a)
			move.call(LandMap.P0(q,Land.PIN["q3"],L));await p.fr(4);but.call(LandMap.P0(q,Land.PIN["q3"],L),4,true);but.call(LandMap.P0(q,Land.PIN["q3"],L),4,false);await p.fr(50);print("wheel up over area 1: ",L.a);for i in 2:but.call(Vector2(400,250),5,true);but.call(Vector2(400,250),5,false);await p.fr(40)
			print("wheel down: ",L.a);U.sc.back();print("Escape: '",U.screen,"'");await p.fr(20)
			U.sc.map_tab=1;await tap.call(JOY_BUTTON_DPAD_DOWN);U.open("map");await p.fr(20);p.snap("pad-0");print("pad ",G.input.pad," starts on ",U.hot[U.focus][0]);await tap.call(JOY_BUTTON_A);await p.fr(50);print("A: area ",L.a);p.snap("pad-1")
			for i in 5:await tap.call(JOY_BUTTON_DPAD_RIGHT);print("  right, on ",U.hot[U.focus][0])
			p.snap("pad-2");await tap.call(JOY_BUTTON_B);await p.fr(50);print("B: area ",L.a," screen ",U.screen);await tap.call(JOY_BUTTON_RIGHT_STICK);await p.fr(50);print("stick pressed: area ",L.a);await tap.call(JOY_BUTTON_RIGHT_STICK);await p.fr(50);print("again: area ",L.a)
			for i in 6:await tap.call(JOY_BUTTON_DPAD_RIGHT);print("  right, on ",U.hot[U.focus][0])
			for t in[["starbrook","travel"]]:
				for i in U.hot.size():if U.hot[i][0].position.x>750 and U.hot[i][2].has("off") and not U.hot[i][2].off:U.focus=i;break
				print("press ",U.hot[U.focus][0]);await tap.call(JOY_BUTTON_A);await p.fr(150);print("now in ",G.map_id," screen '",U.screen,"'")
			await tap.call(JOY_BUTTON_BACK);await p.fr(10);U.sc.map_tab=1;await p.fr(10);await tap.call(JOY_BUTTON_B);await p.fr(5);print("B from the whole land closes: '",U.screen,"'")
	p.get_tree().quit()
