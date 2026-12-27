extends "res://scripts/tale.gd"
## Short quests inside the main story, each one shows something the game lets you do:
## gathering and the cart, making and tempering, your house, notice boards and travel, elements.
const IDS:=["t1","t2","t3","t4","t5"]
func quests(quest)->Array:q=quest;return []
func talk()->Dictionary:return {}
## puts them in their place in the story. The first part of the old quest about the well moved here with its two steps
func add_to(quest)->void:
	q=quest;var S1=quest.holders[0]
	_after("s2",{"id":"t1","title":"Borrowed Tools","area":1,"pts":50,"steps":[
		{"map":"starbrook","text":"Talk to Bram by the notice board.","fn":tools,"open":true},
		{"map":"south_woods","text":"Cut down two shining trees and break two shining rocks.","fn":gather_,"at":"start","open":true},
		{"map":"starbrook","text":"Take the wood and copper from the town cart.","fn":cart,"open":true}]})
	_after("t1",{"id":"t2","title":"Made by Hand","area":1,"pts":50,"steps":[
		{"map":"starbrook","text":"Make your first weapon at the work table.","fn":S1.first_weapon,"open":true},
		{"map":"starbrook","text":"Make a chest piece at the work table.","fn":armor,"open":true},
		{"map":"starbrook","text":"Temper your weapon once at the forge.","fn":S1.first_temper,"open":true}]})
	_after("q5",{"id":"t3","title":"The House with the Star","area":1,"pts":50,"steps":[
		{"map":"starbrook","text":"Meet Carol at the house with the gold star.","fn":key_,"open":true},
		{"map":"in_home","text":"Build something for your house, and paint it.","fn":house,"open":true,"way":"Go into the house with the gold star."},
		{"map":"broken_trees","text":"Go for a walk to the Broken Trees.","fn":walk_,"open":true},
		{"map":"in_home","text":"Come home the quick way.","fn":home_,"open":true,"way":"Open the map and press Go home. It works from anywhere."}]})
	_after("r1",{"id":"t4","title":"Small Jobs","area":2,"pts":50,"give":{"w2":15,"m2":15},"steps":[
		{"map":"bellridge","text":"Look at the notice board with Doug.","fn":board,"open":true},
		{"map":"bellridge","text":"Empty the cart in Bellridge.","fn":travel_,"open":true}]})
	_after("r7",{"id":"t5","title":"Two Kinds of Light","area":2,"pts":50,"steps":[
		{"map":"bellridge","text":"Try your other element at the enchanting table.","fn":element,"open":true}]})
func _after(id:String,c:Dictionary)->void:q.list.insert(q.find_q(id)+1,c)
## an older save knows its place in the story as a number: count the new quests before it
static func move_save(j:Dictionary,L:Array)->void:
	var old:=L.filter(func(c):return not c.id in IDS);var i:=int(j.q);if i>=old.size():j.q=i+IDS.size();return
	var id:String=old[i].id;var st:=int(j.step)
	if id=="q4":   # its steps with the work table and the forge are a quest of their own now
		if st<2:id="t2";st=0 if st==0 else 2
		else:st=0
	for k in L.size():if L[k].id==id:j.q=k
	j.step=st
func _n(k:String)->int:return int(G.S.stats.get(k,0))
func _from(k:String)->int:   ## how many since this step began
	if not q.ck.has(k):q.ck[k]=_n(k)
	return _n(k)-int(q.ck[k])
func _lesson(k:String)->void:q.set_meta("lesson",k)   ## the test player looks at this
func _until(k:String,f:Callable)->void:
	_lesson(k)
	while not f.call():await q.f()
	q.remove_meta("lesson")
func _key(k:String)->String:return G.input.name(k)
# ---------------------------------------------------------------- Borrowed Tools
func tools()->void:
	var b=q.npc("miner","bram",G.world.spot("board")+Vector3(2.4,0,1.6),.4);q.obj("Talk to Bram by the notice board.",b);b.set_meta("mute",true);await q.use(b,"Talk to Bram")
	await q.say(["bram|There you are. If the Collectors come back, you'll need a better weapon than that old thing.","bram|For that you need wood and copper. Here, take my hatchet and my pickaxe. They're old and rusty, but the forge can make them like new.","bram|Not every tree and rock is worth the work. Look for the ones that shine. They're marked on your small map, too."])
	b.remove_meta("mute");G.audio.play("find");G.S.flags["tools0"]=true;var old:=G.tool_lv("hatchet")>0 and G.tool_lv("pickaxe")>0
	G.ui.banner("Hatchet and pickaxe","Trees and rocks that shine can be gathered. They grow back in three minutes" if old else "Both are old and rusty. The forge can change that")
	if not old:await first_tools()
## the first step of both tools at the forge. What it takes is always there: if you spent it, there is more
func first_tools()->void:
	q.set_meta("lesson","tools");var said:=false
	while G.tool_lv("hatchet")<1 or G.tool_lv("pickaxe")<1:
		var n:=int(G.tool_lv("hatchet")<1)+int(G.tool_lv("pickaxe")<1);q.obj("Make both tools new at the forge, next to the work table. Each one takes 10 Copper and 5 Pine.","forge");q.note="%d of 2"%(2-n)
		if G.ui.screen=="forge" or G.player.position.distance_to(G.world.spot("forge"))<3.:
			for k in[["m1",10*n],["w1",5*n]]:
				var miss:int=k[1]-int(G.S.mats[k[0]]);if miss>0:G.give(k[0],miss,null,true);if not said:said=true;G.ui.toast("Bram left what you still need next to the forge.")
		await q.f()
	q.note="";q.remove_meta("lesson")
	while G.ui.screen!="":await q.f()
	G.ui.banner("As good as new","Now find the trees and rocks that shine")
func gather_()->void:
	_lesson("gather");var t0:=0;q.ck["on"]=true
	while true:
		var w:=mini(2,_from("cut_tree"));var m:=mini(2,_from("cut_rock"));q.note="Trees: %d of 2   Rocks: %d of 2"%[w,m]
		if w>=2 and m>=2:break
		q.text="Cut down two shining trees and break two shining rocks. Stand close and press %s."%_key("use");var b=null;var d:=1e9
		for g in G.world.get_children():
			if g is Gatherable and g.here and (g.tree and w<2 or not g.tree and m<2):var l:float=g.position.distance_to(G.player.position);if l<d:d=l;b=g.position
		q.mk=b;t0+=1;await q.f()
	q.note="";q.remove_meta("lesson");G.ui.toast("Some take one swing and some take four. The more swings, the more you get. Enemies drop hide and cloth for armor.")
func cart()->void:
	var T:Dictionary=G.S.towns.get("1",{"n":0.,"t":Time.get_unix_time_from_system()});G.S.towns["1"]=T;if not q.passed("full"):q.ck["full"]=true;T.n=maxf(float(T.n),60.);Fill.cart_(1)
	var n=q.npc("singer","carol",G.world.spot("cart")+Vector3(2.6,0,1.8),-.5);q.obj("Talk to Carol at the town cart.",n);n.set_meta("mute",true);await q.use(n,"Talk to Carol")
	await q.say(["carol|Bram told me that you're gathering wood and copper. So I talked to everyone in the village. This cart is for you.","carol|We put in whatever we can spare, every day, even while you're away. Come by and empty it now and then."]);n.remove_meta("mute")
	q.obj("Open the cart and take it all.","cart");await _until("cart",func():return _from("cart")>=1);G.ui.toast("Every town you save fills a cart for you.")
# ---------------------------------------------------------------- Made by Hand
func armor()->void:
	var has:=func()->bool:
		for i in G.S.wear.values()+G.S.inv:if i and i.k=="chest" and int(i.t)>=1:return true
		return false
	if has.call():return
	var need:=DB.cost(DB.item("chest",G.S.cls,1));var short:=false;for k in need:if int(G.S.mats[k])<int(need[k]):short=true
	if short:
		var o=q.get_npc("odo")
		if o:q.obj("Talk to Odo.",o);o.set_meta("mute",true);await q.use(o,"Talk to Odo");await q.say(["odo|That's a fine weapon. But your shirt won't stop a single blow. You should make yourself a chest piece, too.","odo|I have some material left over that you can use. After this, you'll have to find your own."]);o.remove_meta("mute")
		for k in need:var miss:int=int(need[k])-int(G.S.mats[k]);if miss>0:G.give(k,miss,null,true)
	q.obj("Make a chest piece at the work table. The green arrows show you what gets better.","work");await _until("armor",has)
	if G.S.wear.get("chest")==null:G.ui.toast("Put it on in your bag.")
# ---------------------------------------------------------------- The House with the Star
func key_()->void:
	var n=q.npc("singer","carol",G.world.spot("door_home")+Vector3(2.,0,1.6),.2);q.obj("Meet Carol at the house with the gold star.",n);n.set_meta("mute",true);await q.use(n,"Talk to Carol")
	await q.say(["carol|You can't sleep in Remy's sick room forever. This house has been empty for years, so the whole village voted. It's yours now.","carol|There isn't much in it yet. We left you some wood and copper, so you can build the first things yourself.","carol|And you can paint it, too, in any color you like. After all you've done for us, everyone should see where you live."]);n.remove_meta("mute")
	if not G.S.flags.has("house_gift"):G.S.flags["house_gift"]=true;G.give("w1",50,null,true);G.give("m1",50,null,true)
	G.ui.banner("%s's House"%G.S.name,"Your bed, your mirror and your trophies are here")
func house()->void:
	if not G.S.house.has("1"):
		for k in["w1","m1"]:if int(G.S.mats[k])<50:G.give(k,50-int(G.S.mats[k]),null,true)
		q.obj("Build the work table: walk to the plans in the corner.","trophy");await _until("build",func():return G.S.house.has("1"));await q.wait(.6)
	if _n("paint")<1:q.obj("Now paint your house: the same plans, under Colors.","trophy");await _until("paint",func():return _n("paint")>=1)
	while G.ui.screen!="":await q.f()
	if G.lv()>=5 and G.S.perks[G.S.cls].is_empty():
		q.obj("You have a perk to pick. Open the map with %s and go to Perks."%_key("map"));await _until("perk",func():return not G.S.perks[G.S.cls].is_empty())
		while G.ui.screen!="":await q.f()
	G.ui.toast("The mirror changes your look and your class.")
func walk_()->void:await q.wait(.8);G.ui.toast("Far enough. Now try the quick way back.")
func home_()->void:await q.wait(1.);await q.say(["|You're home. The light sets you down right inside the door.","|This works from anywhere, even from a fight you're losing. The light stays open next to you here. Step into it, and you're back where you were."])
# ---------------------------------------------------------------- Small Jobs
func board()->void:
	var n=q.npc("miner","doug",G.world.spot("board")+Vector3(2.4,0,1.6),.4);q.obj("Talk to Doug at the notice board.",n);n.set_meta("mute",true);await q.use(n,"Talk to Doug")
	await q.say(["doug|This is our notice board. When somebody in town needs help with something, they leave a note here.","doug|They're small jobs, and they pay in metal, wood, hide or cloth. Take one, and finish it whenever you like."]);n.remove_meta("mute")
	if G.S.jobs.is_empty():q.obj("Take a job from the notice board.","board");await _until("board",func():return not G.S.jobs.is_empty())
	while G.ui.screen!="":await q.f()
	await q.say(["doug|That's our cart over there. We put metal and wood into it for you while you were gone, and it fills up again by itself. Go and empty it.","doug|You don't have to walk all the way back to Starbrook. Open the map, and you can travel to any town you saved. Your light does the rest."])
	G.ui.toast("%s: pick which quest the arrow follows."%_key("quest"))
func travel_()->void:
	var T:Dictionary=G.S.towns.get("2",{"n":0.,"t":0.});T.n=maxf(float(T.n),40.);Fill.cart_(2)
	q.obj("Empty Bellridge's cart. There's Damascus and Mahogany in it for you.","cart");await _until("cart",func():return _from("cart")>=1)
# ---------------------------------------------------------------- Two Kinds of Light
func element()->void:
	if G.S.elems.size()<2:return
	var at:Vector3=G.world.spot("ench");var remy=q.npc("remy","remy",at+Vector3(-2.,0,.1),.5);q.obj("Talk to Remy at the enchanting table.",remy);remy.set_meta("mute",true);await q.use(remy,"Talk to Remy")
	await q.say(["remy|I walked all the way up here to see how you are. And look at you, {name}. You're glowing in two colors!","remy|Each seal you break leaves a little of its magic with you. Your weapon can only hold one kind at a time, but you can change it at this table.","remy|Try the other one. I brought everything you need for it."]);remy.remove_meta("mute")
	if not G.S.flags.has("elem_gift"):G.S.flags["elem_gift"]=true;for k in["m2","w2","h2","c2"]:G.give(k,10,null,true)
	q.obj("Put your other element on your weapon, at the enchanting table.","ench");await _until("elem",func():return _from("elem")>=1)
	while G.ui.screen!="":await q.f()
	await q.say(["remy|That one suits you, too. Ice slows enemies down, and poison keeps them from healing. Change it whenever you like."])
