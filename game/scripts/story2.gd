extends Tale
## Greyfog Ridge
func quests(quest)->Array:
	q=quest
	return [
	{"id":"r1","title":"Follow the Bell","area":2,"first":true,"why":"There are people lost in that fog. You can't leave them there.","steps":[
		{"map":"bellridge","text":"Follow the real bell through the fog.","fn":bell,"empty":true,"quiet":true,"at":"south","tint":PALE,"way":"Go through the sealed gate on the North Road, and up to Bellridge.","stay":"You can't see the way in this fog. Follow the bell first."}]},
	{"id":"r2","title":"Let Them Fight","area":2,"give":{"m2":20,"w2":20},"steps":[
		{"map":"camps","text":"Steal a badge from the red camp and leave it in the purple one.","fn":two_fires,"quiet":true,"at":"start","tint":DUSK,"stay":"The camps are watching every road out. Finish this first."}]},
	{"id":"s4","title":"Nodd","area":2,"scene":true,"steps":[{"map":"bellridge","text":"Rest by the fire in Bellridge.","fn":nodd,"tint":NIGHT}]},
	{"id":"r3","title":"The Old Wolf","area":2,"give":{"h2":20,"c2":20},"steps":[{"map":"wolf_slope","text":"An animal is crying on the slope above the town. Find out what's wrong.","fn":wolf,"at":"start"}]},
	{"id":"r4","title":"Under Cragjaw","area":2,"steps":[{"map":"cliff_nest","text":"Climb the cliff to Cragjaw's nest. It has half of the key.","fn":cragjaw,"at":"start"}]},
	{"id":"r5","title":"Hold It Together","area":2,"give":{"m2":20,"h2":20},"steps":[{"map":"shrine_snow","text":"Bring the carved stones back to the three broken shrines.","fn":shrines,"at":"start","quiet":true,"stay":"The stones belong in these shrines. Finish this first."}]},
	{"id":"r6","title":"Three Lanterns","area":2,"steps":[{"map":"widow_village","text":"Find the other half of the key in the village under the fog. Light three lanterns to see.","fn":lanterns,"at":"start","quiet":true,"tint":PALE}]},
	{"id":"s5","title":"The Set Tables","area":2,"scene":true,"steps":[{"map":"widow_village","text":"Look at the village, now that the fog is gone.","fn":tables,"quiet":true,"at":"boss"}]},
	{"id":"r7","title":"The Ridge King","area":2,"steps":[
		{"map":"d2","text":"Go down to the seal under the mountain, where the Ridge King sleeps.","fn":king,"way":"Take both halves of the key to the sealed gate in the Snow Above."},
		{"map":"bellridge","text":"Go back to Bellridge.","fn":hum,"dark":true,"empty":true,"at":"south","tint":NIGHT}]},
	]
func talk()->Dictionary:
	return {
	"claire":[["","I'm Doug Bellows, and I run the mine. If you ever get lost up here, follow the low bell. That one's mine."],["r1","Five people are sleeping in their own beds tonight because of you. Bellridge won't forget that.","The rocks that shine have the best metal in them. Hit them cleanly, and you can hear them ring."],["r2","So the fight between the camps was your doing? Good. While they're busy with each other, they leave my miners alone."],["r4","You climbed Cragjaw's cliff and came back in one piece? Sit down and eat something. You've earned it."],["b2_done","Put your hand on the ground. Do you feel that hum? I've worked in this mountain for thirty years, and it has never done that before."]],
	"pike":[["r1","I'm Pike. I was the one closest to the edge. I really thought it was our bell. One more step, and I would have been gone."],["r5","My grandmother used to bring milk to the old shrines. She said somebody was standing guard there, and that nobody ever thanked them."]],
	"stone":[["r1","People call me Stone. I don't talk much. But thank you for bringing me home.","Hm."],["b2_done","The mountain is making a sound. All my life I wanted to hear it speak. Now I wish it would stop."]],
	"greta":[["r1","I'm Greta. I sort the ore up at the mine. I've lived here all my life, and in that fog I couldn't even find my own street."],["r3","There's an old wolf up on the slope. My father used to feed him, and he never hurt any of us."],["r6","So the woman in the village under the fog was real. We always told our children that she was only a story."]],
	"hob":[["r1","I'm Hob. I sell candles and lamp oil. In a town with this much fog, everybody needs me.","If all your armor is of one kind, carry the shield of that kind, too. They work better together."],["r4","Everything that lives on Cragjaw's cliff throws rocks. Keep moving, and don't stop to look for the next one."]],
	"joss":[["r1","I'm Joss, and I keep watch. The red tents are the Queen's Collectors, and the purple ones are the Regent's knights. Both are looking for you."],["r2","The two camps fought until the moon came up. In the end, nobody could say who had started it. But I saw you sneak away."],["b2_done","I've watched this sky for twenty years. Tonight there's a hole in it where a star used to be."]],
	"dell":[["r1","I'm Dell. I've been digging here since I was twelve. I know every tunnel by heart, but I got lost in that fog like everyone else."],["r7","The Ridge King always slept through the winter. Something woke him up this year, and I don't think it was us."]],
	"w2a":[["","Come in, and close the door, please. The fog gets into everything."]],"w2b":[["","I've lived here for forty years, and this morning I saw the house across the street for the first time. My neighbor waved at me!"]],"w2c":[["","My brother went down to the Loomdeep to work as a weaver. He writes that it's dark down there, but that it pays well."]],
	}
# ---------------------------------------------------------------- Follow the Bell
func bell()->void:
	var W=G.world;var P:=G.player;G.ui.fog=.9;q.scene_on();q.cam(P.position+Vector3(0,0,-3));await q.wait(.8)
	await q.say(["|The road to Bellridge ends in thick fog. There should be a whole town here, but you can't see a single house.","|Somewhere ahead a bell is ringing, low and warm. Then another one answers from a different side. That one sounds thin and cold."]);q.scene_off()
	q.obj("Follow the low, warm bell into the town. Don't trust the thin, cold ones.");q.set_meta("goal","bell");var at=W.spot("bell");var B:=[["bell",true],["p3",false],["bell",true],["p1",false]];var i:=0;var t:=1.;var used:={}
	while P.position.distance_to(at)>4.4:
		t-=q.dt();G.ui.fog=.9
		if t<=0.:
			t=2.9;var b:Array=B[i%4];i+=1;var p=W.spot(b[0]);G.audio.play("bell" if ResourceLoader.exists("res://art/snd/bell.wav") else "gong",-3.,1. if b[1] else 1.7);q.mk=p;q.note="A warm, low bell." if b[1] else "A thin, cold bell."
			for k in 3:G.fx.rise(P.position+(p-P.position).normalized()*2.2,3,Color("ffd070") if b[1] else Color("a8c8ff"),.5,1.4)
		elif t<1.1:q.mk=null;q.note="Listen."
		for s in["p3","p1"]:
			if not used.has(s) and P.position.distance_to(W.spot(s))<4.5:used[s]=true;G.ui.toast("There's no bell here, only creatures that copy its sound. It's a trap!");q.fight([["fog-caller",W.spot(s)+Vector3(2.5,0,-1.5)],["fog-caller",W.spot(s)+Vector3(-2.5,0,-1.5)]])
		await q.f()
	q.remove_meta("goal");q.note="";q.mk=null;q.scene_on();var cl=q.npc("miner","claire",walkable(at+Vector3(1.8,0,1.6)),0.);await q.you_to(cl.position+Vector3(1.4,0,1.4),cl);G.audio.play("gong",-2.)
	await q.say(["claire|Thank goodness, you followed the right bell. I'm Doug. I run the mine here in Bellridge.","claire|Five of my miners are lost in this fog. There are creatures out there that copy the sound of my bell, and they're leading my people toward the cliff.","claire|I have to stay here and keep ringing so they can find their way back. Can you go out there and bring them to me?"]);var c=await q.ask([],["I'll find them.","How do I find my way back?"])
	await q.say(["claire|Thank you. Stay away from the edge, and only trust the low bell. That one's mine." if c==0 else "claire|Follow the low bell. That one's mine, and it always leads back here. And please, stay away from the edge."]);q.scene_off()
	var ids:=["pike","greta","dell","hob","stone"];var L:=["Is that the edge? I almost walked right off it!","I thought it was my mother calling me.","I only wanted to go home. This isn't the way, is it?","That's a long way down. Thank you for stopping me.","Thank you. I'll follow you."];var M:=[]
	for k in 5:
		var p=W.spot("p%d"%(k+1));var n=q.npc("folk",ids[k],walkable(p),randf()*TAU);n.face_you=false;var out:=Vector3(signf(p.x),0,signf(p.z))
		var F:=[["fog-caller",p+Vector3(-out.x*2.4,0,1.6)]]
		if k%2==1:F.append(["crag-spitter",p+Vector3(-out.x*3.4,0,-2.)])
		elif k==4:F.append(["fog-caller",p+Vector3(2.6,0,-1.4)])
		M.append([n,q.fight(F,{"awake":false}),0])
	var home:=0;var ring:=2.;var left:=300.;q.meter_c=Color("a8c8ff");q.obj("Drive off the Fog Callers, and bring the five lost miners to the bell.")
	while home<5:
		var dt=q.dt();ring-=dt;left-=dt;q.meter=left/300.;G.ui.fog=.72-.06*home
		if ring<=0.:ring=5.5;G.audio.play("gong",-9.)
		var near=null;var bd:=1e9;var fol:=0
		for k in 5:
			var m:Array=M[k];var n:Npc=m[0]
			if m[2]==0:
				if not m[1].any(func(e):return is_instance_valid(e) and e.alive()):m[2]=1;n.follow=P;n.face_you=true;G.ui.pop(n,"!");G.ui.toast("%s: \"%s\""%[ids[k].capitalize(),L[k]]);G.audio.play("find")
				else:var d:=n.position.distance_to(P.position);if d<bd:bd=d;near=n
			if m[2]==1:
				fol+=1
				if n.position.distance_to(at)<6.:m[2]=2;n.follow=null;home+=1;n.walk([walkable(at+Vector3(-3.+home*1.5,0,3.4+(home%2)))],2.4);G.audio.play("level",-8.);G.fx.rise(n.position,20,Color("ffd070"),.5,1.6)
		q.note="Home: %d of 5"%home;q.mk=at if fol>=2 or near==null else near
		if left<=0.:await q.again("It took too long, and the miners followed the false bells. Try again.")
		await q.f()
	q.meter=-1.;q.note="";q.mk=null;q.scene_on();await q.you_to(at+Vector3(3.2,0,2.2),cl);G.audio.play("gong");var f0=G.ui.fog
	for k in 60:G.ui.fog=lerpf(f0,0.,k/59.);q.tint=PALE.lerp(Color.WHITE,k/59.);await q.wait(.03)
	await q.say(["claire|All five of them are back. And look, the fog is lifting! You can see the mountain again.","pike|My foot was already over the edge when you found me. I owe you my life.","claire|This fog came down on the same night that a star went out. I don't believe that was a coincidence.","claire|You're here because of the Regent's seals, aren't you? There's one under our mountain, too, behind a sealed gate up in the snow.","claire|They say Cragjaw, the beast on the cliff, has half of the key. The other half is supposed to be in the old village under the fog.","claire|I can't open that gate for you. But you saved five of us today, so from now on you get a share of everything we dig up."])
	q.town(2);G.ui.banner("Bellridge is your ally","The people here now gather Damascus and Mahogany for you.");await q.wait(2.6);q.scene_off()
# ---------------------------------------------------------------- Let Them Fight
func two_fires()->void:
	var W=G.world;var P:=G.player;var again_=q.passed("told")
	if not again_:q.scene_on();q.cam(W.spot("red"));await q.wait(1.)
	var ca=q.npc("collector","ca",walkable("r1"),0.);var cb=q.npc("collector","cb",walkable("r2"),0.);var va=q.npc("voidsteel-knight","va",walkable("v1"),0.);var vb=q.npc("voidsteel-knight","vb",walkable("v2"),0.)
	if not again_:
		await q.say(["ca|The thief from Starbrook came this way. The Queen wants them caught before the Voidguard finds them.","cb|The Voidguard camp is right over there. Why don't we just chase them away?","ca|Because we're here to catch a thief, not to start a war. As long as they stay out of our camp, we stay out of theirs."]);q.cam(W.spot("purple"),1.6);await q.wait(1.6)
		await q.say(["|Two camps are looking for you. The red tents belong to the Queen's Collectors. The purple ones belong to the Voidguard, the Regent's knights.","|They're watching every road out of Bellridge. But if they fought each other, nobody would be watching you.","|A Collector's badge in the Voidguard's camp should be enough to start a fight."]);q.scene_off()
		q.ck["told"]=true
	var b0=W.spot("badge");var d0=W.spot("drop");var ga:=Sneaker.new().go(q,ca,[W.spot("r1"),b0+Vector3(3.5,0,3.),b0+Vector3(-4,0,-5)],5.6);var gb:=Sneaker.new().go(q,cb,[W.spot("r2"),W.spot("red")+Vector3(6,0,-6),b0+Vector3(6,0,5)],5.6);q.guards=[ga,gb]
	if not q.passed("badge"):   # once you have it, you keep it, also when they catch you
		var bd=q.prop("page",b0,0.,.8,false);var gl=W.glow(b0.x,b0.z,1.,Color("ff9a70"));q.obj("Take a Collector's badge from the red camp. Stay out of the guards' light.",b0);await q.use(b0,"Take the badge",1.7);W.drop_prop(bd);gl.queue_free();G.audio.play("find");G.ui.toast("You have the badge. Now leave it where the Voidguard will find it.")
		q.ck["badge"]=true
	var gc:=Sneaker.new().go(q,va,[W.spot("v1"),W.spot("purple")+Vector3(-7,0,6),d0+Vector3(-6,0,3)],5.6);var gd:=Sneaker.new().go(q,vb,[W.spot("v2"),d0+Vector3(3.5,0,3.5)],5.4);q.guards=[ga,gb,gc,gd]
	q.obj("Leave the badge in the purple camp.",d0);await q.use(d0,"Drop the badge",1.7);var bp=q.prop("page",d0,0.,.8,false);G.audio.play("tick");for g in q.guards:g.cone.queue_free()
	q.guards=[];q.obj("Get out of sight.");q.scene_on();P.position=walkable(d0+Vector3(-1.5,0,-3.));q.cam(W.spot("v1"));va.path.clear();vb.path.clear();va.position=walkable(d0+Vector3(1.4,0,1.2));vb.position=walkable(d0+Vector3(3.,0,.4));await q.wait(.8)
	await q.say(["va|What is this? A Collector's badge, right next to our fire!","vb|Then they were in our camp last night! What did they want here?","va|I don't know, but I'm going to ask them. Get your shield."]);W.drop_prop(bp)
	ca.path.clear();cb.path.clear();var m:=walkable("mid");ca.position=walkable(m+Vector3(-5,0,1));cb.position=walkable(m+Vector3(-6,0,-2));var c3=q.npc("collector","cc",walkable(m+Vector3(-7,0,3)),0.);va.position=walkable(m+Vector3(5,0,1));vb.position=walkable(m+Vector3(6,0,-2));q.cam(m);await q.wait(1.)
	await q.say(["ca|The Voidguard is attacking! Hold them off, and keep looking for the thief! The Queen wants them alive!","va|You fools! That thief is breaking the seals! You should be helping us, not the Queen!","cb|Of course the Regent's knights would say that!"])
	for n in[ca,cb,c3,va,vb]:n.face_you=false
	var m1:=walkable(m+Vector3(-2.2,0,1.7));var m2:=walkable(m+Vector3(2.4,0,-1.5));q.walk(ca,[walkable(m1+Vector3(-1.,0,0))],4.,false);q.walk(cb,[walkable(m2+Vector3(-1.,0,0))],4.,false);q.walk(va,[walkable(m1+Vector3(1.,0,0))],4.,false);q.walk(vb,[walkable(m2+Vector3(1.,0,0))],4.,false);q.walk(c3,[walkable(m+Vector3(-1.7,0,-2.3))],3.,false);await q.wait(1.4)
	for n in[ca,cb,c3,va,vb]:n.path.clear()
	var sp:=Spar.new(q,[true]);sp.pair(ca,va,m1,.1);sp.pair(cb,vb,m2,1.);sp.fan(c3,m);await q.wait(2.6);q.scene_off()   # they go on until you leave
	q.obj("Sneak away while they fight. Go back toward Bellridge.","start");await q.near("start",5.)
	await q.say(["|You can still hear them behind you. The Collectors sound angry. The Voidguard sounds different. It sounds afraid.","|They are the knights of the Void Regent. What could they be afraid of?"])
# ---------------------------------------------------------------- Nodd
func nodd()->void:
	var W=G.world;var P:=G.player;var f0=W.spot("fire");q.obj("Rest by the fire in Bellridge.",f0);await q.use(f0+Vector3(0,0,.1),"Sit by the fire",2.2);q.scene_on();await q.you_to(f0+Vector3(-1.5,0,.7),f0);P.rig.want_kneel=true;q.cam(f0+Vector3(0,0,-.5));await q.wait(1.2)
	var n=q.npc("nodd","nodd",walkable(f0+Vector3(8,0,3.)),-PI*.5);await q.walk(n,[f0+Vector3(1.6,0,.8)],2.);n.yaw=-PI*.5;await q.wait(.4)
	await q.say(["nodd|Is this seat free? Thank you. I've been on my feet for two days.","nodd|I'm with the Voidguard. Yes, I know, we're supposed to be looking for some thief. But I'm off duty, and I'm tired."]);n.sit=true;await q.wait(.5)
	await q.say(["nodd|My name is Nodd. If I fall asleep, please don't take it personally."]);var c=await q.ask([],["You look tired.","What does the Voidguard do all day?"])
	await q.say(["nodd|Everyone at the keep is tired. Somebody always has to lie on the floor and listen to the ground, all night long. We take turns." if c==0 else "nodd|Mostly we work at night. We lie on the floor and listen to the ground. I'm not allowed to tell you why."])
	await q.say(["nodd|In the morning we go to the Regent and tell him that we heard nothing. You should see his face then. He's always so relieved.","nodd|He takes the longest shift himself, you know. People say he's a monster. But he never... he always..."]);n.talk=0.;await q.wait(1.);G.audio.play("snore",-4.);await q.wait(1.6);await q.say(["nodd|...no, Mom, it isn't my turn yet...","|He has fallen asleep sitting up, in the middle of a sentence.","|There is a wanted poster by the fire with your face on it. He was leaning on it the whole time and never noticed."])
	await q.fade_out(.6);P.rig.want_kneel=false;q.bye(n);G.player.hp=G.player.maxhp;q.scene_off();P.warp(walkable(f0+Vector3(-1.6,0,1.6)));q.tint=Color.WHITE;await q.fade_in(.8);G.ui.toast("Nodd is gone in the morning. He left you half a biscuit.");G.S.flags["nodd"]=true
# ---------------------------------------------------------------- The Old Wolf
func wolf()->void:
	var W=G.world;var P:=G.player;q.obj("Find out what is crying up on the slope.","mid");await q.near("mid",8.);G.ui.toast("There are quills in every tree here, as long as your arm.");var Q1=q.fight([["quillback",W.spot("mid")]],{"awake":true});q.obj("A Quillback! Drive it off.");await q.beat(Q1);await q.wait(.6)
	var at:=walkable("wolf");var w=q.npc("bloodmane-wolf","wolf",at,.6);w.sit=true;w.face_you=false;var pk:=[];var QL:=[]
	for i in 3:var qm=W.prop("p_quill",at.x+[-.28,.05,.34][i],at.z+[.10,-.08,.12][i],[20.,95.,-50.][i],1.5,false);qm.position.y=[.62,.72,.60][i];qm.rotation.x=[-.9,-1.15,-1.0][i];QL.append(qm)
	for i in 3:var a:=[-.9,2.4,3.6][i] as float;var n=q.npc("bloodmane-wolf","pack%d"%i,walkable(at+Vector3(cos(a)*6.4,0,sin(a)*5.)),0.);pk.append(n)
	q.obj("Follow the crying.",w);await q.near(w,4.);q.scene_on();q.cam(at);await q.wait(.6)
	await q.say(["|An old gray wolf is lying in the snow. The Quillback's spines are stuck deep in its side, and it can't get up.","|Its pack stands around you. The wolves aren't growling. They're waiting to see what you do."]);var c=await q.ask([],["Pull the quills out.","End its pain."]);q.scene_off()
	if c==0:
		q.set_meta("bot",func(_P,I,b)->bool:
			if P.position.distance_to(w.position)>2.2:return false
			if b.t%30==0 and G.near.has("cb"):I.fake_hit["use"]=true
			return true)
		for i in 3:
			q.obj("Pull out the quills. When it growls, hold still.",w);q.note="Quills: %d of 3"%i;await q.use(w,"Pull out a quill",2.4);P.face(w.position-P.position);P.rig.play("free_give",1.);G.audio.play("pull");await q.wait(.5);W.drop_prop(QL[i]);G.fx.spark(w.position+Vector3(0,.7,0),8,Color("ffb0a0"),2.);G.audio.play("roar",-10.);G.ui.pop(w,"Grrr");w.rig.strike("roar",.3,.5,.4);q.note="Hold still!";var s:=1.7;var ok:=true
			while s>0.:
				s-=q.dt()
				if P.vel.length()>.8 and s<1.4:ok=false;break
				await q.f()
			if not ok:P.take({"d":DB.at(DB.ND,maxi(1,G.lv())),"c":"melee","m":.6,"src":null},w.position);G.ui.toast("Too fast! The wolf snaps at you in pain. Hold still when it growls.");await q.wait(1.)
		q.remove_meta("bot");q.note="";w.sit=false;q.scene_on();await q.wait(.6);await q.say(["|The old wolf gets up slowly, one leg at a time. It looks at you for a long moment.","|Then it pushes its big gray head against your chest. The whole pack lies down around you."]);G.S.flags["wolf"]=true
		await wolf_off(at,pk+[w]);q.scene_off();G.ui.toast("The old wolf and its pack will remember you.")
	else:
		q.scene_on();P.face(w.position-P.position);await q.wait(.5);await q.say(["|You end its pain as gently as you can. The old wolf looks at you until its eyes close.","|The other wolves don't understand. All around you, they begin to growl."]);for n in pk+[w]:q.bye(n)
		for x in QL:W.drop_prop(x)
		q.scene_off();var E=q.fight([["bloodmane-wolf",at+Vector3(5,0,-2)],["bloodmane-wolf",at+Vector3(-5,0,3)]]);q.obj("The pack attacks you. Fight the wolves off.");await q.beat(E);await q.wait(.6);await q.say(["|The noise has carried far. Down the road you can hear Collectors shouting that the thief is up here.","|You have to take the long way around the mountain, and nobody helps you this time."]);G.S.flags["wolf_dead"]=true
func wolf_off(at:Vector3,pack:Array)->void:   ## the Collectors come up the road, and the pack chases them back down
	var C:=[];q.cam(at+Vector3(8,0,2));await q.wait(.5)
	var road:=[];var last:=at;var far:=7.   # the middle of the road down the slope, a point every five meters
	for p in G.world.route(at,walkable("mid"),.6,true):
		while last.distance_to(p)>far and road.size()<6:last=last.move_toward(p,far);road.append(last);far=5.4
	while road.size()<6:road.append(walkable((road[-1] if road.size()>0 else at)+Vector3(4.6,0,2.2)))
	for i in 3:var n=q.npc("collector","col%d"%i,walkable(road[3]+Vector3(-1.2+i*1.5,0,-.6+(i%2)*.9),.8),-PI*.5);n.face_you=false;C.append(n);q.walk(n,[road[2]+Vector3(0,0,i*.6-.6),road[1]+Vector3(0,0,i*.7-.7),walkable(road[0]+Vector3(i*1.2,0,i*1.25-.5),.8)],4.6,false)
	var t:=0.
	while t<5. and C.any(func(n):return not n.path.is_empty()):t+=q.dt();await q.f()
	for n in C:n.yaw=atan2(at.x-n.position.x,at.z-n.position.z)
	await q.say(["col0|There's the thief, up by the rocks! Don't move, in the name of the Queen!","col1|Captain? Those wolves are all looking at us.","col0|Stay calm. Nobody runs. They only attack if you... Run!"])
	for n in pack:n.face_you=false
	G.audio.play("roar",-4.);await q.wait(.35);q.cam(at+Vector3(11,0,3.5),1.6);run_off(C,road.slice(1),5.7);await q.wait(.5);await run_off(pack,road,5.9);await q.wait(.3)   # down the road they came from
	await q.say(["|The pack chases the Collectors all the way down the mountain. They won't look for you up here again."]);
# ---------------------------------------------------------------- Under Cragjaw
func cragjaw()->void:
	var W=G.world;var P:=G.player
	if not q.passed("top"):
		q.obj("Climb the cliff. Get out from under the falling rocks, and use them as cover once they've landed.","c1");await q.near("start",8.);G.ui.toast("High above you, something very big is throwing rocks down the cliff.");var on:=[true];rocks(on,2.3,{"n":2})
		for s in["c1","c2","c3","c4"]:q.mk=s;await q.near(s,4.5)
		q.mk="boss"
		while P.position.distance_to(W.spot("boss"))>14.:await q.f()
		on[0]=false;q.mark_here("top","c4")
	await q.boss("cragjaw","boss",{"say":["|The top of the cliff is one huge nest. In the middle sits Cragjaw, and it is sorting stones by size.","|It has seen you. It picks up the biggest stone it has."],"at_half":"It's throwing faster now. Keep moving!"});q.won("m2a");var S:Array=W.props.filter(func(p):return is_instance_valid(p) and str(p.get_meta("n")).begins_with("holdst"));var ne=W.find("nest");var at:Vector3=(ne.position if ne else W.spot("boss"))+Vector3(0,0,1.9)
	for s in S:var g:MeshInstance3D=W.glow(s.position.x,s.position.z+.3,1.9,Color("ffe0a0"));q.temp.append(g)
	q.obj("Look at the carved stones in Cragjaw's nest.",at);await q.use(at,"Look at the carved stones",2.6);q.scene_on();P.face(Vector3(0,0,-1));q.cam(at-Vector3(0,0,1.6));await q.wait(.7)
	await q.say(["|Three carved stones stand in the nest. They don't come from this mountain. Cragjaw must have found them somewhere and carried them up here.","|A long time ago, somebody carved the same word into each of them. The word is HOLD.","|There are three old shrines up in the snow, and all of them are broken. These must be the missing stones."])
	for s in S:G.audio.play("roll",-8.);G.fx.rise(s.position,14,Color("ffe0a0"),.4);W.drop_prop(s);await q.wait(.35)
	await q.say(["|You take the carved stones with you. Something black was hidden under the last one."]);await q.key_drop(2,"l",at-Vector3(0,0,1.5),"Pick up the half of the black key.");await q.wait(1.8)
# ---------------------------------------------------------------- Hold It Together
func shrines()->void:
	var W=G.world;var P:=G.player;var L:=[];var st=W.spot("start")
	for i in 3:var s=q.prop("holdst%d"%i,walkable(st+Vector3(1.+i*1.6,0,-2.2+(i%2)*.7)),0.,.72,true);s.set_meta("h",.62);L.append(s)
	q.mk=st;await q.near(st,9.);await q.say(["|Three old shrines stand in the snow. Each one has a hole where a stone is missing.","|The closer you get, the harder the stones pull toward them. They want to go back to where they belong."]);var M:=[
		["carver1",["|The mended shrine begins to glow. In its light you can see a memory. It shows the person who guarded this place long ago.","carver1|I was the first to guard this place. Something terrible is locked under this mountain, and it must never get out.","carver1|I can't stay forever. Whoever comes after me: put your strength into the stone, and hold."],[["fog-caller",Vector3(5,0,-2)],["crag-spitter",Vector3(-5,0,-3)]]],
		["carver2",["|The second shrine shows you the next guardian, many years later.","carver2|I was a miller, and I had a little boy. When the first guardian died, somebody had to take over. So I came up here.","carver2|It takes magic to keep it locked, and I took all I could find. That's why they call me a thief. I never told them what it was for."],[["crag-spitter",Vector3(5,0,2)],["fog-caller",Vector3(-5,0,2)],["crag-spitter",Vector3(0,0,-6)]]],
		["carver3",["|The last shrine shows the third guardian. He looks very tired.","carver3|I held it for eleven years, and now I'm too weak to go on.","carver3|If you can hear me, you carry magic too. One day somebody will ask you to do this. Don't do it alone."],[["fog-caller",Vector3(5,0,1)],["fog-caller",Vector3(-5,0,1)],["crag-spitter",Vector3(0,0,-6)]]]]
	for i in 3:
		var sh=W.find("shrineb",W.spot("sh%d"%(i+1)).x,W.spot("sh%d"%(i+1)).z,7.);var at:Vector3=sh.position if sh else W.spot("sh%d"%(i+1));q.note="Shrines: %d of 3"%i;q.obj("Carry a stone to the broken shrine.");var am:=[false]
		q.every(func(_d):
			if not am[0] and P.carry==L[i] and P.position.distance_to(at)<9.5 and not G.busy:
				am[0]=true;P.carry=null;L[i].position=walkable(P.position+Vector3(sin(P.yaw),0,cos(P.yaw))*.7);G.ui.toast("The creatures in the fog want to stop you!");G.audio.play("notice");q.set_meta("amb",q.fight(M[i][2].map(func(e):return [e[0],at+e[1]]))))
		await carry(L[i],at+Vector3(0,0,1.),"Set the stone in its place","Pick up the stone")
		while q.has_meta("amb") and q.get_meta("amb").any(func(e):return is_instance_valid(e) and e.alive()):await q.f()
		q.remove_meta("amb");W.drop_prop(L[i])
		if sh:W.drop_prop(sh)
		var ns=q.prop("shrine",at,0.,1.,true);G.audio.play("temper");G.fx.rise(at,40,Color("bfe8ff"),1.,2.4);q.scene_on();q.cam(at);P.face(at-P.position);await q.wait(.8);await memory(M[i][0],at+Vector3(1.7,0,.8),M[i][1])
		if i==2:
			await q.wait(.5);await q.say(["|All three of them carried magic, just like you, and people called them thieves. They took turns to keep something locked up under this mountain, and each of them did it alone.","|Now the seals carry the mark of the Void Regent. Is he guarding something, too? Or did he take it all for himself?","|It's very quiet now. Then you notice that somebody is standing behind you."]);await hunter(P.position+Vector3(-5.5,0,-4.5),["|It's the pale figure from the thorn garden. It has followed you all the way up here.","|You take one step toward it, and it's gone. It didn't even leave footprints."])
		q.scene_off()
	q.note=""
# ---------------------------------------------------------------- Three Lanterns
func lanterns()->void:
	var W=G.world;var P:=G.player;G.ui.fog=.86;await q.wait(.6);q.obj("Light the three lanterns to thin the fog.");G.ui.toast("Something big is hunting you in the fog. It can't see you, but it can smell you.");var lit:=[0]
	q.every(func(_d):if G.boss==null:G.ui.fog=move_toward(G.ui.fog,[.86,.66,.46,.24][lit[0]],.36*_d))
	var hunt:=func(p:Vector3):
		var a:=randf()*TAU;var E=q.fight([["ridge-bear",walkable(p+Vector3(cos(a)*9.,0,sin(a)*7.),.8)]]);G.audio.play("roar",-9.)
		for e in E:e.home=P.position;var w:Variant=weakref(e);q.every(func(_d):var b:Variant=w.get_ref();if b and b.alive():b.home=P.position)
	hunt.call(P.position+Vector3(0,0,-6));var T:=[]
	for i in 3:
		var s:="l%d"%(i+1);var l=W.find("lantern",W.spot(s).x,W.spot(s).z,7.);var at:Vector3=l.position if l else W.spot(s)
		T.append([at,"Light the lantern",func():
			W.drop_prop(l)
			W.prop("lanternl",at.x,at.z,0.,1.,true);W.glow(at.x,at.z,5.,Color("ffcf80"),.04,.55);lit[0]+=1;G.audio.play("enchant");G.fx.rise(at,24,Color("ffcf80"),.4,2.)
			if lit[0]<3:hunt.call(at)])
	await q.each(T,"Lanterns",2.2);q.obj("The fog is thinner now. Someone is standing in the middle of the village.","boss")
	await q.boss("mist-widow","boss",{"stay":"widow","say":["widow|Who lit those lanterns? Put them out! I've kept this village dark for forty years!","widow|Something came at night and took everyone else who lived here. It follows the light. I put out every lamp, and it never found me."],"at_half":"The fog is closing in. Stay near her, or you'll lose her!"});q.won("m2b");q.scene_on()
	await q.say(["widow|You broke my fog, and you never even asked me what I was hiding from.","widow|Nobody ever asks. They think I'm just a crazy old woman. Take your key and go."]);await q.key_drop(2,"r",q.fell,"Pick up the half of the black key.");await q.wait(1.8)
func tables()->void:
	var W=G.world;var P:=G.player;q.scene_on();var f0:=.35;G.ui.fog=f0
	for k in 60:G.ui.fog=lerpf(f0,0.,k/59.);await q.wait(.03)
	await q.say(["|The fog is gone, and the sun shines on this village for the first time in forty years."]);q.scene_off();q.obj("Look at the tables in the village.")
	var T:Array=W.props.filter(func(p):return is_instance_valid(p) and p.get_meta("n")=="tableset");var L:=["|A table set for four. The soup has dried up in the bowls, and the chairs are still pushed in.","|A table set for two, with a flower in a cup. It falls to dust when you breathe on it.","|A table set for one. Next to it is a small stool, and on the stool lies a wooden sword."];var A:=[]
	for i in mini(3,T.size()):A.append([T[i],"Look at the table",func():G.ui.say([["",L[i].substr(1)]])])
	if A.size()>0:await q.each(A,"Tables",2.4)
	await q.wait(.3)
	while G.busy:await q.f()
	await q.wait(.5);await q.say(["|These people didn't run, and they didn't fight. They sat down to supper, and then all of them were gone at once.","|It happened forty years ago. That was also the year when the Void Regent came to the north.","|So it must have been him. Who else could do something like this?"])
# ---------------------------------------------------------------- The Ridge King
func king()->void:
	var W=G.world;var P:=G.player;
	if not q.passed("E"):q.obj("Find the Ridge King. Rest at a fire if you pass one.","E");await q.near("E",4.);q.mark_here("E","E")
	G.ui.toast("Something very big is breathing in the dark ahead of you.");q.obj("The seal is close, and the Ridge King is lying right on top of it.","Z")
	var kr=W.prop("kingrock",W.spot("Z").x-.62,W.spot("Z").z+1.5,0.,1.,false)   # he stands on it until the fight starts, then it breaks under his paw
	var kb:=[kr];kr=null
	q.every(func(_d):
		if kb[0]==null:return
		var kr_=kb[0]
		if G.boss and is_instance_valid(G.boss) and G.boss.st!="wait":G.audio.play("break");G.audio.play("boom",-4.);G.stage.shake=.16;G.fx.puff(kr_.position,22,Color("a8a098"));G.fx.spark(kr_.position+Vector3(0,.4,0),24,Color("c8c0b8"),6.,.7,Vector3.ZERO,3.4);W.drop_prop(kr_);kb[0]=null)
	await q.boss("gravelmane","Z",{"r":9.5,"say":["|This is Gravelmane, the Ridge King. He used to sleep through every winter, and the miners never had to fear him.","|He isn't sleeping now. He is lying on the black seal with all his weight, and he won't move for anyone."],"at_half":"The whole mountain is coming down around you!"});q.won("b2")
	var seal=W.find("seal",W.spot("Z").x,W.spot("Z").z,20.);var sp:Vector3=seal.position if seal else W.spot("Z");q.obj("Break the seal.",sp);await q.use(sp,"Break the seal",2.6);await break_seal(sp,"ice",["|The second seal breaks with a sound like ice on a lake.","|The magic rushes past you, white and blue and very cold. A little of it stays with you, and there is frost on it."]);await q.wait(.4);G.audio.play("roll");G.stage.shake=.12
	await q.say(["|Then the mountain begins to hum. It's one low note, so deep that you can feel it in your teeth.","|You wait for it to stop. It doesn't."]);q.scene_off();G.S.flags["b2_done"]=true;await q.fade_out(.5);_home.call_deferred()
func _home()->void:G.go("bellridge","south")
func hum()->void:
	var W=G.world;var P:=G.player;q.scene_on();G.ui.fade_=1.;G.audio.scene("feast");var c=W.spot("plaza");P.warp(walkable(c+Vector3(0,0,8)));P.yaw=PI
	var N:=gather([["miner","claire",-1.6,1.6],["folk","pike",1.8,2.6],["folk","stone",-4.2,3.],["folk","greta",4.4,1.6],["folk","hob",3.4,-1.4],["folk","dell",-3.8,-1.6]],c)
	for g in 9:var p=c+Vector3(randf_range(-10,10),0,randf_range(-6,5));W.glow(p.x,p.z,2.6,Color("ffd890"),.04,.5)
	await q.fade_in(1.);q.cam(c+Vector3(0,0,2));await q.you_to(c+Vector3(0,0,5));await q.say(["claire|There you are! All the lamps in the mine came on at once. The mountain has its magic back, and we can work again!","dell|We even found the tunnel where I lost my good boots nine years ago."]);await cheer(N,2.8)
	await q.say(["stone|Hm.","claire|What is it, Stone? You look worried.","stone|Be quiet for a moment, all of you. Listen to the ground."]);G.audio.scene("quiet");await q.wait(1.8);G.audio.play("roll",-6.);G.stage.shake=.05;await q.wait(1.2)
	await q.say(["|It's the hum from the mountain. It has followed you, and now it comes from right under the street.","pike|Look, over the ridge! I was watching that star, and it just went out!","claire|That's the second one. One star for each seal. That can't be an accident.","claire|If the Regent is behind this, you have to find out what he's doing. His next seal is down in the Loomdeep, below us.","|Nobody feels like singing after that."]);await q.fade_out(.6);G.audio.scene("");q.scene_off();await q.f();G.ui.fade_=0.;G.ui.toast("The way down to the Loomdeep is open, on the far side of the two camps.")
