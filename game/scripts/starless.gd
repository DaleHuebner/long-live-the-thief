extends RefCounted
## After the credits. By day Himothy can be fought again with any class. In the starless night the minibosses and bosses
## of every area come back harder: two halves of a Starless key open each lair.
var q:Quest
const MINI:={"broken_trees":[1,"l","old-briarback"],"thorn_garden":[1,"r","thistle-queen"],"cliff_nest":[2,"l","cragjaw"],"widow_village":[2,"r","mist-widow"],"great_loom":[3,"l","loom-mother"],"warden_halls":[3,"r","tungsten-warden"],"keep":[4,"l","captain-nullblade"],"east_trap":[4,"r","pale-hunter"],"towers":[5,"l","sunspear"],"light_wall":[5,"r","emberweaver"],"dark_island":[6,"l","star-eater"],"arena_island":[6,"r","fallen-titan"]}
const LAIR:=["","hollow-stag","gravelmane","skyrend","void-regent","solmarch","himothy"]
const LAND:=["","the Briarwood","Greyfog Ridge","the Loomdeep","the Ghostwood","the Sunhold","the Starfall"]
const THIRD:=["","The ground turns deadly where it walks. Keep moving.","When it roars, hide behind a rock, or it blows you away.","It swings its broken chain through the whole hall. Stay close to it.","Dark holes open in the ground, and your set bonus is gone until you hit the real one five times.","The light bounces back off every broken pillar.","It eats a star every 30 seconds. Hit the falling star to stop it."]
## the Starless weapon: every boss of the first five areas holds one piece of it, always its own
const PIECE:=["",["Dark Heartwood","The heart of the Stag's oldest tree. It makes the handle.","6a4a30","9ae04a"],["The King's Claw","One claw of Gravelmane, harder than iron. It makes the edge.","d8d0c0","fff0d0"],["Wing Bone","A bone from Skyrend's wing, light as air. It makes the frame.","8fd8e8","d8f8ff"],["Crown Shard","A splinter of the Regent's crown. It holds the core in place.","8a50e0","d8a8ff"],["Bottled Light","The light from the jar in Solmarch's chest. It is the core.","ffc040","fff4c0"]]
func has(a:int)->bool:return G.S.get("sl_parts",{}).has(str(a))
func pieces()->int:return G.S.get("sl_parts",{}).size()
static func weapon(w)->bool:return w is Dictionary and (w.get("sl",false) or w.has("boss") and int(w.boss)<1000)
## can what you hold hurt the Starless Himothy? The dev weapon only counts in dev mode
static func can_hurt()->bool:return Ak.on() and G.dev() or not Ak.on() and weapon(G.own_weapon())
func owns()->bool:
	for w in G.S.weapons+G.S.inv:if weapon(w):return true
	for c in G.S.gear:for w in G.S.gear[c].get("weapons",[]):if weapon(w):return true
	return false
func forge(c:String)->void:   ## all five become one
	if pieces()<5:return
	G.S.sl_parts={};var w:=DB.boss_weapon(c,1000);w.sl=true;G.S.inv.append(w);G.stat("starless");G.save();G.ui.shut();G.busy=true;var P:=G.player;G.audio.play("craft")
	for i in 5:G.fx.rise(P.position+Vector3(0,.2,0),14,Color(PIECE[i+1][2]),.9,2.);G.audio.play("temper",-4.,.8+.1*i);G.stage.shake=.03;await G.get_tree().create_timer(.42).timeout
	G.audio.play("find");G.stage.shake=.12;P.rig.play("free_hold",1.6);G.fx.rise(P.position,70,Color("d8c8ff"),.7,2.6);G.fx.slash(P.position,0.,3.,360.,Color("b48aff"),Color.WHITE,.5);await G.get_tree().create_timer(1.1).timeout;G.busy=false
	await G.ui.show_card({"title":DB.iname(w),"icon":DB.icon(w),"text":"%d damage, and the only thing that can break Himothy's starlight in the starless night. It's in your bag."%int(DB.idmg(w))})
func quests(quest:Quest)->Dictionary:q=quest;return {}
func talk()->Dictionary:return {}
func here(id:String)->void:
	var S:=G.S
	if not dev_b.is_empty():
		if dev_b.map==id and G.dev():_arena.call_deferred();return
		dev_b={}
	if not S.starless or not q.map_opts(id).is_empty():return
	if S.night:
		if MINI.has(id):
			var m:Array=MINI[id];if S.sl_keys.has(str(m[0])+m[1]):return
			_wait(G.spawn(m[2],G.world.spot("boss"),{"lv":maxi(1,G.lv())}),func():_mini(m))
		elif id.length()==2 and id[0]=="d" and G.world.spots.has("Z"):
			var a:=int(id[1]);if S.sl_keys.has(id[1]+"l") and S.sl_keys.has(id[1]+"r"):_wait(G.spawn(LAIR[a],G.world.spot("Z"),{"lv":maxi(1,G.lv())}),func():_boss(a),THIRD[a])
	elif id=="d6":_wait(G.spawn("himothy",G.world.spot("Z"),{"lv":maxi(1,G.lv())}),_himothy)
## dev mode: one boss after another, always the same one, until you leave
var dev_b:={};var dev_at:=Vector3.INF
func arena(slug:String,map:String,hard:bool)->void:dev_b={"slug":slug,"map":map,"hard":hard};G.quest.stop();G.go(map,"")
func arena_now()->bool:   ## after a KO there: at once again
	if dev_b.is_empty() or dev_b.map!=G.map_id or not G.dev():return false
	G.enter(dev_b.map,"");return true
func _arena()->void:
	var me=G.world;var tr:=G.get_tree();var L:=dev_b;dev_at=G.world.spot("Z" if L.map.length()==2 else "boss");G.player.warp(G.world.slide(dev_at+Vector3(0,0,11),Vector2(.01,0),.5));G.player.face(Vector3(0,0,-1))
	while true:
		G.S.starless=G.S.starless or L.hard;var n0:bool=G.S.night;G.S.night=L.hard;var b:Boss=G.spawn(L.slug,dev_at,{"lv":maxi(1,G.lv())});G.S.night=n0
		G.fx.rise(b.position,40,Color("d8c8ff"),b.rad,2.);var won:=[false];await _wait(b,func():won[0]=true,"It gets back up each time you beat it.")
		if G.world!=me or not is_instance_valid(me) or dev_b!=L or not won[0]:return
		if L.slug=="himothy" and L.hard:
			await _toy()
			if G.world!=me or not is_instance_valid(me) or dev_b!=L:return
		G.audio.boss(false);G.ui.boss_bar(null);G.arena=Vector3.INF;G.no_exit=false;G.boss=null;G.player.hp=G.player.maxhp;G.player.flask=G.flask_max();G.ui.toast("%s comes back in five seconds."%DB.foe[L.slug].n);await tr.create_timer(5.,false).timeout
		if G.world!=me or dev_b!=L:return
func _wait(b:Boss,cb:Callable,say:="")->void:
	b.tgt=null;b.yaw=0.;b.rig.yaw=0.;b.rig.shown_yaw=0.;b.alpha=1.;var tr:=G.get_tree();var spot:=b.position
	while true:
		await tr.process_frame
		if not is_instance_valid(b):return
		if G.player.position.distance_to(b.position)<8. and not G.busy and not G.player.ko:break
	for e in G.enemies.duplicate():
		if is_instance_valid(e) and e!=b and e.position.distance_to(b.position)<34.:G.fx.puff(e.position,12,Color("c8c0d8"));G.enemies.erase(e);e.queue_free()
	b.begin();G.ui.banner(("Starless: " if b.star else "")+b.d.n,say if say!="" else "The enemies are harder than before." if b.star else "The Last Star, once more")
	while is_instance_valid(b) and b.alive():await tr.process_frame
	if not is_instance_valid(b):return
	for h in G.fx.haz:h.cancel()
	for e in G.enemies:if is_instance_valid(e) and e!=b and e.alive():e.no_pts=true;e.beaten()
	await tr.create_timer(1.4,false).timeout
	if not G.player.ko and G.world and G.world.spots.size()>0 and spot!=Vector3.INF:cb.call()
func row()->int:return DB.tier(maxi(1,G.lv()))   ## the harder bosses grow with your class
func _mini(m:Array)->void:
	var S:=G.S;var k:=str(m[0]);S.sl_keys[k+m[1]]=true;G.points(50);G.audio.play("key");G.player.rig.play("free_hold",1.6)
	for x in "mhcw":G.give(x+str(row()),10,G.player.position)
	var both:bool=S.sl_keys.has(k+"l") and S.sl_keys.has(k+"r")
	G.ui.banner("Half a Starless key","Tonight, the lair of %s is open."%LAND[m[0]] if both else "The other half is in %s."%LAND[m[0]]);G.save()
func _boss(a:int)->void:
	var S:=G.S;S.sl_keys.erase(str(a)+"l");S.sl_keys.erase(str(a)+"r");S.sl_beaten[str(a)]=int(S.sl_beaten.get(str(a),0))+1;G.points(100);G.give("sparks",20,G.player.position)
	if a==6 and G.lv()>=50:
		G.busy=true;var L:Array=DB.ELEM.keys().filter(func(e):return e!=S.elem);var c=await G.ui.say([["","Himothy left a second light behind. You can put it into Himothy's weapons, next to the first one. Which element do you want?"],{"ask":L.map(func(e):return DB.ELEM[e][0])}])
		S.elem2=L[c];if not S.elems.has(L[c]):S.elems.append(L[c])
		G.busy=false;G.audio.play("element");G.fx.rise(G.player.position,60,Color.html(DB.ELEM[S.elem2][2]),.7,2.4);G.ui.banner("A second element: "+DB.ELEM[S.elem2][0],"It works together with the first one in all of Himothy's weapons.");G.save()
	if a==6:_toy();return
	if a==6:return
	if has(a):
		for x in "mhcw":G.give(x+str(row()),20,G.player.position)
		G.ui.banner("%s beaten again"%DB.foe[LAIR[a]].n.split(",")[0],"You already have the piece this one drops, so you get materials.");G.save();return
	if not S.has("sl_parts"):S.sl_parts={}
	S.sl_parts[str(a)]=true;G.save();var n:=pieces();G.player.rig.play("free_hold",1.6);G.fx.rise(G.player.position,50,Color(PIECE[a][2]),.7,2.2)
	await G.ui.show_card({"title":PIECE[a][0],"piece":a,"text":"%s You have %d of the 5 pieces of a Starless weapon. %s"%[PIECE[a][1],n,"Take them to a forge and put them together." if n==5 else "Each boss of the first five areas drops a different one."]})
func _toy()->void:   ## Himothy fell in the starless night: he leaves you the dev weapon. Once in a story, and once each time dev mode is on
	var S:=G.S;if S.flags.has("toy"):return
	var me=G.world;S.flags.toy=true;G.game.opt["akopen"]=true;G.game.keep_t=.1;G.save();await G.get_tree().create_timer(2. if G.dev() else 4.,false).timeout
	if G.S!=S or not G.in_game:return
	var dv:bool=G.dev()
	if dv and G.world==me and not G.player.ko:Ak.take_(Ak.now());G.player.rig.play("free_hold",1.6);G.fx.rise(G.player.position,60,Color(Ak.KIND[Ak.now()].shot),.7,2.4)
	await G.ui.show_card({"title":Ak.nm(),"icon":Ak.icon(),"text":"Himothy leaves you the dev weapon. It isn't from this world, and it isn't fair at all. "+("It's in your hands now. In your real story you can switch it on in the settings." if dv else "You earned it. Switch it on in the settings, with any class and in any of your stories.")})
func _himothy()->void:
	var S:=G.S;S.beaten["b6"]=true;G.points(100);G.give("sparks",10,G.player.position)
	if S.flags.has("bw_"+S.cls):G.ui.banner("Himothy sleeps again","You already have Himothy's weapon for this class.");G.save();return
	S.flags["bw_"+S.cls]=true;_gift(DB.boss_weapon(S.cls,1000))
func _gift(w:Dictionary)->void:G.S.inv.append(w);G.audio.play("find");G.fx.rise(G.player.position,60,Color("fff0b0"),.7,2.4);G.player.rig.play("free_hold",1.6);G.ui.banner(DB.iname(w),"%d damage. It is in your bag."%int(DB.idmg(w)));G.stat("starless");G.save()
## what the map and the corner of the screen say
func note()->Array:
	var S:=G.S
	if not S.night:return ["Long Live the Thief","You finished the story. Rest at a fire to choose the starless night, or go and fight Himothy again."]
	var a:=int(G.world.j.area) if G.world else 0
	if a<1:return ["The Starless Night","Your old enemies are back, and they're stronger. You'll find them where you first met them. The bosses of the first five areas each hold a piece of a Starless weapon: %d of 5."%pieces()]
	var n:=int(S.sl_keys.has(str(a)+"l"))+int(S.sl_keys.has(str(a)+"r"));return ["The Starless Night","Beat both minibosses of %s again. Key halves: %d of 2"%[LAND[a],n] if n<2 else "You have both halves of the key. Go to the lair of %s.%s"%[LAND[a],"" if a!=6 or owns() else " But only a Starless weapon can hurt Himothy. You have %d of its 5 pieces."%pieces()]]
func mark()->Vector3:
	var S:=G.S;if not S.night and G.map_id=="d6" and G.boss==null and G.world and not G.busy:return G.world.spot("Z")
	if not S.night or G.world==null or G.busy or int(G.world.j.area)<1:return Vector3.INF
	var a:=int(G.world.j.area);var to:=""
	for m in MINI:if MINI[m][0]==a and not S.sl_keys.has(str(a)+MINI[m][1]):to=m;break
	if to=="":to="d%d"%a
	if to==G.map_id:return G.world.spot("Z" if to[0]=="d" and to.length()==2 else "boss") if G.boss==null else Vector3.INF
	return q.way(to)
