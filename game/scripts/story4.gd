extends Tale
## The Ghostwood
const WOOD:=Color(.80,.76,.96)
func quests(quest)->Array:
	q=quest
	return [
	{"id":"g1","title":"Marked in Dimwick","area":4,"first":true,"why":"The Blinkshades have marked six people in this town. Help them before the marks burn down.","steps":[
		{"map":"dimwick","text":"Reach each marked person before the Blinkshades do.","fn":marks,"empty":true,"quiet":true,"at":"south","way":"Take the north door in the Warden's Halls up into the Ghostwood.","stay":"Somebody here is marked. You can't leave now."}]},
	{"id":"g2","title":"The Trees Remember","area":4,"give":{"w4":30,"h4":20},"steps":[{"map":"west_path","text":"Follow the laughing ghost through the woods, and stay in his light.","fn":trees,"at":"start","quiet":true,"tint":NIGHT,"stay":"The path behind you is gone. Follow the light."}]},
	{"id":"g3","title":"Three Curses","area":4,"give":{"c4":30},"steps":[{"map":"witch_circle","text":"Find the witch's three curses and carry them to her circle.","fn":curses,"at":"start"}]},
	{"id":"g4","title":"Open Cells","area":4,"give":{"m4":30},"steps":[{"map":"keep","text":"Get into the Void Regent's keep and free his prisoners.","fn":cells,"at":"start","quiet":true}]},
	{"id":"s8","title":"Supper at the Keep","area":4,"scene":true,"steps":[{"map":"in_keep","text":"The ghosts sent you to the kitchen. Something smells like soup.","fn":supper,"quiet":true}]},
	{"id":"g5","title":"The Captain's Oath","area":4,"steps":[{"map":"keep","text":"Captain Nullblade guards one half of the key and is waiting for you in the yard.","fn":captain,"quiet":true}]},
	{"id":"g6","title":"Hunt the Hunter","area":4,"steps":[{"map":"east_trap","text":"The other half of the key is lying on the path, right where you would find it. That's a little too easy.","fn":hunt,"at":"start"}]},
	{"id":"s9","title":"Corvin Looks Away","area":4,"scene":true,"steps":[{"map":"east_trap","text":"Corvin Vale is coming up the road to talk to you.","fn":corvin,"quiet":true}]},
	{"id":"g7","title":"The Black Pond","area":4,"give":{"m4":30},"steps":[{"map":"black_pond","text":"Get the pages back before the Soul Leeches drink the ink.","fn":journal,"at":"start"}]},
	{"id":"g8","title":"The Void Regent","area":4,"pts":250,"steps":[{"map":"d4","text":"Go down to the Void Regent and stop him.","fn":regent,"way":"Take both halves of the key to the sealed gate at the Black Pond."}]},
	{"id":"s10","title":"The Long Walk Out","area":4,"scene":true,"steps":[{"map":"keep","text":"Walk out.","fn":walk_out,"fresh":true,"dark":true,"at":"hall","empty":true,"quiet":true,"tint":Color(.62,.60,.86),"stay":"Remy came all the way from Starbrook. She's waiting at the gate."}]},
	]
func talk()->Dictionary:
	return {
	"wick":[["","The things in these woods can't stand the light. That's why there's a candle in every window. Keep one with you."],["g1","I'm Wick Waxman, and I make candles. The Regent used to buy all of them. I think he sits up the whole night.","I once asked him what he does with so many candles. He said, \"I stay awake.\" He didn't say why."],["b4_done","I lit the big candle for him last night. You can be angry with me if you want. He was always good to us."]],
	"ida":[["g1","As long as the Regent was healthy, no monster ever came into Dimwick. I think you should know that."],["g8","You look like someone who has made up their mind. So did he, when he was young."]],
	"grim":[["g1","My name is Grim. My mother thought it was funny. I'm really quite a cheerful person.","That mark was on my own door, and I tried to laugh about it. I'm glad you came."]],
	"pip":[["g1","People here aren't afraid of the dark. We're afraid of what might happen if the Regent stops watching it."],["g4","My uncle lives in the keep! He went there all by himself, nobody made him. He says that the soup is really good."]],
	"lark":[["g1","Some monsters here don't mind fire at all. If your weapon has an element, take a second one with you, just in case."]],
	"sage":[["g1","The witch in the woods is really nice. She has been the Regent's neighbor for forty years, and she says he's a good one."]],
	"hazel":[["g1","The trees here remember what they have seen, and sometimes they show it to you. So if you see a ghost, it's only a memory."]],
	"w4a":[["","We leave our lamps on all night. If a light goes out, we go and see if everyone is all right."]],"w4b":[["","The Regent came to my wedding. He stood in the back, left early, and gave us a silver spoon."]],"w4c":[["","Both of my boys went to the keep and gave some of their magic. They came home tired, and very proud of themselves."]],
	}
# ---------------------------------------------------------------- Marked in Dimwick
func marks()->void:
	var W=G.world;var P:=G.player;q.scene_on();q.cam(P.position+Vector3(0,0,-5));await q.wait(.8)
	await q.say(["|This is Dimwick, a town in the middle of the Ghostwood. A candle burns in every window, and behind every candle, somebody is watching you.","ida|Stop, don't come any closer! I'm Ida. The Blinkshades put a mark on me and on five others.","ida|When a mark burns down, they come and take you."]);q.scene_off()
	var ids:=["wick","ida","grim","pip","lark","sage"];var sl:=["chandler","folk","folk","folk","folk","folk"];var spots:=["m1","m5","m3","m6","m4","m2"];var hp:=DB.at(DB.ND,maxi(1,G.lv()))*26.;var M:=[]
	for i in 6:var at:=walkable(spots[i]);var n=q.npc(sl[i],ids[i],at,0.);n.face_you=false;var w=q.ward(n,hp,.5);M.append({"n":n,"w":w,"t":0.,"st":0,"E":[]})
	var said:=["It was on my door this morning. I thought some child had drawn it.","I told you to go away. I'm so glad you didn't listen.","I tried to laugh about it. It didn't help. Thank you.","I wasn't scared! I only closed my eyes for a moment.","I thought there were nine of them. There were three. They're very fast.","The Regent never let them get past the first tree. Not once."]
	var nxt:=0;var wait:=1.;var done:=0;q.obj("A mark burns over whoever is next. Get there before it burns down.")
	while done<6:
		var dt=q.dt();wait-=dt;var mark_=null;var best:=1e9
		if wait<=0. and nxt<6:var m:Dictionary=M[nxt];m.st=1;m.t=13.;nxt+=1;wait=15. if nxt<4 else 10.;G.audio.play("notice");G.ui.toast("The mark is on %s!"%str(ids[nxt-1]).capitalize());G.ui.pop(m.n,"!")
		for i in 6:
			var m:Dictionary=M[i];var n:Npc=m.n
			if m.st==1:
				m.t-=dt;if q.luck(.5):G.fx.rise(n.position+Vector3(0,1.6,0),1,Color("b060ff"),.3,1.2)
				if m.t<best:best=m.t;mark_=m
				if m.t<=0. or (P.position.distance_to(n.position)<5. and m.t<10.5):
					m.st=2;var c:=2 if i<3 else 3;m.E=[]
					for k in c:var a:=TAU*k/c+.4;var e:=G.spawn("blinkshade",G.world.slide(n.position,Vector2(cos(a),sin(a))*3.4,.6),{"awake":true});e.maxhp*=.55;e.hp=e.maxhp;e.home=n.position;m.E.append(e);G.fx.puff(e.position,14,Color("8050c0"));if m.t<=0. or k==0:e.tgt=m.w
					G.audio.play("blink")
			elif m.st==2:
				best=-1.;mark_=m;if m.w.hp<=0.:await q.again("The mark goes out, and so does a candle.")
				if not m.E.any(func(e):return is_instance_valid(e) and e.alive()):m.st=3;done+=1;wait=minf(wait,2.2);G.wards.erase(m.w);G.audio.play("level",-8.);G.fx.rise(n.position,20,Color("ffd070"),.5,1.6);G.ui.toast("%s: \"%s\""%[ids[i].capitalize(),said[i]]);n.face_you=true;P.heal(P.maxhp*.12)
		q.mk=mark_.n if mark_ else null;q.note="Safe: %d of 6%s"%[done,"" if mark_==null or best<0. else "\nThe mark burns down in %d seconds"%int(ceil(best))];await q.f()
	q.note="";q.mk=null;await q.wait(.8);q.scene_on();var c0=W.spot("plaza");var wi=q.get_npc("wick");q.cam(c0);wi.path.clear();wi.position=walkable(c0+Vector3(1.6,0,1.2));q.get_npc("ida").position=walkable(c0+Vector3(3.2,0,.4));q.get_npc("grim").position=walkable(c0+Vector3(-3.,0,.2));await q.you_to(c0+Vector3(-.9,0,3.8),wi)
	await q.say(["wick|All six of us are still here, thanks to you. I'm Wick Waxman, the candle maker. Take as many candles as you can carry.","ida|It didn't used to be like this. The Void Regent kept them away from us. Every night, he walked along the edge of the woods, even in the snow.","ida|But he doesn't come anymore. They say he's so weak now that he can hardly get out of his chair."]);var k=await q.ask([],["The Regent takes your magic. Why do you defend him?","Did the Regent tell you why he does all this?"])
	await q.say(["wick|He never took it. He came and asked for it, and he thanked every one of us. Does that sound like a thief to you?" if k==0 else "wick|No. I asked him once. He said that I would sleep better if I didn't know.","|You don't know what to think. Everyone else calls him a monster. These people live right next to him, and they miss him.","wick|You helped us, so we'll help you, whatever you came here to do. From now on, you get a share of everything we find in the woods."])
	q.town(4);G.ui.banner("Dimwick is your ally","The people here now gather Voidsteel and Ghostwood for you.");await q.wait(2.6);q.scene_off()
# ---------------------------------------------------------------- The Trees Remember
func trees()->void:
	var W=G.world;var P:=G.player;q.obj("Somebody is laughing in the woods. Go and see who it is.","a1");await q.near("a1",5.);var g=q.npc("young","young",walkable("a1"),PI);g.face_you=false;g.rig.param("ghost",1.);G.audio.play("enchant",-4.);q.scene_on();q.cam(g)
	await q.say(["|A young man is standing on the path, and you can see the trees right through him. He is a memory. The woods are showing you something.","|He waves at you to follow. Then he runs, and the path behind him goes dark."]);q.scene_off();var L=q.prop("lamp4",g.position,0.,.01,false);var gl=W.glow(g.position.x,g.position.z,5.4,Color("c8b0ff"),.03,.5)
	var route:=["a2","a3","a4","a5","a6"];var mem:={"a2":["|He kneels down in front of a door that isn't there anymore, and he picks a lock with a tiny piece of wire.","young|There! Eleven locks, and I opened them all. That's the Crown's treasure room, and nobody has ever gotten this far!"],"a3":["|He walks along the top of a wall with his arms stretched out, like a child on a fence.","young|There are two guards. One is asleep, and the other one is writing a love letter. This is almost too easy."],"a4":["|He opens a box as big as a coffin. A bright light falls on his face, and he stops laughing.","young|You're a star. A real one! They locked you up in a box, down here in the dark?"],"a5":["|Now he's running with the star in his arms. Somewhere far behind him, people are shouting.","young|They'll sing songs about this! Alden, the thief who robbed the Crown and gave the light back to everyone!"],"a6":["|Suddenly he stops. He looks up through the branches and counts the stars.","young|That's strange. There was another one up there, just a second ago. Where did it go?"]}
	var out:=0.;var sp:=0.;q.obj("Follow him, and stay in his light. There are monsters in the dark.")
	for s in route:
		var way:Array=Sneaker.route(g.position,walkable(s));g.walk(way,3.3)
		while g.path.size()>0 or P.position.distance_to(g.position)>5.:
			var dt=q.dt();var d:=P.position.distance_to(g.position);gl.position=Vector3(g.position.x,gl.position.y,g.position.z);q.mk=g;if q.luck(.4):G.fx.rise(g.position,1,Color("d8c0ff"),.4,1.6)
			if d>9. and g.path.size()>0:g.spd=0.1
			else:g.spd=3.3
			if d>5.4:
				out+=dt;sp-=dt;q.note="You're outside the light!"
				if out>1.2 and sp<=0.:sp=5.;var e:=G.spawn("shadow-stalker",walkable(P.position+Vector3(randf_range(-4,4),0,3.5)),{"awake":true});e.maxhp*=.6;e.hp=e.maxhp;G.audio.play("blink")
			else:
				out=0.;sp=minf(sp,1.);q.note=""
				for e in G.enemies.duplicate():
					if is_instance_valid(e) and e.slug=="shadow-stalker" and e.position.distance_to(g.position)<4.6 and e.alive():e.take(e.maxhp*dt*.5,g.position,{"quiet":true})
			await q.f()
		q.note="";q.scene_on();q.cam(g);g.yaw=0.;await q.wait(.3);await q.say(mem[s]);q.scene_off()
	q.scene_on();await q.say(["|He looks at you, or at someone who stood there long ago. He isn't laughing anymore.","young|It'll be fine. It's only one star, right?"]);await q.fade_npc(g);gl.queue_free();W.drop_prop(L);await q.say(["|Alden. So the Void Regent had a name once. He was a thief like you, and he stole that star from the Crown to give it back.","|And on the night he opened the box, the stars began to go out."]);q.scene_off()
# ---------------------------------------------------------------- Three Curses
func curses()->void:
	var W=G.world;var P:=G.player;var at:=walkable("circle");var w=q.npc("ghostwood-witch","witch",at,0.);w.face_you=true;q.obj("Talk to the witch in the stone circle.",w);await q.near(w,4.5);q.scene_on();await q.you_to(walkable(at+Vector3(-1.4,0,2.8)),w)
	await q.say(["witch|Come closer, dear. I'm the witch of the Ghostwood. You're looking for the safe path to the Regent's keep, I suppose. I can show it to you.","witch|But first I need your help. Three of my old curses are still lying around in the woods, and my knees are too bad to go and get them.","witch|Bring all three to my circle, and I'll put an end to them. But be careful. You will feel each of them while you carry it."]);q.scene_off();var n:=[0];var names:=["You carry the Curse of Leaden Feet. You walk as if through deep water.","You carry the Curse of the Small Hours. It feels like the middle of the night.","You carry the Curse of the Stiff Back. You can't roll."];var A:=[];var sp:=[4.]
	for i in 3:
		var p:=walkable("c%d"%(i+1));var pr=q.prop("jar",p,0.,1.2,false);var gl=W.glow(p.x,p.z,1.6,Color("a040ff"));A.append([p,"Pick up the curse",func():
			W.drop_prop(pr);gl.queue_free();n[0]+=1;G.audio.play("quest",-6.);G.ui.toast(names[n[0]-1]);G.fx.rise(P.position,30,Color("a040ff"),.6,2.)
			if n[0]==1:P.mods.run-=.28
			if n[0]==2:q.tint=Color(.42,.40,.72)
			q.fight([["ghostwood-witch",p+Vector3(5,0,-1)],["shadow-stalker",p+Vector3(-5,0,-1)]] if i==1 else [["shadow-stalker",p+Vector3(4,0,-2)],["shadow-stalker",p+Vector3(-4,0,-2)]])])
	var ev:=func(_d):
		if n[0]>=3:P.dash_n=0;P.dash_cd=.5
	q.every(ev);q.obj("Collect the three curses in any order. You will feel them until you bring them to the witch.");await q.each(A,"Curses",2.);q.obj("Carry the curses to the witch's circle.",w);q.set_meta("goal",at);await q.near(w,3.4);q.remove_meta("goal");q.scene_on();await q.you_to(walkable(at+Vector3(-1.4,0,2.8)),w);n[0]=0;P.refresh();var t0=q.tint
	for k in 40:q.tint=t0.lerp(WOOD,k/39.);if k%3==0:G.fx.rise(P.position,4,Color("a040ff"),.5,2.4);await q.wait(.03)
	q.tint=Color.WHITE;await q.say(["witch|There, now they can't hurt anyone. That feels better, doesn't it? Thank you, dear.","witch|So you're going to see the boy. That's what I still call him. We've been neighbors for forty years, and he always asks if I need firewood.","you|The Void Regent is draining all the magic out of this land. I have to stop him.","witch|Is that what people say? Then ask yourself this. If he takes so much magic for himself, why is he so weak?","witch|Go north from the town, past the three stones. That path is safe. And please be polite to him. He's had a hard life."]);q.scene_off()
# ---------------------------------------------------------------- Open Cells
## a memory of somebody: it comes slowly, and you can look through it
func shade(slug:String,id:String,p:Vector3,yaw:=0.)->Npc:
	var n=q.npc(slug,id,p,yaw);n.face_you=false;n.rig.param("ghost",1.);n.rig.param("gone",1.);n.rig.param("glow_line",0.);G.audio.play("enchant",-8.);G.fx.rise(p,16,Color("b8d0ff"),.5,1.4);_show(n);return n
func _show(n:Npc)->void:
	var t:=0.
	while t<1.1 and is_instance_valid(n):t+=q.dt();n.rig.param("gone",1.-minf(1.,t/1.1));await q.f()
func cells()->void:
	var W=G.world;var P:=G.player;q.obj("Get into the yard of the Regent's keep.","boss");await q.near("boss",9.);q.scene_on();q.cam("boss");await q.say(["|This is the keep of the Void Regent. The walls are black, and only a few purple lamps are burning. Voidsteel Knights guard the way to the cells.","|They raise their shields and wait for you. Be careful. If you hit a raised shield, it hits you back."]);q.scene_off();var c=W.spot("boss")
	for e in G.enemies.duplicate():
		if is_instance_valid(e) and e.slug=="voidsteel-knight":G.enemies.erase(e);e.queue_free()
	var E:=[];var spared:=[0];var last:=[c]
	for p in[c+Vector3(-3.4,0,-1),c+Vector3(3.4,0,-1)]:E.append(G.spawn("voidsteel-knight",walkable(p),{"awake":false}))
	var down:=[]
	var ev:=func(_d):
		for e in E.duplicate():
			if not is_instance_valid(e):E.erase(e);continue
			if e.alive() and e.hp<e.maxhp*.34:
				E.erase(e);G.enemies.erase(e);var n=q.npc("voidsteel-knight","vk%d"%down.size(),e.position,e.yaw);n.sit=true;n.face_you=false;last[0]=e.position;G.fx.puff(e.position,12,Color("b0a0d0"));G.audio.play("clang");e.queue_free();G.points(10);down.append(n);spared[0]+=1;G.ui.pop(n,"I yield.");G.ui.toast("The knight dropped the sword and gives up. You let the knight go." if spared[0]==1 else "Another knight gives up.")
			elif not e.alive():last[0]=e.position;E.erase(e)
	q.every(ev);q.obj("Get past the knights in the yard.","boss")
	while E.size()>0:q.mk=E[0];await q.f()
	G.ui.toast("Two more knights come out of the keep!")
	for p in[W.spot("hall")+Vector3(-2.5,0,6),W.spot("hall")+Vector3(2.5,0,6)]:E.append(G.spawn("voidsteel-knight",walkable(p),{"awake":true}))
	while E.size()>0:q.mk=E[0];await q.f()
	var kp:=walkable(last[0]+Vector3(.9,0,.9));var kr=q.prop("keyring",kp,20.,1.4,false);kr.position.y=.06;var gl=W.glow(kp.x,kp.z,1.3,Color("ffd070"));q.obj("One of the knights dropped the keys to the cells.",kp);await q.use(kp,"Take the keys",2.);W.drop_prop(kr);gl.queue_free();G.audio.play("key");G.ui.toast("You have the keys to all four cells.")
	var in_:=func(i:int)->Vector3:return W.spot("k%d"%i)
	for i in[1,2,3,4]:
		var d:Vector3=W.spot("kd%d"%i);var k:Vector3=in_.call(i);q.obj(["Open the first cell.","Open the second cell.","Open the third cell.","Open the last cell."][i-1],d);q.note="Cells: %d of 4"%(i-1);await q.use(d,["Try the keys","Read the note on the door","Open the door","Open the door"][i-1],2.1);q.scene_on();P.face(W.leafs["cell%d"%i].mid-P.position)
		if i==1:
			P.rig.want_kneel=true
			for j in 3:P.rig.play("free_reach",.7);G.audio.play("tick",-2.,.8+.15*j);await q.wait(.55)
			P.rig.want_kneel=false;await q.say(["|You try one key after the other. None of them fits."]);W.swing("cell1");await q.wait(.9);await q.say(["|Then the door swings open by itself. It was never locked."])
		else:
			if i==2:await q.say(["|\"Please let her rest,\" the note says. \"She has given a lot this week.\""])
			if i==4:await q.say(["|This door isn't locked, either."])
			W.swing("cell%d"%i);await q.wait(.8)
		q.scene_off();q.obj("Go in.",k);await q.near(k,1.5);q.scene_on();q.cam(k+Vector3(.9,0,.6))
		match i:
			1:
				await q.say(["|There's a rug in here, an armchair, and a shelf full of books. But nobody is inside."]);var a=shade("folk","abel",k+Vector3(1.35,0,-.9),-.2);await q.wait(1.3);P.face(a.position-P.position)
				await q.say(["|Then an old man appears next to the chair, and you can see the wall right through him. He's a memory, like the ghost in the woods.","abel|Is it my turn again? Oh. No, I suppose it isn't. I've been dead for twelve years.","you|Did the Regent lock you up in here?","abel|Lock me up? Did you try the door? I came here because I wanted to help him, and I stayed until I was old. It was a good room, and I had good books.","abel|Go and say hello to the others. But please be quiet next door. She needs her sleep."])
			2:
				await q.say(["|A candle burns beside the bed. It must be old, but it hasn't gotten any shorter."]);var a=shade("folk","nan",k+Vector3(2.6,0,-1.9),0.);a.lay(k+Vector3(2.6,0,-1.9),true,2);a.rig.param("ghost",1.);await q.wait(1.3)
				await q.say(["|A woman is asleep under the blanket. She is a memory, too. She smiles and talks in her sleep.","nan|Five more minutes. Then I'll get up and give him a little more light. He looked so tired yesterday.","|You go out on your toes, even though you can't wake her anymore."])
			3:
				var a=shade("folk","tobb",k+Vector3(.4,0,-1.45),PI*.5);a.seat=11.;await q.wait(.3);var b=shade("folk","jory",k+Vector3(2.6,0,-1.45),-PI*.5);b.seat=11.;await q.wait(1.3)
				await q.say(["|Two brothers are sitting over a game of checkers, and neither of them looks up.","tobb|Quiet, please. I'm thinking about my move.","jory|He has been thinking about it for thirty years.","tobb|You there! You still have hands that can hold something. Which piece should I move?"]);var w=await q.ask([],["The one in the corner.","The one in the middle."]);P.rig.play("free_reach",1.);await q.wait(.6);G.audio.play("tick",0.,.7);await q.wait(.25);G.audio.play("tick",0.,.8);await q.wait(.25);G.audio.play("tick",0.,.95)
				await q.say(["|You move the piece. It jumps over three others in a row, and the game is over.","tobb|I won! After thirty years, I finally won!" if w==1 else "jory|Ha! That was the wrong one, Tobb. I won!","jory|Set them up again, brother. We still have time." if w==1 else "tobb|Set them up again, Jory. We still have time."])
			4:
				await q.say(["|Nobody lives in this room. The bed is freshly made, and a letter is lying on the pillow."]);await q.you_to(k+Vector3(1.75,0,-1.5),k+Vector3(2.6,0,-2.4),true);P.rig.play("free_reach",1.);await q.wait(.5)
				await q.say(["|\"To whoever comes next: Thank you. I know how much I'm asking of you. There's an extra blanket under the bed, and supper is ready when it gets dark. You can leave whenever you want.\"","|It's written in a small, neat hand. You've seen this handwriting before, in the letters in the Warden's Halls."])
		q.scene_off()
	q.note="";var h=W.spot("hall")+Vector3(0,0,1.);q.obj("The ghosts are waiting for you in front of the big door.",h);await q.near(h,6.);q.scene_on();var N:=[]
	for g in[["folk","abel",-1.3,0.,PI*.5],["folk","nan",-3.4,-1.2,.5],["folk","tobb",3.2,-1.3,-.4],["folk","jory",4.5,-.6,-.5]]:
		var o=q.get_npc(g[1])
		if o:
			if o.lie:o.get_up()
			q.bye(o)
		N.append(shade(g[0],g[1],h+Vector3(g[2],0,g[3]),g[4]))
	var al=shade("void-regent","regent_",h+Vector3(1.3,0,0),-PI*.5);N.append(al);var jr=q.prop("jar",h+Vector3(0,0,.1),0.,1.2,false);await q.you_to(h+Vector3(-.4,0,3.6),h);q.cam(h+Vector3(0,0,1.));await q.wait(1.)
	await q.say(["|They want to show you something. The old man stands in front of an empty glass jar, and across from him stands the Void Regent, many years ago."]);var t:=0.;var gj=W.glow(jr.position.x,jr.position.z,1.6,Color("ffe9a0"))
	while t<2.2:
		t+=q.dt();G.fx.spark(N[0].position+Vector3(.35,1.,.1),1,Color("ffe9a0"),1.2,.6,Vector3(1.6,-.4,0));await q.f()
	G.audio.play("find");await q.say(["|The old man holds his hand over the jar, and a little light flows out of his fingers and fills it."]);al.sit=true;await q.wait(.9)
	await q.say(["regent_|Thank you, Abel. That will help me through the winter. Please sit down now, you're pale.","abel|Don't worry about me. When did you sleep last?","|The Regent doesn't answer. He bows once more, picks up the jar, and fades away."]);W.drop_prop(jr);gj.queue_free();await q.fade_npc(al);N.erase(al);N[0].yaw=0.
	await q.say(["you|You're free. You can all go home now.","abel|We always were. Nobody ever locked us in. We stayed because he was kind to us, and because he needs help.","abel|There are living people here, too. Go through the big door behind us. It's almost time for supper.","|So nobody forced these people. They gave the Regent their light because they wanted to. But what does he need it for?"])
	for n in N:q.fade_npc(n)
	await q.wait(1.2);G.S.flags["spared"]=spared[0];q.scene_off()
func supper()->void:
	var W=G.world;var P:=G.player;var S:=[["folk","uncle","s1",0.],["folk","draught1","s2",0.],["folk","draught2","s3",PI]]
	for i in 3:var n=q.npc(S[i][0],S[i][1],W.spot(S[i][2]),S[i][3]);n.face_you=false;n.seat=12.
	var no=q.npc("nodd","nodd",W.spot("pot")+Vector3(1.0,0,.5),PI);no.face_you=false;q.obj("Talk to Nodd at the soup pot.",no);await q.near(no,3.2);q.scene_on();no.face_you=true;await q.you_to(no.position+Vector3(.9,0,2.2),no);q.cam(no.position+Vector3(.8,0,1.6))
	await q.say(["nodd|It's you, thief! Do you remember me? I'm Nodd. Come in and sit down, there's enough soup for everyone!","nodd|It's leek and potato. I cook here now. Most people are very hungry after they've given some of their light."]);var y=W.spot("you");await q.fade_out(.3);P.warp(y);P.yaw=PI;P.rig.yaw=PI;P.rig.seat=12.;P.rig.settle();q.walk(no,[W.spot("table")+Vector3(-3.9,0,.6)],3.,false);no.position=W.spot("table")+Vector3(-3.9,0,.6);no.path.clear();no.yaw=PI*.5;no.face_you=false;q.cam(W.spot("table")+Vector3(-.2,0,.6));await q.wait(.4);await q.fade_in(.4)
	await q.say(["uncle|So you're the new one? You're so young! Don't worry, it doesn't hurt. You're only tired for a day, as if you had been swimming.","you|I didn't come here to give him my light.","uncle|You didn't? Then what did you come here for?"]);var k=await q.ask([],["(Say nothing and eat the soup.)","I came here to stop him."])
	await q.say(["|Nobody asks you again. They pass you the bread. It's really good soup." if k==0 else "nodd|Stop him? But then who would... No, I'm not allowed to talk about it. Please, just go and see him first.","uncle|He used to eat with us every evening. He knew all our names, and he always asked how my knees were.","|There's an empty chair at the end of the table, with a clean plate in front of it. Nobody has sat there for a long time.","nodd|He never leaves his chair down in the hall now. I bring him soup every day, and he says that he isn't hungry."]);await q.fade_out(.3);P.rig.seat=0.;P.warp(y+Vector3(-1.2,0,1.5));for n in[no]:n.face_you=true
	await q.fade_in(.4);q.scene_off()
# ---------------------------------------------------------------- The Captain's Oath
func captain()->void:
	var W=G.world;var P:=G.player;q.obj("Captain Nullblade is standing in the yard, alone.","boss");await q.boss("captain-nullblade","boss",{"say":["captain|That's far enough, thief. I'm Captain Nullblade, and I guard the Void Regent. I'm asking you to turn around.","you|Why?","captain|I gave him my word that I would never tell. So all I can do is ask you a second time. Please, turn around.","captain|And now a third time. I'm not asking because I'm afraid of you. I'm asking because of what will happen if you win.","captain|Then we'll fight, just the two of us. When my blade glows, stop hitting me. I would throw your own attack back at you."],"at_half":"The Captain doesn't say a word. The blade glows for longer now."});q.won("m4a");var at:=walkable("boss");for e in G.enemies.duplicate():if is_instance_valid(e) and e.slug=="captain-nullblade":at=e.position;G.enemies.erase(e);e.queue_free()
	var c=q.npc("captain-nullblade","captain",at,0.);c.sit=true;c.face_you=false;q.scene_on();q.cam(at);await q.wait(.6)
	await q.say(["captain|Enough. You've won, and I give up. I've never had to say that before.","captain|He told me to guard this key with my life. And then he told me that my life was worth more than the key.","captain|Here, take it. This is one half. The other half was stolen from us by a pale hunter, who has been following you for a long time.","you|What would you tell me if you were allowed to?","|The Captain is quiet for a long time.","captain|That he hasn't slept in years. And that you should talk to him before you draw your weapon."]);q.key_half(4,"l");await q.wait(2.);q.scene_off();G.S.flags["captain"]=true
# ---------------------------------------------------------------- Hunt the Hunter
func hunt()->void:
	var W=G.world;var P:=G.player;var tr:=walkable("trap");var k=q.prop("sign",tr,0.,.01,false);var gl=W.glow(tr.x,tr.z,1.8,Color("ffd070"))
	if not q.passed("trap"):
		q.obj("Look at the thing that's lying on the path.",tr);await q.near(tr,7.);q.scene_on();q.cam(tr);await q.say(["|It's the other half of the black key. It's lying in the middle of the path, on a clean white cloth.","|A thin silver thread is tied to it, and the other end disappears between the trees.","|It's a trap, and you're supposed to walk right into it. But maybe you can turn it around."]);q.scene_off();q.obj("Hunters go after marked people. Take the mark from a Blinkshade.");var p:=walkable(tr+Vector3(9,0,5));var E=q.fight([["blinkshade",p],["blinkshade",p+Vector3(2.4,0,-1.6)]]);await q.beat(E);G.ui.toast("You're holding the mark. It's trying to stick to somebody.");G.audio.play("find");q.obj("Put the mark on the bait.",tr);await q.use(tr,"Put the mark on the cloth",2.3)
		G.fx.rise(tr,24,Color("b060ff"),.6,1.6);q.obj("Hide between the trees and wait for the Hunter.","boss");await q.near("boss",9.);q.scene_on();q.cam(tr);var h=q.npc("pale-hunter","pale",walkable(tr+Vector3(-3.4,0,-1.)),1.);h.face_you=false;h.rig.param("ghost",1.);await q.wait(1.2);await q.say(["|A pale figure steps out of nowhere. It's the one that has been following you since the Briarwood. It looks for you beside the cloth.","|The Hunter bends down to the key, and the mark jumps onto the Hunter's hand. Now the trap is yours."]);G.audio.play("blink");for i in 3:G.fx.puff(h.position+Vector3(randf_range(-1,1),0,randf_range(-1,1)),14,Color("8050c0"))
		await q.wait(.5);await q.say(["pale|Very clever. You caught me with my own trap."]);q.bye(h);q.scene_off();q.mark_here("trap","boss")
	q.obj("Face the Pale Hunter.","boss");await q.boss("pale-hunter","boss",{"stay":"pale","r":12.,"say":["pale|I'm the Pale Hunter. I've been behind you since the Briarwood, and I've watched you break every seal.","pale|I have nothing against you, thief. Somebody is paying me to follow you, and to get rid of you when the time comes.","|The Hunter splits into three, but only one of them is real. The ground is soft here. Look for the one that leaves footprints."],"at_half":"The mist gets thicker, and the footprints are harder to see!"});q.won("m4b");W.drop_prop(k);gl.queue_free();q.scene_on()
	await q.say(["pale|I give up. In all these years, you're the first one who ever caught me.","pale|The key is yours. And take this letter, too. You should know who hired me.","|It's a contract. The Hunter gets a bag of gold to get rid of you, as soon as the Void Regent is dead. It's tied with a blue ribbon.","|You take out the Queen's pardon and hold it next to the contract. They have the same ribbon, the same ink and the same date.","|So the Queen never wanted to forgive you. She signed the pardon and the contract on the same day, at the same table."]);G.S.flags["contract"]=true;await q.key_drop(4,"r",tr,"Pick up the half of the black key.");await q.wait(1.8)
func corvin()->void:
	var W=G.world;var P:=G.player;var c0:=walkable("boss");var c=q.npc("corvin","corvin",walkable(c0+Vector3(7,0,1.4)),-PI/2);q.scene_on();c.walk([walkable(c0+Vector3(2.4,0,.8))],2.6);q.cam(c0+Vector3(1.,0,.5));await q.you_to(walkable(c0+Vector3(-.6,0,1.)),c);await q.wait(1.6)
	await q.say(["corvin|There you are, thief. I have to warn you. The Queen has sent an army, four hundred soldiers. They're right behind me on the road.","corvin|I stopped at the Regent's keep on my way. I wanted to see his dungeons, so that I could write about them in my report.","corvin|They have rugs in there. An old man offered me soup. I asked him who had locked him in, and he laughed at me. I don't understand it."]);var k=await q.ask([],["(Show him the contract.)","The Queen lied to both of us."])
	await q.say(["corvin|I wrote the date on this myself. She told me it was a bill for a horse. She used my own hand to have you killed." if k==0 else "corvin|She promised that you would be safe. And she promised that my sister would come home. If one of those was a lie, then what about the other?","corvin|You know what? I believe I've lost you. You ran south, over the Ridge. I saw it with my own eyes.","corvin|I'll lead the army that way. It's a terrible road, and there's a river. That should give you a few days. Find out the truth, thief.","corvin|Good night. I was never here."]);c.walk([walkable(c0+Vector3(12,0,2))],2.4);await q.wait(2.6);q.scene_off();G.S.flags["corvin_doubts"]=true
# ---------------------------------------------------------------- The Regent's Journal
func journal()->void:
	var W=G.world;var P:=G.player;q.scene_on();await q.say(["|This is the Black Pond. Fat Soul Leeches crawl along the edge, and they're carrying pages with writing on them.","|They're drinking the ink right off the pages! Get them back before the words are gone."]);q.scene_off();var E:=[];var txt:=["\"Year four. They call me the Void Regent now, and children are afraid of me. I never wanted that.\"","\"I only stole the star to give its light back. To everyone, for free. It was a good plan.\"","\"Nobody told me what the star was for. It was holding something shut. And I took it away.\"","\"It stays asleep as long as I hold it down. That takes more magic every year. If I let go, it will wake up.\"","\"I'm so tired. One day, somebody will come to stop me. Then I must tell them first of all that\""]
	for i in 5:var p:=walkable("pg%d"%(i+1));var e:=G.spawn("soul-leech",p,{"awake":false});e.set_meta("pg",i);E.append(e)
	var left:=[170.];var got:=0;q.meter_c=Color("8070c0");q.obj("Get the five pages back before the ink is gone.")
	while got<5:
		var dt=q.dt();left[0]-=dt;q.meter=maxf(0.,left[0]/170.);q.note="Pages: %d of 5"%got;var best=null;var bd:=1e9
		for e in E.duplicate():
			if not is_instance_valid(e) or not e.alive():
				E.erase(e);got+=1;G.audio.play("find");left[0]+=8.;q.mk=null;await q.wait(.35);q.scene_on()
				if got==1:await q.say(["|You look at the wet page. You know this small, neat handwriting. It's the same as in the letters in the Warden's Halls.","|The Void Regent wrote this. These pages are from his journal."])
				await q.say(["|"+txt[got-1]]);q.scene_off();continue
			if e.position.distance_to(P.position)<bd:bd=e.position.distance_to(P.position);best=e
			if q.luck(.1):G.fx.rise(e.position,1,Color("403060"),.4,1.)
		q.mk=best
		if left[0]<=0.:await q.again("The last page comes out of the water, and it's completely blank.")
		await q.f()
	q.meter=-1.;q.note="";q.mk=null;await q.wait(1.);q.scene_on();await q.say(["|Now you have all five pages. So the Regent isn't keeping the magic for himself. He says that he's holding something down with it.","|The next page would tell you what it is. But somebody has cut it out, along a ruler. Somebody didn't want this to be read.","|Is it true? Or does he only want people to think so? You sit down by the water for a while and wonder.","|The stars are going out, and an army is on its way. Only one person can tell you the truth, and he's sitting behind that gate.","|The two halves of the key fit together. On the other side of the pond, the sealed gate opens."]);q.scene_off()
# ---------------------------------------------------------------- The Void Regent
func regent()->void:
	var W=G.world;var P:=G.player
	if not q.passed("E"):q.obj("Find the Void Regent. Rest at a fire if you pass one.","E");await q.near("E",4.);q.mark_here("E","E")
	q.obj("All the doors are open. Nobody tries to stop you.","Z");await q.boss("void-regent","Z",{"r":9.,"say":["|A man is sitting in a chair at the end of the hall. He looks as if he hadn't slept since he was young.","alden|So you're the thief who broke my three seals. Forgive me for not standing up. I'm holding something, and I can't let go of it.","you|Give the magic back. The stars are going out, and people are losing everything.","alden|I know. I count them, too. But I need every bit of it to hold this door shut. You've already broken three of the locks.","alden|I can't let you take the last one. I'm sorry, thief. Please, just go home."],"at_half":"He can hardly stay on his feet, but he won't give up."});q.won("b4");var at:=walkable("Z");for e in G.enemies.duplicate():if is_instance_valid(e) and e.slug=="void-regent":at=e.position;G.enemies.erase(e);e.queue_free()
	var a=q.npc("void-regent","alden",at,0.);a.sit=true;a.face_you=false;q.scene_on();G.audio.scene("quiet");q.cam(at);await q.wait(1.4);await q.you_to(walkable(at+Vector3(-1.2,0,1.6)),a)
	await q.say(["|He sinks to his knees. His hands are still closed tight around something that you can't see.","alden|Listen to me. There was something I had to tell you, first of all. I even wrote it down.","alden|You have to take it from me. Somebody has to hold it. You can't let it...","|He looks down at his hands. They're open.","alden|Oh no."]);await q.wait(.8);var t:=0.
	while t<2.6:t+=q.dt();a.rig.param("gone",minf(1.,t/2.6));if q.luck(.6):G.fx.rise(a.position,3,Color("ffe9a0"),.5,2.6);await q.f()
	q.bye(a);await q.wait(1.6);await q.say(["|He closes his eyes, and he doesn't move anymore. It gets very quiet in the hall."]);q.scene_off();var th=W.find("throne",W.spot("Z").x,W.spot("Z").z,30.);var tp:Vector3=th.position if th else W.spot("Z")+Vector3(0,0,-6);q.obj("There's writing on the wall behind his chair.",tp+Vector3(0,0,1.6));await q.use(walkable(tp+Vector3(1.8,0,1.6)),"Read the wall",3.);q.scene_on();P.face(Vector3(0,0,-1));q.cam(tp)
	await q.say(["|It's a long list of names. The first ones are so old that you can't read them anymore.","|These are the people who held it down before him. Every one of them was a thief.","|The last name is his: ALDEN. Under it, there's room for one more. And at the very top, somebody carved four words."]);await q.wait(.5);await q.cards(["LONG LIVE THE THIEF"]);await q.wait(.4);G.audio.play("roll");G.stage.shake=.35;await q.wait(1.2);await q.say(["|Then the floor begins to shake."]);for i in 4:G.audio.play("roll",-2.);G.stage.shake=.3;await q.wait(.6)
	G.audio.scene("");await q.say(["|Far below the keep, deep under the land, something opens one eye."]);gain("lightning");await q.wait(2.8);var N:=[];for i in 3:N.append(q.npc("voidsteel-knight","vg%d"%i,walkable(P.position+Vector3(-3.4+i*3.4,0,7.4-(1.2 if i==1 else 0.)*-1.)),PI))
	var c=q.npc("captain-nullblade","captain",walkable(P.position+Vector3(0,0,4.8)),PI);for n in N+[c]:n.face_you=false
	P.face(Vector3(0,0,1));q.cam(P.position+Vector3(0,0,3.),1.2);await q.wait(.5);G.audio.scene("quiet")
	await q.say(["captain|We heard him fall.","|The Captain is standing in the doorway with the last of the knights. Nobody raises a weapon.","captain|I gave him my word that I would never tell anyone. He's gone now, so tonight I'm breaking it.","captain|There's something under this land that eats light. It's older than any kingdom.","captain|For more than a thousand years, one thief after another has held its door shut, and each of them did it until they died.","captain|Alden was the last one. He sat down in that chair as a young man, and he hasn't slept a single night since. He did that for all of us. Even for you.","you|I didn't know.","captain|Nobody did. He wouldn't let us tell anyone.","captain|I came down those stairs to kill you for this. I had my sword in my hand on every step."])
	await q.wait(.5);c.sit=true;G.audio.play("clang",-6.,.8);G.stage.shake=.03;await q.wait(.7);for n in N:n.sit=true;G.audio.play("clang",-12.,.9);await q.wait(.35)
	await q.say(["|The Captain looks at the sword for a long time. Then the Captain kneels, and the knights kneel, too.","captain|Nobody is holding that door anymore, and you're the only one left who is strong enough. So I'm not here for revenge.","captain|I'm here to ask for your help."])
	await q.wait(1.2);q.scene_off();G.S.flags["b4_done"]=true;G.S.flags["voidguard"]=true;await q.fade_out(.8)
# ---------------------------------------------------------------- The Long Walk Out
func walk_out()->void:
	var W=G.world;var P:=G.player;G.ui.fade_=1.;G.audio.scene("quiet");var L:=[];var z:=-14.
	while z<36.:
		for s in[-3.,3.]:
			var p:=walkable(Vector3(s,0,z));L.append([p,q.prop("lamp4",p,0.,1.,false),W.glow(p.x,p.z,2.6,Color("c8a0ff"))])
		z+=8.
	await q.fade_in(1.4);var K:=[];for i in 4:K.append(q.npc(["captain-nullblade","voidsteel-knight","voidsteel-knight","voidsteel-knight"][i],"kn%d"%i,walkable(P.position+[Vector3(-1.5,0,-1.6),Vector3(1.7,0,-3.),Vector3(-1.7,0,-4.2),Vector3(1.7,0,-5.6)][i]),0.))
	q.obj("Walk out of the keep. Nobody will stop you.","start");var rem=q.npc("remy","remy",walkable(W.spot("start")+Vector3(0,0,3.)),PI);q.set_meta("goal",W.spot("start"))
	for i in 4:K[i].follow=P
	while P.position.distance_to(rem.position)>5.:
		for l in L.duplicate():
			if l[0].z<P.position.z-3.5:L.erase(l);l[2].queue_free();W.drop_prop(l[1]);G.audio.play("shut",-14.);G.fx.puff(l[0]+Vector3(0,1.6,0),6,Color("8070a0"))
		await q.f()
	q.remove_meta("goal");q.mk=null;q.scene_on();for n in K:n.follow=null
	await q.you_to(walkable(rem.position+Vector3(-.2,0,-2.2)),rem);q.cam(rem.position+Vector3(0,0,-1.));await q.wait(.4);await q.say(["remy|There you are! I walked here all night, because I had to know if you were all right.","remy|Is it over? Did you stop him?"]);var k=await q.ask([],["(Tell her the truth.)","Yes. It's over. The Regent is gone."]);G.S.flags["told_truth"]=k==0
	if k==0:await q.say(["you|He wasn't the villain, Remy. Something is sleeping under us, and he was holding it down. I made him let go.","|She doesn't say anything for a long time. Then she takes your hand and looks for cuts, just like she did on your first day in Starbrook.","remy|All right. Then we'll find out how he held it down, and we'll do it, too. You're not alone with this."])
	else:await q.say(["|She looks at you. Then she looks at the knights behind you. All of them are staring at the ground.","remy|That's good. I'm glad.","|You can never fool her. She knows that something is wrong. But she can see how tired you are, and she doesn't ask again."])
	await q.say(["|You both look up at the sky, like you always do. There aren't many stars left to count."]);await q.fade_out(1.);await q.cards(["That's the end of part one."]);G.audio.scene("");for n in K+[rem]:q.bye(n)
	await q.fade_in(1.);q.scene_off()
