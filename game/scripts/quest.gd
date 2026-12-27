class_name Quest extends Node
## Runs the story: one step after the other, each on its own map. A step can be started again at any time.
signal frame_(dt)
signal dead            ## never sent: a stopped step waits here forever
var list:=[]           ## the main story in order
var sides:={}          ## quests of the three sides
var talk_:={}          ## what people say
var run:=0;var running:=false;var text:="";var note:="";var mk=null;var meter:=-1.;var meter_w:=false;var meter_eye:=-1.;var meter_left:=1.;var meter_c:=Color("ffd76a")
var graph:={};var temp:=[];var things_:=[]
var night:=Color.WHITE;var tint:=Color.WHITE;var bars_:=0.;var scene:=false
var here_map:="";var guards:=[]
func _ready()->void:
	graph=JSON.parse_string(FileAccess.get_file_as_string("res://data/graph.json"))
	for i in range(1,7):
		var p:="res://scripts/story%d.gd"%i
		if ResourceLoader.exists(p):var s=load(p).new();list.append_array(s.quests(self));talk_.merge(s.talk());holders.append(s)
	lessons=load("res://scripts/lessons.gd").new();lessons.add_to(self)
	if ResourceLoader.exists("res://scripts/sides.gd"):var s=load("res://scripts/sides.gd").new();sides=s.quests(self);holders.append(s)
	night2=load("res://scripts/starless.gd").new();night2.quests(self);holders.append(night2)
const MINI_OF:={"m1a":["old-briarback","1l"],"m1b":["thistle-queen","1r"],"m2a":["cragjaw","2l"],"m2b":["mist-widow","2r"],"m3a":["loom-mother","3l"],"m3b":["tungsten-warden","3r"],"m4a":["captain-nullblade","4l"],"m4b":["pale-hunter","4r"],"m5a":["sunspear","5l"],"m5b":["emberweaver","5r"],"m6a":["star-eater","6l"],"m6b":["fallen-titan","6r"]}
var lessons:RefCounted;var holders:=[];var night2:RefCounted
# ---- where we are in the story
func on_side()->bool:return G.S.get("track","")=="side" and not side_now().is_empty()
func side_now()->Dictionary:
	if G.S.side=="" or not sides.has(G.S.side):return {}
	var L:Array=sides[G.S.side];var i:int=int(G.S.side_q.get("i",0));if i>=L.size():return {}
	return L[i] if int(L[i].from)<=done_n() else {}
func cur()->Dictionary:
	if not G.S.has("q"):return {}
	if on_side():return side_now()
	return list[G.S.q] if G.S.q<list.size() else {}
func step_i()->int:return int(G.S.side_q.get("step",0)) if on_side() else int(G.S.step)
func step()->Dictionary:
	var c:=cur();if c.is_empty():return {}
	var i:=step_i();return c.steps[i] if i<c.steps.size() else {}
func is_done(id:String)->bool:return G.S.done.has(id)
func done_n()->int:return G.S.q
func find_q(id:String)->int:
	for i in list.size():if list[i].id==id:return i
	return -1
func past(id:String)->bool:return find_q(id)<G.S.q      ## the main quest with this name is behind us
func map_opts(m:String)->Dictionary:
	var s:=step();return s if not s.is_empty() and s.map==m else {}
func gone(id:String)->bool:
	var S:=G.S
	if id=="remy":return S.flags.has("remy_taken") and not S.flags.has("remy_back") or str(cur().get("id",""))=="s3"
	return S.flags.has("gone_"+id)
func can()->bool:return not G.busy and not G.player.ko and not (running and not bool(step().get("open",false)) and bool(step().get("tight",false)))
# ---- life of a step
func arrived()->void:
	if not G.in_game or not is_inside_tree():return
	here_map=G.map_id;night_();_start()
	if G.S.flags.has("golem_walk") and G.world.j.kind=="wild":
		for h in holders:if h.has_method("golem_here"):h.golem_here()
	if G.world.j.kind=="town" and not running:_better()
var better_t:=-1e9
func _better()->void:   ## says so when the work table has something stronger for you
	var S:=G.S;var tr:=G.tier();var c:String=S.cls;var n:=0
	if G.now-better_t<90. or not S.towns.has(str(int(G.world.j.area))):return
	for k in["chest","legs","helm","gloves","boots","shield"]:
		if k=="shield" and tr>5:continue
		var o=S.wear.get(k)
		if (o==null or int(o.t)<tr) and G.ui.sc.have(DB.cost(DB.item(k,c,tr))):n+=1
	var w:=G.own_weapon()
	if int(w.t)<tr and G.ui.sc.have(DB.cost(DB.item("weapon",c,tr,{"melee":"scythe","ranged":"crossbow","magic":"staff"}[c] if tr>5 else {"melee":"sword","ranged":"bow","magic":"wand"}[c]))):n+=1
	if n==0:return
	better_t=G.now;await get_tree().create_timer(2.5).timeout
	if G.in_game and G.world.j.kind=="town":G.ui.toast("You have enough materials for stronger gear. Use the work table in the square.")
func night_()->void:
	var s:=map_opts(G.map_id);tint=s.get("tint",Color.WHITE);if tint==Color.WHITE and G.S.night and G.world.j.kind!="inside":tint=Color(.62,.66,.98)
	night=tint;G.stage.show.modulate=tint
func _start()->void:
	var st:=step()
	if not night2.dev_b.is_empty() and night2.dev_b.map==G.map_id:return
	if st.is_empty() or running or st.map!=G.map_id:return
	running=true;run+=1;var r:=run;text=st.text;note="";mk=null;meter=-1.;meter_w=false
	if st.has("lock"):G.no_exit=true
	var f:Callable=st.fn;await f.call()
	if r!=run:return
	running=false;_end_step();next_step()
func _end_step()->void:
	mk=null;meter=-1.;meter_w=false;note="";G.no_exit=false;G.no_heal=false;G.ui.fog=0.;G.set_off=false
	for t in things_:G.things.erase(t)
	things_.clear();evs.clear()
	if scene:scene_off()
func stop()->void:run+=1;running=false;bars_=0.;scene=false;_clean()
func leave_map()->void:
	run+=1;running=false;_clean();G.audio.boss(false);G.audio.over="";G.ui.boss_bar(null);G.ui.fog=0.;G.ui.sight=0.;G.ui.scene_text=""
	if scene:scene=false;G.busy=G.changing
func _clean()->void:
	mk=null;meter=-1.;note="";things_.clear();guards.clear();evs.clear()
	for n in temp:if is_instance_valid(n):n.queue_free()
	temp.clear()
## a place to start again from after a KO, inside one part of a quest
var ck:={};var ck_at:=""
func passed(n:String)->bool:return ck.has(n)
func mark_here(n:String,at:String)->void:ck[n]=true;ck_at=at;G.player.flask=maxi(G.player.flask,G.flask_max())
func next_step()->void:
	ck.clear();ck_at="";meter_eye=-1.;meter_w=false
	var c:=cur()
	if on_side():G.S.side_q.step=step_i()+1
	else:G.S.step=int(G.S.step)+1
	if step().is_empty():finish(c)
	G.save()
	if step().is_empty():return
	if step().get("fresh",false):G.go(step().map,step().get("at",""));return
	if step().map==G.map_id:night_();_start()
func finish(c:Dictionary)->void:
	var S:=G.S
	if on_side():S.side_q.i=int(S.side_q.get("i",0))+1;S.side_q.step=0;S.track="" if S.get("track","")=="side" else S.track
	else:S.q+=1;S.step=0
	S.done.append(c.id)
	if c.get("scene",false):return
	var a:=int(c.area);G.audio.play("quest");var L:=[]
	if not c.get("free",false):
		var p:=int(c.get("pts",100));if G.lv()<50:G.points(p);L.append("%d points"%p)
		else:for k in"mhcw":G.give(k+"6",10,null,true)
	for k in c.get("give",{}):G.give(k,c.give[k],null,true)
	G.ui.banner(c.title,"Quest done"+("   +"+", ".join(L) if L.size()>0 else ""))
func restart()->bool:   ## after a KO: this part again
	if not running and step().is_empty():return false
	var st:=step()
	if not running or st.map!=G.map_id:return false
	if st.has("wake"):G.enter(st.wake[0],st.wake[1])
	elif ck_at!="":G.enter(st.map,ck_at)
	else:G.enter(st.map,"fire" if G.world.j.kind=="dungeon" and G.S.safe.get("map","")==st.map else st.get("at",""))
	arrived.call_deferred();return true
func again(why:="")->void:   ## a small game was lost: start this part over
	var r:=run;ck["lost"]=int(ck.get("lost",0))+1;G.busy=true;if why!="":G.ui.toast(why)
	G.audio.play("no");await G.get_tree().create_timer(.7).timeout;await G.ui.fade(1.,.3);var st:=step();G.enter(st.map,st.get("at",""));G.player.hp=G.player.maxhp;await get_tree().process_frame;G.busy=false;arrived();await G.open_eyes(.35)
	if r!=run:await dead
	await dead
var dark_t:=0.
func tick(dt:float)->void:
	# a screen that stays black by mistake opens by itself
	if G.ui.fade_>.5 and G.ui.fading<=0 and not G.changing and G.ui.scene_text=="" and G.ui.talk.is_empty() and not G.player.ko and (not running and not G.busy or running and not G.busy and not scene):
		dark_t+=dt
		if dark_t>(.35 if not running else 5.):dark_t=0.;G.ui.fade(0.,.6)
	else:dark_t=0.
	bars_=move_toward(bars_,1. if scene else 0.,dt*4.);G.ui.scene_bars=bars_
	G.stage.show.modulate=G.stage.show.modulate.lerp(tint,minf(1.,dt*1.5))
	for g in guards:if is_instance_valid(g):g.look(dt)
	if G.boss and is_instance_valid(G.boss) and G.boss.has_meta("sight"):pass
	for c in evs.duplicate():c.call(dt)
	frame_.emit(dt)
# ---- the quests you have taken, and the one you follow
## what is followed: "" the story, "side" the quest of your side, "job:..." a job from a notice board
func side_taken()->bool:return not side_now().is_empty() and (G.S.get("track","")=="side" or int(G.S.side_q.get("took",-1))==int(G.S.side_q.get("i",0)))
func job_now()->Dictionary:
	if running and not step().get("open",false):return {}   # in the middle of a part of the story, that comes first
	for j in G.S.get("jobs",[]):
		if G.S.get("track","")=="job:"+str(j.id):return j
	return {}
func active()->String:
	var j:=job_now()
	return "job:"+str(j.id) if not j.is_empty() else "side" if on_side() else ""
func taken()->Array:
	var o:=[]
	if not G.S.has("q"):return o
	if G.S.q<list.size():o.append({"id":"","t":list[G.S.q].title})
	elif G.S.get("starless",false):o.append({"id":"","t":night2.note()[0]})
	if side_taken():o.append({"id":"side","t":side_now().title})
	for j in G.S.get("jobs",[]):o.append({"id":"job:"+str(j.id),"t":j.title})
	return o
## everything worth knowing about a quest you have taken: what to do, where, how far, what is done, what you get
func info(id:String)->Dictionary:
	var o:={"id":id,"title":"","text":"","map":"","done":[],"give":{},"pts":0,"kind":"Main story","area":1}
	if id.begins_with("job:"):
		for j in G.S.get("jobs",[]):
			if "job:"+str(j.id)==id:
				var back:bool=j.get("ok",false) or j.k=="hunt" and int(j.n)>=5;o.title=j.title;o.text=job_text(j);o.kind="Notice board in %s"%DB.TOWNS[int(j.a)];o.area=int(j.a);o.give=j.get("give",{});o.map=DB.TOWN_MAP[int(j.a)] if back else str(j.get("map",""))
				if j.k=="hunt" and not back:
					var most:=99
					for m in graph:if graph[m].get("foes",[]).has(j.foe) and steps_to(m)<most:most=steps_to(m);o.map=m
		return o
	if id=="" and G.S.q>=list.size():
		if not G.S.get("starless",false):return {}
		var n:Array=night2.note();o.title=n[0];o.text=n[1];o.kind="The starless night";o.map=G.map_id;return o
	var c:Dictionary=side_now() if id=="side" else list[G.S.q]
	if c.is_empty():return {}
	var at:=int(G.S.side_q.get("step",0)) if id=="side" else int(G.S.step);var L:Array=c.steps;at=mini(at,L.size()-1);var st:Dictionary=L[at]
	o.title=c.title;o.area=int(c.area) if c.has("area") else 1;o.map=st.map;o.give=c.get("give",{});o.pts=0 if c.get("free",false) or c.get("scene",false) or G.lv()>=50 else int(c.get("pts",100))
	if id=="side":o.kind={"collectors":"The Collectors","voidguard":"The Voidguard","lamplighters":"The Lamplighters"}.get(G.S.side,"Your side")
	for i in at:if str(L[i].text).length()>12 and not o.done.has(L[i].text):o.done.append(L[i].text)
	o.text=st.text
	if id==active():
		var ob:=objective();if ob.size()>1 and st.map==G.map_id:o.text=ob[1]
	return o
func far_text(m:String)->String:   ## how far a place is, in words
	if m=="" or not graph.has(m):return ""
	if m==G.map_id:return "You are there"
	var n:=steps_to(m);return "Next place over" if n==1 else "%d places away"%n if n<99 else ""
## small things that help you on right now
func hints()->Array:
	var o:=[];var S:=G.S
	for p in DB.PERK:
		if G.lv()>=int(p[0]) and not S.perks[S.cls].has(str(p[0])):o.append("You can pick a new perk on the Perks page.");break
	var tr:=G.tier();var old:=0
	for k in["helm","chest","legs","gloves","boots"]:var i=S.wear.get(k);if i==null or int(i.t)<tr:old+=1
	if S.flags.has("table") and tr>0:
		if int(G.own_weapon().t)<tr and not G.own_weapon().has("boss"):o.append("You can use a stronger weapon now. The work table makes it.")
		elif old>=2:o.append("%d pieces of your armor are too weak for your level."%old)
	if G.tool_most()>1 and mini(G.tool_lv("hatchet"),G.tool_lv("pickaxe"))<G.tool_most():o.push_front("%s too soft for the trees and rocks of %s. Any forge can change that, under Tools."%["Your tools are" if maxi(G.tool_lv("hatchet"),G.tool_lv("pickaxe"))<G.tool_most() else "Your hatchet is" if G.tool_lv("hatchet")<G.tool_lv("pickaxe") else "Your pickaxe is",DB.AREAS[G.tool_most()].replace("The ","the ")])
	if G.open_to("ench") and int(S.sparks)>=5 and not G.own_weapon().has("en"):o.append("Your weapon has no enchantment yet.")
	for a in S.towns:if G.cart_most(a)>=400:o.append("The cart in %s is full of materials for you."%DB.TOWNS[int(a)]);break
	if not S.graves.is_empty():o.append("Your gravestone still has the things you lost. Follow the light blue arrow.")
	if S.get("jobs",[]).is_empty() and S.towns.size()>0 and G.lv()<50:o.append("Notice boards in the towns pay for small jobs.")
	return o
func follow(id:String)->bool:
	var was:=on_side();var side:=id=="side"
	if G.S.get("track","")==id:return true
	if was!=side or running and not step().get("open",false):
		if G.fighting():G.ui.toast("Not in the middle of a fight.");G.audio.play("no",-6.);return false
		if running and not step().get("open",false):G.ui.toast("You have to finish this part first.");G.audio.play("no",-6.);return false
	var here:bool=running or G.map_id!="" and step().get("map","")==G.map_id
	if was and G.S.track=="side":G.S.side_q.took=int(G.S.side_q.get("i",0))
	G.S.track=id;G.audio.play("tick");G.save()
	if was!=side:   # another part of the story counts now: the place is made ready for it
		ck.clear();ck_at="";here=here or step().get("map","")==G.map_id
		if here:G.go(G.map_id,"",G.player.position)
		else:night_()
	return true
func job_text(j:Dictionary)->String:
	if j.get("ok",false) or j.k=="hunt" and int(j.n)>=5:return "Go back to the notice board in %s for your pay."%DB.TOWNS[int(j.a)]
	match j.k:
		"hunt":return "Beat five of these: %s. %d of 5"%[DB.foe[j.foe].n,int(j.n)]
		"carry":return "Bring the parcel to a friend in %s. Don't get hit on the way."%in_text(graph[j.map].name)
	return "Look for it in %s."%in_text(graph[j.map].name)
func in_text(n:String)->String:return "the "+n.substr(4) if n.begins_with("The ") else n
func job_mark(j:Dictionary)->Vector3:
	if j.get("ok",false) or j.k=="hunt" and int(j.n)>=5:
		var t:String=DB.TOWN_MAP[int(j.a)];return G.world.spot("board") if t==G.map_id else way(t)
	if j.k!="hunt":return way(j.map) if j.map!=G.map_id else Vector3(j.p[0],0,j.p[1]) if j.has("p") else Vector3.INF
	var b:=1e9;var r:=Vector3.INF
	for e in G.enemies:
		if is_instance_valid(e) and e.alive() and e.slug==j.foe:
			var v:float=e.position.distance_to(G.player.position)
			if v<b:b=v;r=e.position
	if r!=Vector3.INF:return r
	var most:=99
	for m in graph:   # none left here: the closest place where they live
		if m!=G.map_id and graph[m].get("foes",[]).has(j.foe):
			var n:=steps_to(m)
			if n<most:most=n;r=way(m)
	return r
func steps_to(to:String)->int:
	var seen:={G.map_id:0};var q:=[G.map_id]
	while q.size()>0:
		var m:String=q.pop_front()
		if m==to:return seen[m]
		for e in graph[m].ex:if not seen.has(e[0]):seen[e[0]]=seen[m]+1;q.append(e[0])
	return 99
# ---- what the screen shows
func objective()->Array:
	if not night2.dev_b.is_empty():return ["Fight a boss",DB.foe[night2.dev_b.slug].n+". It comes back each time you beat it."]
	var j:=job_now()
	if not j.is_empty():return [j.title,job_text(j)]
	var c:=cur();if c.is_empty():
		return night2.note() if G.S.has("q") and G.S.q>=list.size() and list.size()>0 else []
	var st:=step();var s:String=st.text if not running or text=="" else text
	if not running and st.map!=G.map_id and G.map_id!="":s=st.get("way","Go to %s."%in_text(graph[st.map].name))
	if note!="" and meter<0.:s+="\n"+note   # with a bar it stands over the bar
	return [c.title,s]
func marker()->Vector3:
	var p:=mark0();return Fill.pit_way(p) if G.map_id=="broken_pit" and p.x<1e6 and S_done("p2") else p
func S_done(id:String)->bool:return G.S.done.has(id)
func mark0()->Vector3:
	var st:=step();if G.busy:return Vector3.INF
	if not night2.dev_b.is_empty():return night2.dev_at if not is_instance_valid(G.boss) else Vector3.INF
	var j:=job_now()
	if not j.is_empty():return job_mark(j)
	if st.is_empty():return night2.mark() if G.S.get("starless",false) else Vector3.INF
	if running:return pos(mk) if mk!=null else Vector3.INF
	return way(st.map)
var way_c:={}
func way(to:String)->Vector3:
	if to==G.map_id:return Vector3.INF
	var k:=G.map_id+">"+to
	if not way_c.has(k):
		var from:={G.map_id:null};var q:=[G.map_id];var r:=Vector3.INF
		while q.size()>0 and not from.has(to):
			var m:String=q.pop_front()
			for e in graph[m].ex:if not from.has(e[0]):from[e[0]]=[m,e];q.append(e[0])
		if from.has(to):
			var m:=to
			while from[m][0]!=G.map_id:m=from[m][0]
			r=Vector3(from[m][1][1],0,from[m][1][2])
		way_c[k]=r
	return way_c[k]
func blocked(to:String)->String:
	if G.dev():return ""
	var st:=step();var a:=int(graph[to].area);var c:=cur()
	if running and st.has("stay") and to!=st.map:return st.stay
	if c.get("first",false) and int(graph[G.map_id].area)==int(c.area) and to!=st.get("map","") and not c.get("maps",[]).has(to):return c.get("why","You can't leave yet. Somebody here needs you.")
	if a>1 and graph[to].area!=graph[G.map_id].area and a>int(graph[G.map_id].area) and not G.S.beaten.has("b%d"%(a-1)):return "The way is blocked. You can't get through yet."
	if st.has("shut") and st.shut.has(to):return st.shut[to]
	return ""
func log()->Array:
	var o:=[]
	for i in list.size():
		var c:Dictionary=list[i]
		if c.get("scene",false):continue
		if i<G.S.q:o.append([c.title,2])
		elif i==G.S.q:o.append([c.title,1])
	if G.S.side!="":
		for i in sides.get(G.S.side,[]).size():var c:Dictionary=sides[G.S.side][i];if int(G.S.side_q.get("i",0))>i:o.append([c.title,2,true])
	return o
# ============ words for the story files. every one of them stops when the step is stopped
func f()->void:
	var r:=run;await frame_
	if r!=run:await dead
var evs:=[]
func every(c:Callable)->Callable:evs.append(c);return c
func dt()->float:return minf(G.get_process_delta_time(),.05) if not G.in_test else 1./60.
func luck(p:float)->bool:return randf()<p*dt()*60.   # p: the chance at 60 pictures a second, the same at any rate
func wait(s:float)->void:
	while s>0.:s-=dt();await f()
func pos(p)->Vector3:
	if p is Vector3:return p
	if p is Vector2:return Vector3(p.x,0,p.y)
	if p is String:return G.world.spot(p)
	if p is Object and is_instance_valid(p):return p.global_position if p is Node3D else Vector3.INF
	return Vector3.INF
func obj(s:String,at=null)->void:text=s;mk=at
func _lines(L)->Array:
	if L is String:L=[L]
	var o:=[]
	for s in L:
		if s is String:var q:Array=s.split("|",true,1);o.append([q[0],q[1]] if q.size()>1 else ["",q[0]])
		else:o.append(s)
	return o
func say(L)->void:
	var r:=run;var L2:=_lines(L)
	for l in L2:
		for n in G.npcs:if is_instance_valid(n):n.talk=0.
		await G.ui.say([l])
	if r!=run:await dead
func ask(L,opts:Array)->int:
	var r:=run;var L2:=_lines(L);L2.append({"ask":opts});var c:int=await G.ui.say(L2)
	if r!=run:await dead
	return c
func near(p,r:=2.)->void:
	var own:=mk==null;if own:mk=p   # the arrow always knows where you are waited for
	while Vector2(pos(p).x-G.player.position.x,pos(p).z-G.player.position.z).length()>r or G.busy:await f()
	if own:mk=null
func use(p,label:String,r:=1.9,h:=2.1)->void:
	var hit:=[false];var t:={"label":label,"r":r,"h":h,"cb":func():hit[0]=true}
	if p is Node3D:t.node=p
	else:t.pos=pos(p)
	G.things.append(t);things_.append(t);mk=p if mk==null or not p is Vector3 else p
	while not hit[0]:await f()
	G.things.erase(t);things_.erase(t)
## several places in any order. L: [[place, label, callable], ...]
func each(L:Array,what:="",r:=1.9)->void:
	var left:=[L.size()];var ts:=[]
	for q in L:
		var t:={"label":q[1],"r":r,"h":2.1,"pos":pos(q[0])}
		if q[0] is Node3D:t.node=q[0]
		t.cb=func():
			G.things.erase(t);things_.erase(t);ts.erase(t);left[0]-=1
			if q.size()>2:q[2].call()
		G.things.append(t);things_.append(t);ts.append(t)
	while left[0]>0:
		if what!="":note="%s: %d of %d"%[what,L.size()-left[0],L.size()]
		var b=null;var d:=1e9
		for t in ts:var p:Vector3=t.pos if not t.has("node") else pos(t.node);var l:=p.distance_to(G.player.position);if l<d:d=l;b=p
		mk=b;await f()
	note=""
func fight(L:Array,o:={})->Array:
	var g:=[];var made:=[]
	for q in L:made.append(G.spawn(q[0],pos(q[1]),{"group":g,"awake":o.get("awake",true),"home":pos(o.get("home",q[1]))}.merged(o,false)))
	return made
func beat(L:Array,mark_:=true)->void:
	while true:
		var n:=0;var m=null
		for e in L:if is_instance_valid(e) and e.alive():n+=1;if m==null or e.position.distance_to(G.player.position)<m.position.distance_to(G.player.position):m=e
		if n==0:break
		if mark_:mk=m
		await f()
	mk=null
func npc(slug:String,id:String,p,yaw:=0.)->Npc:
	var q:=pos(p);for n in G.npcs:if n.id==id:n.roam=false;n.path.clear();n.position=q;n.home=q;n.yaw=yaw;return n
	var n:=Npc.new().setup(slug,id,q,yaw);G.stage.vp.add_child(n);G.npcs.append(n);n.tick(.02);return n
func get_npc(id:String)->Npc:
	for n in G.npcs:if n.id==id:n.roam=false;n.path.clear();return n
	return null
func bye(n:Npc)->void:
	if n==null or not is_instance_valid(n):return
	for t in G.things.duplicate():if t.get("node")==n:G.things.erase(t)
	if n.has_meta("solid"):G.world.unsolid(n.get_meta("solid"))
	G.npcs.erase(n);n.queue_free()
func fade_npc(n:Npc)->void:
	var t:=0.
	while t<1.:t+=dt();n.rig.param("gone",minf(1.,t));await f()
	bye(n)
func walk(n:Npc,L:Array,v:=2.8,wait_:=true)->void:
	if n.has_meta("solid"):G.world.unsolid(n.get_meta("solid"));n.remove_meta("solid")
	var way_:=[];var from:=n.position   # around houses and walls, with room for the whole body
	for p in L:
		var q:=pos(p);var W=G.world
		if W.roomy(from,q,n.rad) or W.raw(q.x,q.z)>0.:way_.append(q)
		else:
			var R:Array=W.route(from,q,n.rad)
			if R.is_empty():way_.append(q)
			else:way_.append_array(R)
		from=q
	n.walk(way_,v)
	if wait_:while is_instance_valid(n) and not n.path.is_empty():await f()
## a scene: bars at the edges, you cannot walk
func scene_on()->void:scene=true;G.busy=true;G.player.vel=Vector3.ZERO
func cam_done()->void:scene_off()
func scene_off()->void:scene=false;G.busy=false;G.cam_to=Vector3.INF
func cam(p,soft:=2.5)->void:G.cam_soft=soft;G.cam_to=pos(p)
func you_to(p,face_=null,close:=false)->void:
	var P:=G.player;var W=G.world;var to:=pos(p)
	if not close:to=roomy(to)
	var L:Array=[to] if W.roomy(P.position,to,.36) else W.route(P.position,to,.4)
	if L.is_empty():L=[to]
	var most:=1.5+P.position.distance_to(to)/2.2;var t:=0.
	for q in L:
		P.auto=q;P.auto_on=true
		while P.auto_on and t<minf(most,7.):t+=dt();await f()
	P.auto_on=false
	if Vector2(P.position.x-to.x,P.position.z-to.z).length()>.5:   # held up: a blink, and you are there
		var a:float=G.ui.fade_
		if a<.5:await G.ui.fade(1.,.25)
		P.warp(W.slide(to,Vector2(.01,0),.36));await f()
		if a<.5:await G.ui.fade(0.,.3)
	if face_!=null:P.face(pos(face_)-P.position)
	await f()
## a place to stand in a scene: at arm's length or more from everybody, and never right in front of somebody's face
func roomy(p:Vector3)->Vector3:
	var W=G.world;var o:=p
	for k in 6:
		var moved:=false
		for n in G.npcs:
			if not is_instance_valid(n) or not n.visible or n.follow!=null:continue
			var d:Vector3=o-n.position;d.y=0.;var need:=2.1+maxf(0.,n.rad-.4)
			if d.length()<need:
				var u:=d.normalized() if d.length()>.05 else Vector3(1,0,0);if absf(u.x)<.35:u=(u+Vector3(.8 if u.x>=0. else -.8,0,0)).normalized()
				o=n.position+u*(need+.05);moved=true
			elif absf(d.x)<.95 and d.z>0. and d.z<3.:o.x=n.position.x+(1.25 if d.x>=0. else -1.25);moved=true   # you would hide them
		if not moved:break
	var q:Vector3=W.slide(p,Vector2(o.x-p.x,o.z-p.z),.4);return q if W.near_solid(q.x,q.z,0.)[0]>.3 else p
func fade_out(t:=.5)->void:
	var r:=run;await G.ui.fade(1.,t)
	if r!=run:await dead
func fade_in(t:=.6)->void:
	var r:=run;await G.ui.fade(0.,t)
	if r!=run:await dead
func cards(L:Array)->void:   ## words on a dark screen
	for s in L:
		G.ui.scene_text=s;var t:=0.
		while t<clampf(s.length()*.062,2.4,9.):
			t+=dt();await f()
			if t>.4 and (G.input.hit("ok") or G.input.hit("attack")):break
		G.ui.scene_text="";await wait(.25)
func prop(n:String,p,yaw:=0.,sc:=1.,solid:=true)->MeshInstance3D:var q:=pos(p);return G.world.prop(n,q.x,q.z,yaw,sc,solid)
func ward(p,hp:float,r:=1.)->Ward:
	var w:=Ward.new();w.hp=hp;w.maxhp=hp;w.rad=r;w.position=pos(p);G.stage.vp.add_child(w);G.wards.append(w);return w
func rest()->void:
	G.busy=true;var S:=G.S;var c:=0
	if S.starless:c=await G.ui.say([["","Rest until when?"],{"ask":["Until morning","Until the starless night","Not now"]}])
	if c<2:
		await G.ui.fade(1.,.4)
		if S.starless and S.night!=(c==1):S.night=c==1;G.safe_here();G.enter(G.map_id,"",G.player.position);arrived()
		G.player.hp=G.player.maxhp;G.safe_here();G.save();G.audio.play("heal");await get_tree().create_timer(.5).timeout;await G.ui.fade(0.,.5);G.ui.toast("You feel rested, and your flask is full.")
	G.busy=false
func event(k:String,d)->void:ev.emit(k,d)
signal ev(k,d)
func town(a:int)->void:   ## an ally town is won
	G.S.towns[str(a)]={"n":0.,"t":Time.get_unix_time_from_system()};G.S.flags["table"]=true;G.safe_here();G.audio.play("quest")
	G.give("m%d"%a,20,null,true);G.give("w%d"%a,10,null,true)   # enough for both tools
	if a>1:_tool_note(a)
func _tool_note(a:int)->void:   ## once the scene is over: what the metal and the wood are for
	while G.in_game and (G.busy or scene or G.ui.ban[2]>0. or G.ui.screen!="" or not G.ui.talk.is_empty()):await get_tree().create_timer(.5).timeout
	if G.in_game and G.map_id==DB.TOWN_MAP[a]:G.ui.banner("%s for your tools"%DB.MAT.m[a],"The trees and rocks here are harder. The forge makes your hatchet and pickaxe strong enough")
## a miniboss lets go of its half of the key: it lands on the ground, you walk over and pick it up
func key_drop(a:int,side:String,from,line:="")->void:
	G.S.keys[str(a)+side]=true;G.save();if scene:scene_off()
	var got:=[false];var P:=G.player;var p:=pos(from);var v:=P.position-p;v.y=0;var to:=p+(v.normalized() if v.length()>.3 else Vector3(0,0,1))*1.9
	var d:Dictionary=G.Pick.drop({"kind":"key","id":side,"cb":func():got[0]=true},p,to);things_.append(d.thing);obj(line if line!="" else "Pick up the half of the black key.",d.at)
	while not got[0]:await f()
	mk=null;key_half(a,side)
func key_half(a:int,side:String)->void:
	G.S.keys[str(a)+side]=true;G.audio.play("key");var P:=G.player;P.rig.play("free_hold",1.6);G.ui.banner("Half a key","The %s half of a black key. It's freezing cold."%("left" if side=="l" else "right"));G.save()
## a miniboss or boss: walk up, hear it out, fight it
var fell:=Vector3.ZERO                ## where the last one went down
func boss(slug:String,spot,o:={})->Boss:
	var b:Boss=G.spawn(slug,pos(spot),{"lv":G.lv()});b.tgt=null;mk=b;b.yaw=0.;b.rig.yaw=0.;b.rig.shown_yaw=0.;b.alpha=1.
	while G.player.position.distance_to(b.position)>float(o.get("r",8.5)):b.rig.tick(dt());await f()
	if o.has("say"):
		scene_on();cam(b.position.lerp(G.player.position,.35));await wait(.7);await say(o.say);scene_off()
	mk=null
	for e in G.enemies.duplicate():   # nobody else wants to be here now
		if is_instance_valid(e) and e!=b and e.position.distance_to(b.position)<34.:G.fx.puff(e.position,12,Color("c8c0d8"));G.enemies.erase(e);e.queue_free()
	b.begin()
	if o.has("at_half"):_half(b,o.at_half)
	while is_instance_valid(b) and b.alive():await f()
	if is_instance_valid(b):
		fell=b.position
		if o.has("stay"):   # beaten, but still here: it sits down where it stood
			var n_:=npc(slug,o.stay,fell,0.);n_.rig.scale=b.rig.scale;n_.yaw=b.yaw;n_.rig.yaw=b.rig.yaw;n_.rig.shown_yaw=b.rig.shown_yaw;n_.sit=true;n_.face_you=false;G.enemies.erase(b);b.queue_free()
	G.audio.boss(false);G.ui.boss_bar(null);G.arena=Vector3.INF;G.no_exit=false;G.boss=null
	for h in G.fx.haz:h.cancel()
	for e in G.enemies:if is_instance_valid(e) and e!=b and e.alive():e.no_pts=true;e.beaten()
	await wait(1.2);return b
func _half(b:Boss,s:String)->void:
	while is_instance_valid(b) and b.alive() and b.hp>b.maxhp*.5:await f()
	if is_instance_valid(b) and b.alive():G.ui.toast(s)
func won(id:String,pts:=50)->void:
	var more_:bool=id in["b1","b3","b5"] and not G.S.beaten.has(id);G.S.beaten[id]=true;if more_:G.dash_won()
	G.points(pts);G.save()
# ---- talking to people outside the story
func chat(n:Npc)->void:
	var L:Array=talk_.get(n.id,[]);var best:=["..."]
	for q in L:if (q[0] is String and (q[0]=="" or past(q[0]) or G.S.flags.has(q[0]))):best=q.slice(1)
	var i:int=n.get_meta("said",0);n.set_meta("said",i+1);var d:Vector3=n.position-G.player.position;G.player.face(d);n.yaw=atan2(-d.x,-d.z)
	var s:String=best[i%best.size()];var L2:=[]
	for p in s.split("//"):L2.append([n.id,p] if not p.contains("|") else [p.get_slice("|",0),p.get_slice("|",1)])
	await G.ui.say(L2)
func board_jobs(a:int)->Array:
	var o:=[];var F:=DB.foe.keys().filter(func(k):return int(DB.foe[k].a)==a and not DB.foe[k].has("mech"));var d:=int(G.S.stats.get("jobs",0))
	var h:String=F[(d*2)%3];var hc:="h%d"%a if DB.foe[h].c!="magic" else "c%d"%a
	o.append({"id":"hunt%d"%a,"k":"hunt","a":a,"foe":h,"n":0,"title":"Hunt: %s"%DB.foe[h].n,"text":"They attack people on the paths. Beat five of them, and the others will stay away.","pay":"20 "+DB.mname(hc),"give":{hc:20}})
	var wm:=("w%d" if d%2==0 else "m%d")%a;o.append({"id":"carry%d"%a,"k":"carry","a":a,"title":"Carry: a parcel","text":"Bring this parcel to my friend, please. Don't get hit on the way, because it's full of eggs.","pay":"20 "+DB.mname(wm),"give":{wm:20}})
	var m1:=["m%d","h%d","c%d","w%d"][d%4]%a as String;var m2:=["h%d","c%d","w%d","m%d"][(d+d/4)%4]%a as String;if m1==m2:m2="w%d"%a if m1!="w%d"%a else "m%d"%a
	o.append({"id":"find%d"%a,"k":"find","a":a,"title":"Find: something lost","text":["Looking for a wooden horse. My son lost it in the woods, and he can't sleep without it.","Looking for my good hat. The wind blew it off my head and carried it away.","Looking for my grandmother's ladle. I took it to a picnic, and I never saw it again."][d%3],"pay":"10 %s and 10 %s"%[DB.mname(m1),DB.mname(m2)],"give":{m1:10,m2:10}})
	return o
func job_take(j:Dictionary)->void:
	var q:=j.duplicate(true);G.S.jobs.append(q);G.audio.play("tick")
	if q.k!="hunt":
		var maps:=graph.keys().filter(func(m):return int(graph[m].area)==int(j.a) and graph[m].kind=="wild" and m!="crown_cell" and G.S.wakes.has(m));if maps.is_empty():maps=[{1:"south_woods",2:"camps",3:"rockfall",4:"west_path",5:"library",6:"name_wall"}[int(j.a)]]
		q.map=maps[randi()%maps.size()];G.ui.toast("%s: %s"%["Bring it to" if q.k=="carry" else "Last seen in",graph[q.map].name])
	G.save()
func job_done(j:Dictionary)->void:
	if G.S.get("track","")=="job:"+str(j.id):G.S.track=""
	G.S.jobs.erase(j);for k in j.give:G.give(k,int(j.give[k])+(5 if G.has_perk("regular") else 0),null,true)
	G.points(25);G.stat("jobs");G.audio.play("quest");G.ui.toast("There's a new job on the notice board.");G.save()
func jobs_here()->void:   ## people and lost things of the notice board
	for j in G.S.jobs:
		if j.k=="hunt" or j.get("map","")!=G.map_id or j.get("ok",false):continue
		var W=G.world;var p=W.spot(["g3","g4","g2"][absi(hash(j.id))%3]) if W.spots.has("g3") else Vector3.ZERO;p=W.slide(p+Vector3(3,0,2),Vector2(.01,0),.5);j.p=[p.x,p.z]
		if j.k=="carry":
			var n:=npc("folk","friend",p,.4);G.ui.who_more["friend"]="A friend of the town";j.hits=G.S.stats.get("hurtn",0.)
			Fill.use(p,"Hand over the parcel",func():
				await G.ui.say([["friend","Nothing is broken! Thank you. Please tell my friend to come and visit me soon."]]);j.ok=true;j.map="";G.ui.toast("Go back to the board for your pay.");G.save(),2.,func():return not j.get("ok",false))
		else:
			var o:=G.fx.orb(Color("ffe9a0"),.2);o.reparent(W);o.position=p+Vector3(0,.4,0);Fill.use(p,"Pick it up",func():
				if is_instance_valid(o):o.queue_free()
				j.ok=true;j.map="";G.audio.play("find");G.ui.toast("You found it! Bring it back to the notice board.");G.save(),1.6,func():return not j.get("ok",false))
func parcel_hit()->void:   ## the parcel is full of eggs
	for j in G.S.jobs.duplicate():
		if j.k=="carry" and j.get("map","")==G.map_id and not j.get("ok",false):
			G.S.jobs.erase(j);G.audio.play("break");G.ui.toast("Oh no, the eggs are broken. There will be another parcel at the notice board.");G.things=G.things.filter(func(t):return t.label!="Hand over the parcel")
func garden()->void:
	var d:=int(Time.get_unix_time_from_system()/86400.)
	if int(G.S.garden)==d:G.ui.toast("The wisps are resting. Come back tomorrow.");return
	G.S.garden=d;G.give("sparks",2,G.player.position,true);G.audio.play("find");G.save()
func stars()->void:await G.ui.say([["",["You count the wisps, just in case. They're all still there."][0]]])
