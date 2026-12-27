extends RefCounted
## The Briarwood
var q:Quest
const NIGHT:=Color(.52,.57,.92);const DUSK:=Color(.96,.80,.86);const DREAM:=Color(.86,.74,1.)
func quests(quest)->Array:
	q=quest
	return [
	{"id":"s1","title":"One Lamp Left","area":1,"scene":true,"first":true,"why":"It's late, and Remy needs your help in here.","steps":[
		{"map":"in_heal","text":"Carry the lamp to each bed.","fn":lamp,"dark":true,"empty":true,"stay":"The people in the beds still need the light."},
		{"map":"south_woods","text":"A dream.","fn":dream,"dark":true,"at":"mid","empty":true,"quiet":true,"lock":true,"fresh":true,"tint":DREAM},
		{"map":"in_heal","text":"Wake up.","fn":wake,"dark":true,"fresh":true,"empty":true,"at":"in","lock":true}]},
	{"id":"q1","title":"Until Morning","area":1,"first":true,"why":"You can't leave while the animals are attacking the door.","steps":[
		{"map":"starbrook","text":"Go outside and guard the door.","fn":until_morning,"empty":true,"quiet":true,"at":"door_heal","tint":NIGHT,"wake":["in_heal","b1"],"stay":"Not now. The people inside are counting on you."}]},
	{"id":"q2","title":"Three Small Lights","area":1,"give":{"w1":20,"m1":20},"steps":[
		{"map":"in_heal","text":"Talk to Remy in the healing house.","fn":ask_remy},
		{"map":"south_woods","text":"Follow the three lights into the South Woods.","fn":three_lights,"quiet":true,"tint":DUSK,"at":"start"}]},
	{"id":"q3","title":"Wanted","area":1,"pts":150,"give":{"m1":20,"c1":20},"steps":[
		{"map":"starbrook","text":"Sneak into the village without being seen.","fn":wanted,"empty":true,"quiet":true,"at":"south","tint":DUSK,"stay":"The Collectors are watching the road. Finish this first."},
		{"map":"in_heal","fresh":true,"text":"Get inside the healing house.","fn":inside}]},
	{"id":"s2","title":"The Torn Name","area":1,"scene":true,"steps":[{"map":"in_heal","text":"Bring the list of names to Remy.","fn":torn_name}]},
	{"id":"q4","title":"Something in the Well","area":1,"give":{"h1":20,"c1":20},"steps":[
		{"map":"starbrook","text":"Look into the well.","fn":the_well,"empty":true,"quiet":true,"at":"south","stay":"It's the only well in the village. Finish this first."}]},
	{"id":"q5","title":"What Briarback Ate","area":1,"steps":[
		{"map":"broken_trees","text":"Follow the broken trees.","fn":briarback,"at":"start"},
		{"map":"starbrook","text":"Remy is waiting for you in the square.","fn":first_light,"open":true},
		{"map":"starbrook","text":"Put the monster part into your chest piece, at the enchanting table.","fn":first_part,"open":true}]},
	{"id":"q6","title":"The Thorn Garden","area":1,"steps":[
		{"map":"thorn_garden","text":"Find the middle of the maze.","fn":garden,"at":"maze_in"}]},
	{"id":"q7","title":"The Hollow Stag","area":1,"steps":[
		{"map":"d1","text":"Go down to the seal that the Stag is guarding.","fn":stag,"way":"Take both halves of the key to the sealed gate on the North Road."},
		{"map":"starbrook","text":"Go home to Starbrook.","fn":sing,"dark":true,"empty":true,"at":"south","tint":NIGHT}]},
	{"id":"s3","title":"Counting Stars","area":1,"scene":true,"steps":[{"map":"starbrook","text":"Climb up to Remy on the roof of the healing house.","fn":counting,"tint":NIGHT}]},
	]
func talk()->Dictionary:
	return {
	"remy":[["","There's tea on the stove and a chair by the fire. Sit down for a moment, if you can."],["q1","You held that door all night for people you hardly know. I won't forget that, {name}.","Whenever you need to rest, the fourth bed is yours."],["q3","The Crown can hang up as many posters as it likes. In this house you're a guest, not a thief."],["q4","There was a toad in our well the whole time? I've been making tea with that water. I don't want to think about it."],["q6","Now you have both halves of the key. Please be careful behind that gate. Nobody has been down there for a very long time."],["s3","I still count the stars every night. If another one goes out, I'll know."],["b3_done","Half the sky is dark, {name}, and our lamps burn brighter than ever. That can't be a coincidence."],["remy_back","I check every night whether the last stars are still there. Then I make soup, because that's something I can do."]],
	"wat":[["","I'm Wat. Ever since the lamps got weak, I can't get warm. This fire is the only place where I still can."],["q7","The house has been warm since you broke that seal. I could go home now, but I like the company here."]],
	"hettie":[["","I'm Hettie. I've looked in every book here for a way to save a dying wisp. Nobody ever wrote one down."],["q3","In this old book, a thief steals a light from a castle. The last pages are missing. I'd love to know how it ended."],["q7","I came here because of my knee, and I stayed because of the books. The knee has been fine since spring."]],
	"carol":[["","I have a cheerful song ready, but this isn't the night for it. Nobody here feels like singing."],["q1","I wrote a song about the night you held the door. Everybody wants to hear it twice."],["q3","They hung your poster over all my notices! Don't worry. Nobody in this village will tell them anything."],["q7","Do you hear the brook? It sounded so thin all these years. Now it's louder than I am."],["remy_taken","The Collectors took Remy, and all our light with her. I can't sing. Please bring her home."],["remy_back","Remy and I sang together last night. She got half the notes wrong, and it was the best evening I can remember."]],
	"tam":[["","Do you really carry the wisp's light now? Is it heavy?"],["q2","I found a wisp once, behind our house. I gave it my blanket, but it went out anyway."],["q4","I dropped a copper nugget in the well and wished for a pet. Do you think the toad was my fault?"],["q7","When I grow up, I want to be a thief like you, and bring people their light back."]],
	"bram":[["","I'm Bram. I cut wood for the village. Something out there bit my axe in half, so today I don't."],["q1","If you need material, look for trees and rocks that shine. They give you wood and metal, and they grow back after a few minutes."],["q5","So it was Briarback who broke all those trees. He went through my fence, too. He never did that before the magic got weak."],["q7","The trees have new leaves. A month ago I thought this whole forest was dying."]],
	"nell":[["","I'm Nell. I sew for the village, but in this light I can hardly see my own needle."],["q3","You can make armor from what you find, dear. Animals drop hide, and the creatures that float and whisper drop cloth."],["q4","Try to wear five pieces of the same kind, from helmet to boots. They're made to work together, and that makes them stronger."],["q7","I can finally see what I'm sewing again. It turns out that half my socks have two heels."]],
	"odo":[["","I'm Odo, and this is my shop. The shelves are empty, because no trader dares to use the road anymore."],["q1","Use the work table whenever you like. You kept this village safe, so you don't need to ask."],["q4","Temper your weapon at the forge to make it stronger. It can fail, but then the next try is more likely to work."],["q7","A trader came through today, the first one in a year! He said the road is safe again, and that it was because of you."]],
	"odo2":[["","Come in and look around. There isn't much on the shelves until the traders come back."],["q7","Take a look! Candles, rope, even oranges. I haven't had oranges in years."]],
	"finn":[["","I'm Finn. I like to look at the stars in the brook at night. Remy knows every one of them by heart."],["q3","The Collectors asked me where you live. I sent them up the hill. We don't have a hill, so they're still looking for it."],["q7","There's a dark spot in the brook where a star used to be. Remy saw it too. What do you think it means?"]],
	"marta":[["","I'm Marta. My grandmother used to bow to the Stag in the woods, and it bowed back. Now nobody dares to go near it."],["q5","So Briarback swallowed half of a black key? Then somebody hid that key out there. I wonder who, and why."],["q7","The Stag is gone, then. I know you had no choice. I still put some apples by the gate for it."]],
	}
# ---------------------------------------------------------------- One Lamp Left
func _abed(slug:String,id:String,x:float,sleep:=false)->Npc:return q.npc(slug,id,Vector3(x,0,-3.)).lay(Vector3(x,0,-3.),sleep,1)
func lamp()->void:
	var W=G.world;var P:=G.player;q.scene_on();G.ui.fade_=1.;P.position=W.spot("in");P.yaw=PI;P.aim=Vector3(0,0,-1);P.rig.settle()
	var remy=q.npc("remy","remy",Vector3(-.75,0,-2.5),-1.9);remy.sit=true;remy.face_you=false;var a:=_abed("miner","bram",-7.);var b:=_abed("weaver","nell",-4.4);var c:=_abed("young","tam",7.)
	G.stage.show.modulate=NIGHT;q.tint=Color(.62,.60,.86)
	await q.cards(["Magic keeps this land alive. It lights the lamps, fills the wells and heals the sick. But every year there is less of it.","People blame one man for this: the Void Regent. He lives in a black keep in the north, and they say he takes all the magic for himself.","In the village of Starbrook, a healer named Remy Dee took you in when you had nowhere to go. Tonight, she needs your help."])
	await q.fade_in(1.2);await q.wait(1.3);remy.sit=false;await q.wait(.5);q.walk(remy,[W.spot("lamp")+Vector3(.2,0,-1.2)],1.7);await q.you_to(W.spot("lamp")+Vector3(0,0,1.4),remy);await q.wait(.5);remy.yaw=0.;remy.face_you=true
	await q.say(["remy|{name}, I need you. I have nine sick people here, and the lamps that keep them alive are running out of magic.","remy|This is the last one that still works. Please carry it to each bed, so that everyone gets a little of its light."])
	q.scene_off();var l=q.prop("lanternl",W.spot("lamp")+Vector3(-.7,0,.1),0.,.62,false);var gl=W.glow(0,0,3.6,Color("ffcf80"),.04,.6)
	q.obj("Walk with %s. Press %s to pick up the lamp."%[G.input.name("move"),G.input.name("use")]);await q.use(l,"Pick up the lamp");P.carry=l
	q.every(func(_d):if is_instance_valid(P.carry) and P.carry.has_meta("gl"):P.carry.get_meta("gl").position=Vector3(P.carry.position.x,.04,P.carry.position.z));l.set_meta("gl",gl)
	var said:=[["bram|Thank you. As long as the light is here, it doesn't hurt so much."],["nell|Oh, that's warm. Stay here a moment, dear. It gets so dark when you walk away."],["tam|The flame is so small. Will it still be there tomorrow?"]];var i:=0
	for n in[a,b,c]:
		q.obj("Carry the light to each bed.",n);q.note="%d of 3"%i;await q.use(n,"Hold up the lamp",2.3,1.5);P.face(n.position-P.position);G.fx.rise(l.position,10,Color("ffe0a0"),.5,1.);await q.say(said[i]);i+=1
	q.note="";q.scene_on();G.audio.play("break");var o:=G.fx.orb(Color("ffe9a0"),.01);o.queue_free();P.carry=null;var at=l.position;W.drop_prop(l);gl.queue_free();var d=q.prop("lantern",Vector3(P.position.x+.5,0,P.position.z+.4),20.,.62,false);d.position.y=0.;at.y=.6;G.fx.spark(at,16,Color("ffcf80"),2.);q.tint=Color(.38,.38,.66);await q.wait(.9)
	await q.say(["remy|Oh no. That was our last lamp. It isn't your fault, {name}. There was almost no magic left in it."]);var w=q.npc("candle-wisp","wisp",W.spot("win")+Vector3(4.5,0,-.3),-PI*.5);q.cam(W.spot("win"));q.walk(w,[W.spot("win")+Vector3(.2,0,.2)],1.4);await q.wait(2.4)
	await q.say(["tam|Look! There's a light at the window!","remy|That's a candle wisp, a tiny piece of living magic. It's dying, just like our lamps. I'm sorry, {name}. There's nothing we can do for it."])
	q.cam_done();q.obj("Reach out to the wisp.",w);w.face_you=false;await q.use(w,"Reach out",2.2)
	q.scene_on();P.face(w.position-P.position);P.rig.play("free_reach",1.4);G.audio.play("cast");await q.wait(.5)
	for k in 26:G.fx.spark(w.position.lerp(P.position,k/26.)+Vector3(0,1.,0),3,Wisp.BLUE,1.2,.6);await q.wait(.035)
	G.audio.play("level");G.fx.rise(P.position,70,Wisp.BLUE,.6,2.);w.rig.param("gone",1.);await q.wait(.5);P.rig.want_kneel=true;await q.say(["remy|The light didn't go out. You're carrying it! {name}? {name}, stay with me!"]);G.ui.fade_c=Color(.97,.93,.84);await q.fade_out(.8);P.rig.want_kneel=false;q.scene_off()
# ---------------------------------------------------------------- the dream, where you try all three classes
func dream()->void:
	var W=G.world;var P:=G.player;var S:=G.S;q.scene_on();G.ui.fade_=1.;G.ui.fade_c=Color(.97,.93,.84);G.god=false
	await q.cards(["In your dream you are three different people, one after the other."]);G.ui.fade_c=Color(.03,.03,.06)
	var I:=G.input;var m=W.spot("mid")
	for c in["melee","ranged","magic"]:
		S.flags["dream"]=true;S.cls=c;G.start_gear(c);P.refresh(true);P.warp(W.slide(m,Vector2(.01,0),.4));P.dash_n=G.max_dash();P.spec_cd=0.;G.fx.rise(P.position,40,Color("e0d0ff"),.6,2.);await q.fade_in(.4);q.scene_off();G.no_exit=true
		G.ui.banner({"melee":"You are a fighter.","ranged":"You are an archer.","magic":"You are a mage."}[c],{"melee":"You fight up close, and you hit hard.","ranged":"You stay far away, and you're fast.","magic":"Your light does the fighting for you."}[c])
		var E:=[]
		for i in 2:
			var e:=G.spawn(["briar-boar","thorn-slinger"][0 if c!="ranged" else i],m+Vector3([-6.,6.][i],0,-4.5),{"lv":1,"no_pts":true,"awake":false});e.maxhp*=.42;e.hp=e.maxhp;e.dmgv*=.35;e.passive=true;e.rig.param("ghost",1.);E.append(e)
		q.obj("Attack with %s."%I.name("attack"),E[0]);var hp0:float=E[0].hp+E[1].hp
		while is_instance_valid(E[0]) and is_instance_valid(E[1]) and E[0].hp+E[1].hp>=hp0-1.:await q.f()
		for e in E:if is_instance_valid(e) and e.alive():e.passive=false;e.st="chase"
		if c=="melee":
			q.obj("When the ground turns red, get out of there. Press %s to dash."%I.name("dash"),null);var n:=P.dash_n;var t:=0.
			while P.dash_t<=0. and t<14. and E.any(func(e):return is_instance_valid(e) and e.alive()):t+=q.dt();await q.f()
		q.obj("Press %s for your special move. The round light shows when it's ready again."%I.name("special"),null);var t2:=0.
		while P.spec_cd<=0. and t2<16. and E.any(func(e):return is_instance_valid(e) and e.alive()):t2+=q.dt();await q.f()
		q.obj("Finish the fight.");await q.beat(E);await q.wait(.6);q.scene_on();G.ui.fade_c=Color(.97,.93,.84);await q.fade_out(.35)
	G.ui.fade_=.0;G.ui.sc.cset="melee";G.ui.open("class");var r=q.run;var k:int=await G.ui.picked
	if r!=q.run:await q.dead
	S.flags.erase("dream");S.cls=DB.CLASS[k];G.start_gear(S.cls);G.ui.fade_=1.;P.refresh(true);P.spec_cd=0.
func wake()->void:
	var W=G.world;var P:=G.player;q.scene_on();G.ui.fade_=1.;q.tint=Color(.62,.60,.86);G.ui.fade_c=Color(.03,.03,.06);P.position=W.spot("b4")+Vector3(0,0,-.4);P.yaw=.6;P.rig.visible=false;P.locked=true;var bed:=Vector3(-4.4,0,2.6);var me=q.npc("folk","you_",bed);me.lay(bed,true,2)
	for n in[["miner","bram",-7.],["weaver","nell",-4.4],["young","tam",7.]]:_abed(n[0],n[1],n[2])
	var remy=q.npc("remy","remy",Vector3(-3.1,0,2.5),-PI*.5);remy.sit=true;await q.wait(.5);await q.fade_in(1.);await q.wait(1.2);await q.say(["remy|You're awake, thank goodness. You caught that wisp's light, and then you slept for hours.","remy|The magic didn't hurt you. You can carry it. I've been a healer all my life, {name}, and I've never seen that happen."]);await q.fade_out(.25);me.get_up();q.bye(me);me.visible=false;P.rig.visible=true;remy.sit=false;P.locked=false;P.refresh(true);await q.fade_in(.35)
	G.audio.play("roar",-4.);G.stage.shake=.1;await q.wait(.6)
	await q.say(["remy|Those are the animals from the woods! They're starving for magic, and they can smell yours. They'll break down the door to get to it.","remy|With your light I can keep everyone here alive until morning. But I can't do that and fight. Will you guard the door for me?"])
	var c=await q.ask([],["I've got the door.","What if I can't?"])
	await q.say(["remy|Thank you. Call me if you need me. I'll be right behind that door." if c==0 else "remy|Then you come back in, I patch you up, and we try again. You're not alone in this."]);G.S.flags["awake"]=true
# ---------------------------------------------------------------- Until Morning
func _astray(g:Array):   ## the closest of them, when you have run off and none is near you
	var b=null;var bd:=1e9
	for e in g:
		if is_instance_valid(e) and e.alive():
			var l:float=e.position.distance_to(G.player.position)
			if l<bd:bd=l;b=e
	return b if bd>9. else null
func until_morning()->void:
	var W=G.world;var P:=G.player;var d=W.spot("door_heal")+Vector3(0,0,1.2);var w=q.ward(d,6500.+1500.*mini(4,int(G.S.stats.get("door",0))),1.5);   # a door that gave way is a stronger door the next time
	G.boost=1.35;q.meter_c=Color("ffd76a");q.obj("Keep the animals away from the door until sunrise.",null)
	G.ui.banner("Until Morning","Keep the animals away from the door.");await q.wait(1.5);var waves:=[["briar-boar","briar-boar"],["thorn-slinger","briar-boar"],["thorn-slinger","thorn-slinger","briar-boar"],["briar-boar","thorn-slinger","briar-boar"]];var from:=["w1","w3","w2","w1"]
	for i in waves.size():
		var g:=[];var p=W.spot(from[i])
		for k in waves[i].size():
			var e:=G.spawn(waves[i][k],G.ring_at(p,k,waves[i].size(),1.8),{"group":g,"awake":true,"home":d});e.set_meta("ward",w);e.pace=.8;e.tgt=w if k%2==0 else null
			if e.tgt==null:e.home=e.position
		while true:
			var n:=0
			for e in g:
				if is_instance_valid(e) and e.alive():
					n+=1;e.home=P.position
					if e.hits_on>0:e.tgt=null
			q.meter=(i+1.-n/float(waves[i].size()))/waves.size();q.tint=NIGHT.lerp(Color(1.,.90,.84),q.meter*q.meter);q.note="The door holds: %d%%"%int(100.*w.hp/w.maxhp);q.mk=_astray(g)
			if w.hp<=0.:G.stat("door");await q.again("The door broke. Remy blocks it with a bed. Try again!")
			if n==0:break
			await q.f()
		if i==1:await q.say(["|Remy calls through the door.","remy|They're all still breathing! How much longer until morning?","you|A few more hours. Keep going!"])
		if i<waves.size()-1 and w.hp<w.maxhp*.9:w.hp=minf(w.maxhp,w.hp+w.maxhp*.2);G.ui.toast(["Remy pushed a bed against the door.","Remy pushed a second bed against the door.","Remy is running out of beds."][i]);G.audio.play("thud")
		await q.wait(1.2)
	G.boost=1.;q.note="";q.meter=-1.;q.scene_on();G.audio.scene("town1");q.tint=Color.WHITE;await q.wait(1.2);var remy=q.npc("remy","remy",W.spot("door_heal")+Vector3(0,0,.7),0.);await q.you_to(W.spot("door_heal")+Vector3(.6,0,2.6),remy)
	await q.say(["remy|The sun is coming up, and the animals are leaving. You did it, {name}. All nine of my patients are alive."]);var carol=q.npc("singer","carol",W.spot("guard")+Vector3(7,0,3),-PI*.5);await q.walk(carol,[P.position+Vector3(1.8,0,.4)],3.4);P.face(carol.position-P.position)
	await q.say(["carol|We sat in the dark all night and listened to those animals. Not one of them got into the house. Was that you?","carol|I'm Carol Brooks. I sing here in the village, when there's a reason to. I think you just gave me one.","remy|It only worked because {name} can carry magic. But we have to be careful. The Queen says that all magic belongs to the Crown.","remy|If her Collectors hear about this, they'll call you a thief and come for you."])
	q.town(1);G.ui.banner("Starbrook is your ally","The people here now gather Copper and Pine for you. Look in the cart by the notice board.");await q.wait(2.5);G.audio.scene("")
# ---------------------------------------------------------------- Three Small Lights
func ask_remy()->void:
	var r=q.get_npc("remy");q.obj("Talk to Remy in the healing house.",r);r.set_meta("mute",true);await q.use(r,"Talk to Remy");await q.say(["remy|I saw three more wisps fly toward the South Woods. They're so weak that they'll go out before tonight.","remy|You can carry their light, like you did with the first one. Then it isn't lost, and I can use it to heal people. Hurry, they're almost out!"])
	r.remove_meta("mute")
func three_lights()->void:
	var W=G.world;var P:=G.player;q.meter=1.;q.meter_c=Wisp.BLUE;var L:=[];q.obj("Catch the three wisps before they go out. Dash to get close.")
	for s in["w1","w2","w3"]:var n=q.npc("candle-wisp",s,s);n.face_you=false;n.set_meta("goal",n.position);n.set_meta("rest",0.);L.append(n)
	var left:=130.;var got:=0
	while L.size()>0:
		var dt=q.dt();left-=dt*(1. if got<3 else 0.);q.meter=left/130.;q.note="%d of 3"%got;var b:Npc=null
		for n in L:
			var d:Vector3=n.position-P.position;d.y=0;var l:=d.length()
			if b==null or l<b.position.distance_to(P.position):b=n
			if l<1.15:
				L.erase(n);got+=1;G.audio.play("level",-6.);G.fx.rise(n.position,40,Wisp.BLUE,.4,1.8);P.rig.play("free_reach",.6)
				for k in 12:G.fx.spark(n.position.lerp(P.position,k/12.)+Vector3(0,.9,0),2,Wisp.BLUE,.8,.5)
				q.bye(n);G.ui.toast(["You saved the first wisp. Its light is safe with you.","The second one used to light somebody's kitchen. For a moment, you can see it.","You saved the third wisp. It was almost out."][got-1]);break
			var rest:float=n.get_meta("rest");n.set_meta("rest",rest-dt)
			if l<5.5 and rest<=0.:
				var best=n.position;var bs:=-1e9
				for k in 14:
					var a:=atan2(d.x,d.z)+randf_range(-1.6,1.6);var p:Vector3=n.position+Vector3(sin(a),0,cos(a))*randf_range(4.,7.)
					if W.clear(p.x,p.z)>.8 and W.sees(n.position,p):var s:=p.distance_to(P.position)+randf()*2.;if s>bs:bs=s;best=p
				if bs<0.:best=W.slide(n.position,Vector2(d.z,-d.x).normalized()*4.,.4)
				n.walk([best],6.4);n.set_meta("rest",randf_range(1.15,1.7))
			if randf()<dt*8.:G.fx.rise(n.position+Vector3(0,.8,0),1,Wisp.BLUE,.2,.3)
		q.mk=b
		if left<=0.:await q.again("The last wisp went out.")
		await q.f()
	q.meter=-1.;q.note="";q.mk=null;await q.wait(.6);q.scene_on();await q.say(["|You saved all three wisps. You carry their light now, and it won't go out.","|Then you hear a voice from the village. Somebody is reading names out loud, and one of them is yours."]);q.scene_off();G.S.flags["hunted"]=true
# ---------------------------------------------------------------- Wanted
func wanted()->void:
	var W=G.world;var P:=G.player;q.scene_on();var a=q.npc("collector","collector",W.spot("poster")+Vector3(1.4,0,1.2),0.);var b=q.npc("collector","collector2",W.spot("list")+Vector3(-1.2,0,1.4),0.);var po=W.find("poster",W.spot("poster").x,W.spot("poster").z,6.);q.cam(W.spot("poster"));await q.wait(1.2)
	await q.say(["collector|By order of Queen Maren! All magic in this land belongs to the Crown. Whoever keeps it for themselves is a thief.","collector|There is such a thief in this village. Nobody may hide them, feed them or help them!","collector2|Nobody is coming out to listen to you.","collector|They can hear me very well behind their curtains. The poster is up. Now we search every house."]);q.scene_off()
	var ga:=Sneaker.new().go(q,a,[W.spot("poster")+Vector3(3,0,2.5),W.spot("plaza")+Vector3(-3,0,5),W.spot("board")+Vector3(1,0,3),W.spot("work")+Vector3(0,0,3)],5.6);var gb:=Sneaker.new().go(q,b,[W.spot("list")+Vector3(-3,0,2),W.spot("ne")+Vector3(1,0,3),W.spot("east")+Vector3(0,0,3),W.spot("se")+Vector3(0,0,-3)],5.6)
	q.guards=[ga,gb];q.obj("Take the Collectors' list and your poster. Don't let their lantern light touch you.");var W2=W;var li=q.prop("page",W.spot("list"),0.,1.,false);var gl=W.glow(W.spot("list").x,W.spot("list").z,1.1,Color("ffe9a0"))
	await q.each([[W.spot("list"),"Take the list",func():W2.drop_prop(li);gl.queue_free();G.audio.play("find");G.ui.toast("You have their list of names.")],[W.spot("poster"),"Take down your poster",func():
		if po:W2.drop_prop(po)
		G.audio.play("find");G.ui.toast("They drew your nose wrong. The eyes are pretty good.")]],"Taken")
	q.obj("Sneak into the healing house.",W.spot("door_heal"));await q.use("door_heal","Slip inside",1.9);q.guards=[];G.audio.play("open");await q.fade_out(.3);q.bye(a);q.bye(b);G.S.flags["poster"]=true
func inside()->void:   ## the door is shut, and only now it is done
	var P:=G.player;q.scene_on();q.obj("");P.face(Vector3(0,0,1));P.rig.play("free_hold",1.2);await q.wait(.7);await q.say(["|You close the door quietly behind you. Outside, two lanterns go past the window, and the footsteps get softer.","|They didn't see you. You're safe in Remy's house, and you have their list."]);q.scene_off()
func torn_name()->void:
	var W=G.world;var r=q.get_npc("remy");r.set_meta("mute",true);q.obj("Bring the list to Remy.",r);await q.use(r,"Show her the list");q.scene_on();await q.you_to(r.position+Vector3(-1.3,0,.7),r);q.cam(r.position)
	await q.say(["remy|These are all people who could carry magic, like you. A ferryman, two sisters, a boy of nine. The Crown has hunted them for years.","remy|A line through the name means the Collectors caught them. And here at the bottom, they added you.","remy|But look at this one. There's no line through it. Somebody scratched at it until the paper tore. All I can read is the first letter, an A."]);var c=await q.ask(["remy|I think this person got away. And I think the Crown is still afraid of them."],["Or ashamed of them.","They won't catch me either."])
	await q.say(["remy|Maybe both. Let's remember that letter. I have a feeling it matters." if c==0 else "remy|No, they won't. Not as long as I have a door I can lock."]);q.scene_off();r.remove_meta("mute")
# ---------------------------------------------------------------- Something in the Well
func has_made()->bool:
	for w in G.S.weapons+G.S.inv:if w and w.k=="weapon" and int(w.t)>=1:return true
	return false
func first_weapon()->void:
	if has_made():return
	var odo=q.get_npc("odo");if odo and not G.S.flags.has("odo_gift"):
		q.obj("Talk to Odo at the work table.",odo);odo.set_meta("mute",true);await q.use(odo,"Talk to Odo");await q.say(["odo|I'm Odo, I run the shop. You held that door all night with that old blade? I can't believe you're still alive.","odo|You need something better before the Collectors come back. Take this wood and metal. My work table will do the rest."]);odo.remove_meta("mute");G.S.flags["odo_gift"]=true
		var need:=DB.cost(DB.item("weapon",G.S.cls,1,{"melee":"sword","ranged":"bow","magic":"wand"}[G.S.cls]));for k in need:var miss:int=need[k]+(5 if k==DB.main_mat(DB.item("weapon",G.S.cls,1,{"melee":"sword","ranged":"bow","magic":"wand"}[G.S.cls])) else 0)-int(G.S.mats[k]);if miss>0:G.give(k,miss,null,true)
	q.obj("Make your first weapon at the work table. Shining trees and rocks give you more wood and metal.","work")
	while not has_made():await q.f()
	G.audio.play("quest");G.ui.toast("Now temper it at the forge to make it stronger.")
func first_temper()->void:
	var t:=func()->bool:
		for w in G.S.weapons+G.S.inv:if w and w.k=="weapon" and int(w.get("tm",0))>=1:return true
		return false
	q.obj("Temper your new weapon once at the forge, next to the work table.","forge")
	while not t.call():await q.f()
	G.ui.toast("Something very big is moving in the well.");await q.wait(1.)
func the_well()->void:
	var W=G.world;var P:=G.player;var c=W.spot("well");var well=W.find("well",c.x,c.z,6.);var at=well.position;q.obj("Look into the well.",at);await q.near(at,4.)
	q.scene_on();q.cam(at);var toad=q.npc("mossback-toad","toad",at+Vector3(0,0,.1),0.);toad.position.y=.35;toad.rig.scale*=.8;G.audio.play("roar",-6.);G.stage.shake=.08;await q.wait(1.);var carol=q.npc("singer","carol",P.position+Vector3(2.4,0,1.2),0.)
	await q.say(["carol|There's a giant toad in our well! It drank all the magic in the water, and now it's too fat to climb out.","carol|We can't fight it in there. The water heals it as fast as we can hit it. So the wall of the well has to come down.","carol|Those rams run at anyone they see. Stand with your back to the well, and jump aside at the last moment. Then they'll break the wall for us."]);q.scene_off();var n0=c
	q.bye(carol);q.obj("Stand with your back to the well, and step aside when a ram charges.",at);var cracks:=[0];var R:=[]
	var cb:=func(e:Enemy,p:Vector3):
		if e.slug=="goldhorn-ram" and Vector2(p.x-at.x,p.z-at.z).length()<2.6 and cracks[0]<3:cracks[0]+=1;G.audio.play("break");G.stage.shake=.16;G.fx.spark(at+Vector3(0,.8,0),30,Color("d8d0c0"),4.);G.ui.toast(["","The wall is cracking.","One more hit and it breaks!","The wall is down!"][cracks[0]]);e.stun=1.6
	G.bump.connect(cb);var th=q.ward(Vector3(at.x,0,at.z),1e9,.1);G.wards.erase(th);th.queue_free();G.hitables.append({"node":toad,"r":1.1,"hit":func():G.ui.num(toad,str(randi_range(20,60)),Color.WHITE);G.fx.rise(toad.position,12,Color("9af09a"),.8,1.4);G.ui.pop(toad,"The water heals it")})
	q.set_meta("bot",func(P2,I,_b)->bool:
		var e:=G.nearest(P2.position,40.)
		if e==null:return false
		var w=at+(at-e.position).normalized()*2.6;w.y=0;var v=G.world.path_dir(P2.position,w) if P2.position.distance_to(w)>.4 else Vector3.ZERO;I.fake_move=Vector2(v.x,v.z);return true)
	while cracks[0]<3:
		q.note="Wall: %d of 3"%cracks[0];R=R.filter(func(e):return is_instance_valid(e) and e.alive())
		if R.size()<2:
			var s:String=["ram1","ram2","ram3"][randi()%3];var e:=G.spawn("goldhorn-ram",W.spot(s),{"awake":true,"no_pts":true});e.big_cd=1.4;e.dmgv*=.5;R.append(e)
		for e in R:e.home=P.position;if e.big_cd>4.:e.big_cd=4.
		await q.f()
	q.remove_meta("bot");G.bump.disconnect(cb);q.note="";await q.wait(.4);for e in R:if is_instance_valid(e) and e.alive():e.no_pts=true;e.beaten()
	G.hitables=G.hitables.filter(func(h):return not is_instance_valid(h.node) or h.node!=toad)
	W.drop_prop(well);q.prop("wellb",at,0.,1.,true);G.S.flags["wellb"]=true;var to=W.slide(at+Vector3(0,0,2.6),Vector2(.01,0),1.);q.bye(toad);var T:=G.spawn("mossback-toad",to,{"awake":true});G.stage.shake=.12;G.audio.play("thud");q.obj("The toad is out! Beat it.");await q.beat([T]);await q.wait(.8)
	q.scene_on();var ca=q.npc("singer","carol",P.position+Vector3(2.,0,.8),-PI*.5);P.face(ca.position-P.position);await q.say(["carol|So that's where our magic went. These animals aren't evil. There's so little magic left that they fight over every drop, just like us.","carol|Thank you. The water is clean again. Now I have to tell Remy what she's been putting in her tea."]);q.scene_off();G.S.flags["wellb"]=true
# ---------------------------------------------------------------- What Briarback Ate
func briarback()->void:
	var W=G.world;q.obj("Follow the broken trees.","t1")
	await q.near("t1",5.);G.ui.toast("Whole trees, snapped in half. Something very big ran through here in a rage.");q.obj("Follow the broken trees.","boss")
	var b=await q.boss("old-briarback","boss",{"stay":"briar_","say":["|This is Old Briarback. He has lived in these woods longer than the village has, and he never hurt anyone.","|But he swallowed something, and it is driving him mad with pain. Now he attacks everything that moves.","|When roots grow in a ring around you, get out before the ring closes."]});q.won("m1a");q.scene_on();q.cam(q.fell);await q.wait(.5);await q.say(["|Old Briarback coughs and shakes, and something black falls out of his mouth. That's what he had swallowed!","|Without it, the pain in his eyes is gone. He looks at you for a moment, and then he falls asleep."]);await q.key_drop(1,"l",q.fell,"Pick up what Briarback had swallowed.");await q.wait(1.8);q.scene_on()
	await q.say(["|So this is what Briarback had swallowed: half of a black key, as cold as ice. It carries the mark of the Void Regent.","|The same mark is on the sealed gate on the North Road. People say the Regent keeps this valley's magic behind it, under a seal.","|If you find the other half and break that seal, the magic could come back to Starbrook."]);q.scene_off()
# the enchanting table: Remy shows it, and gives the light for the first one
func has_light()->bool:
	for w in G.S.weapons+G.S.inv+G.S.wear.values():if w and w.has("en"):return true
	return false
func first_light()->void:
	if has_light():return
	var W=G.world;var P:=G.player;var at=W.spot("ench");var remy=q.npc("remy","remy",at+Vector3(-2.,0,.1),.5)
	if not G.S.flags.has("remy_table"):
		q.obj("Talk to Remy in the square.",remy);await q.use(remy,"Talk to Remy");q.scene_on();q.cam(at+Vector3(-.6,0,0),0.)
		await q.say(["remy|So Briarback had half of the Regent's key? Then we really can open the sealed gate. But first, let me help you get ready for it.","remy|This is my grandmother's enchanting table. It puts a bit of magic into the things you wear and carry, so they serve you better."]+["remy|Each enchantment uses up sparks, and I saved enough for one. Pick something you want to keep for a while."]);q.scene_off();G.S.flags["remy_table"]=true;var w=G.own_weapon()
		var m:=DB.main_mat(w) if int(w.t)>0 else "m1";if int(G.S.sparks)<5:G.give("sparks",5-int(G.S.sparks),null,true)
		if int(G.S.mats[m])<5:G.give(m,5-int(G.S.mats[m]),null,true)
	q.obj("Put your first enchantment on something at the enchanting table.","ench")
	while not has_light():await q.f()
	await q.wait(.6);remy.yaw=atan2(P.position.x-remy.position.x,P.position.z-remy.position.z);G.fx.rise(P.position,40,Color("d8a8ff"),.6,2.);await q.say(["remy|It worked! My grandmother would have liked you, {name}."])
func first_part()->void:
	var C:Array=(G.S.wear.values()+G.S.inv).filter(func(i):return i and DB.sockets(i)>0)
	if C.is_empty() or C.any(func(i):return i.get("so","")!=""):return
	if G.S.parts.is_empty():G.S.parts.append("moss")
	var remy=q.npc("remy","remy",G.world.spot("ench")+Vector3(-2.,0,.1),.5);remy.set_meta("mute",true);await q.say(["remy|One more thing. That strange lump the toad left behind is a monster part. Strong creatures drop them sometimes.","remy|Your chest piece has a small socket, and the part fits into it. Use the same table, under Sockets."]);remy.remove_meta("mute")
	G.S.flags["socket"]=true;q.obj("Put the part into your chest piece, at the enchanting table under Sockets.","ench");q.set_meta("lesson","socket")
	while not (G.S.wear.values()+G.S.inv).any(func(i):return i and i.get("so","")!=""):await q.f()
	q.remove_meta("lesson")
	while G.ui.screen!="":await q.f()
# ---------------------------------------------------------------- The Thorn Garden
func garden()->void:
	var W=G.world;var P:=G.player;q.obj("Find the middle of the maze. Watch out for the red lines.","maze_in");await q.near("maze_in",3.);G.ui.toast("Somebody planted this maze on purpose, to keep people out.");q.mk=null;q.set_meta("goal","boss");var on:=[true];_thorns(on)
	while P.position.distance_to(W.spot("boss"))>(9. if not q.passed("mid") else 7.6):await q.f()
	on[0]=false;q.mark_here("mid","boss2" if W.spots.has("boss2") else "m4")
	await q.boss("thistle-queen","boss",{"stay":"thistle","r":7.5,"say":["thistle|Stop there. I am the Thistle Queen, and I grew this maze to keep people like you away from the sealed gate.","thistle|The seal behind it has to stay shut. I guard half of the key, and I won't give it to someone who doesn't know what they're opening."]});q.won("m1b");q.scene_on()
	await q.say(["thistle|Then take it. But when you're down there, and you hear something breathing under the floor, remember that I tried to stop you."]);await q.key_drop(1,"r",q.fell,"Pick up the half of the key that the Thistle Queen dropped.");await q.wait(2.);q.scene_on();var at=W.slide(P.position,Vector2(9.,-3.5),.5);var h=q.npc("pale-hunter","pale",at,0.);h.rig.param("ghost",1.);q.cam(at,3.);G.audio.play("notice",-4.);await q.wait(1.6);await q.say(["|At the end of the path stands a pale figure, watching you. It doesn't move at all.","|Then it's gone. You're sure that you have never met it, and just as sure that it was following you."]);var t:=0.
	while t<.8:t+=q.dt();h.rig.param("gone",minf(1.,t/.8));await q.f()
	q.bye(h);q.scene_off()
func _thorns(on:Array)->void:   ## lines of thorns shoot down the paths of the maze
	var W=G.world;var P:=G.player;var r=q.run
	while on[0]:
		await q.wait(2.6)
		if r!=q.run or not on[0]:return
		if G.busy or not W.spots.has("maze_in") or P.position.x<W.spot("maze_in").x-2.:continue
		var best:=Vector3.ZERO;var bl:=0.
		for i in 8:
			var d:=Vector3(1,0,0).rotated(Vector3.UP,i*PI*.25);var l:=0.
			while l<14. and W.raw(P.position.x+d.x*l,P.position.z+d.z*l)<-.2 and W.near_solid(P.position.x+d.x*l,P.position.z+d.z*l,0.)[0]>.05:l+=.5
			if l>bl:bl=l;best=d
		if bl<3.5:continue
		var s:=P.position+best*(bl-.4);Haz.new({"k":"line","w":1.15,"len":bl+8.,"wid":1.3,"pos":s,"dir":-best,"info":{"d":DB.at(DB.ND,maxi(1,G.lv())),"c":"ranged","m":1.,"src":null},"sound":"beam","spark":"9ccc62","look":["thorn","5a8a3a"]})
# ---------------------------------------------------------------- The Hollow Stag
func stag()->void:
	var W=G.world;var P:=G.player;
	if not q.passed("E"):q.obj("Find the Stag. Rest at a fire if you pass one.","E");await q.near("E",4.);q.mark_here("E","E")
	q.obj("The seal is close. The Stag is standing in front of it.","Z")
	await q.boss("hollow-stag","Z",{"r":9.5,"say":["|This is the Hollow Stag. It protected these woods long before there was a village, and nobody had to be afraid of it.","|Now there is nothing left behind its eyes. It guards the Void Regent's seal, and it won't let you pass."],"at_half":"The seal gives it strength. The rings come faster now."});q.won("b1")
	var seal=W.find("seal",W.spot("Z").x,W.spot("Z").z,20.);var sp:Vector3=seal.position if seal else W.spot("Z");q.obj("Break the seal.",sp);await q.use(sp,"Break the seal",2.6);await break_seal(sp,"poison",["|The black seal cracks right down the middle, and the magic behind it breaks free.","|It rushes past you, up through the roots, back to the woods and the village. A little of it stays with you. It's green, and it stings."])
	S_open("d1");await q.wait(.4)
	G.audio.play("boom",2.,.55);G.stage.shake=.16;await q.wait(.9);await q.say(["|The seal is broken. Then the ground shakes. Far below you, something big is awake, and it knocks once, like it wants to be let out.","|You tell yourself it was only a falling rock."]);q.scene_off();G.S.flags["b1_done"]=true;await q.fade_out(.5);_home.call_deferred()
func S_open(_d:String)->void:pass
func _home()->void:G.go("starbrook","south")
func break_seal(p:Vector3,el:String,L:Array)->void:
	var P:=G.player;q.scene_on();q.cam(p);P.face(p-P.position);P.rig.play("free_reach",2.);G.audio.play("cast");await q.wait(.9);G.audio.play("break");G.stage.shake=.3;G.fx.puff(p,40,Color("b080ff"))
	for i in 34:G.fx.rise(p,7,Color("ffe9a0") if i%3 else G.glow_color(),2.4,3.);G.stage.shake=maxf(G.stage.shake,.06);await q.wait(.05)
	await q.say(L)
	if not G.S.elems.has(el):G.S.elems.append(el)   # dev mode may have given it already
	G.S.elem=el;G.audio.play("element");G.fx.rise(P.position,50,Color.html(DB.ELEM[el][2]),.6,2.);G.ui.banner(DB.ELEM[el][0]+" for your weapon",DB.ELEM[el][1]);await q.wait(2.8)
func sing()->void:
	var W=G.world;var P:=G.player;q.scene_on();G.ui.fade_=1.;G.audio.scene("feast");var c=W.spot("plaza");P.warp(W.slide(c+Vector3(0,0,8),Vector2(.01,0),.4));P.yaw=PI
	var L:=[["singer","carol",-1.5,1.5],["young","tam",1.8,2.6],["miner","bram",-4.2,3.],["weaver","nell",4.4,1.6],["chandler","odo",3.4,-1.2],["lookout","finn",-3.8,-1.4],["remy","remy",.6,-1.6]];var N:=[]
	for a in L:var n=q.npc(a[0],a[1],W.slide(c+Vector3(a[2],0,a[3]),Vector2(.01,0),.5),0.);N.append(n)
	for g in 9:var p=c+Vector3(randf_range(-10,10),0,randf_range(-6,5));W.glow(p.x,p.z,2.6,Color("ffd890"),.04,.5)
	await q.fade_in(1.);q.cam(c+Vector3(0,0,2));await q.you_to(c+Vector3(0,0,5));await q.say(["carol|The brook is shining again! I haven't seen that since I was a little girl. Come on, everyone, sing!"]);var t:=0.
	while t<3.4:t+=q.dt();for n in N:n.talk=.6+.4*sin(t*7.+n.position.x);if q.luck(.12):G.fx.rise(n.position,2,Color("ffe9a0"),.4,1.8)
	await q.say(["bram|All the lamps in my house came on by themselves. You really did it. You brought our magic back!","tam|Our lamps came on too! Our cat was sleeping right next to one, and now her fur glows. I think she likes it.","carol|The Crown says you're a thief. Then this song is for the thief!"]);var r=q.get_npc("remy");q.cam(r.position);r.face_you=false;r.yaw=PI;r.talk=0.;await q.wait(.9);await q.say(["|Everyone sings. Only Remy stands by the brook and looks down at the water.","remy|{name}, come here for a moment. Do you see this dark spot between the stars?","remy|The stars are reflected in the brook, and I know every one of them. There was a star right here yesterday. Now it's gone."]);G.audio.scene("");await q.fade_out(.6);q.bye(r);q.scene_off();await q.f();G.ui.fade_=0.
func counting()->void:
	var W=G.world;var P:=G.player;var d=W.spot("door_heal");var ho=W.find("healing",d.x,d.z-3.,6.);var H:Vector3=ho.position if ho else d-Vector3(0,0,3.2)
	var foot:=H+Vector3(3.02,0,3.32);q.temp.append(q.prop("ladder",foot,0.,1.,false))
	var top:=H+Vector3(-.9,4.0,.12);var r=q.npc("remy","remy",top,0.);r.face_you=false;r.seat=11.;r.set_meta("mute",true)   # she sits on the ridge of the roof, and you can see her from the square
	var lk:=[true,r];q.every(func(_d):if lk[0] and is_instance_valid(lk[1]):lk[1].position=top)
	q.obj("Remy is sitting on the roof of the healing house. Climb the ladder to her.",foot);await q.use(foot+Vector3(0,0,.5),"Climb up to her",1.8);q.scene_on();P.face(Vector3(0,0,-1));await q.fade_out(.5)
	var sky:=_stars(H+Vector3(0,4.45,0));q.temp.append(sky);var v0:float=G.stage.view_to;G.stage.view_to=.5;G.stage.view=.5;G.stage._scale()
	var me:=H+Vector3(.35,4.0,.12);P.locked=true;var so:Variant=ho.get_meta("solid") if ho and ho.has_meta("solid") else null
	if so:so.on=false
	P.position=me;P.vel=Vector3.ZERO;P.yaw=0.;P.rig.yaw=0.;P.rig.shown_yaw=0.;P.rig.seat=11.;q.cam(H+Vector3(-.2,4.9,0),40.);G.stage.focus=H+Vector3(-.2,4.9,0)
	q.every(func(_d):
		if not lk[0]:return
		P.position=me;P.vel=Vector3.ZERO
		if q.luck(.10):G.fx.rise(H+Vector3(1.96,4.7,-.4),1,Color("7c86ac"),.12,.7))   # smoke from the chimney beside them
	var fl:=MeshInstance3D.new();var fb:=BoxMesh.new();fb.size=Vector3(.42,.03,.38);fl.mesh=fb;var fm:=StandardMaterial3D.new();fm.shading_mode=BaseMaterial3D.SHADING_MODE_UNSHADED;fm.albedo_color=Color("0c0a12");fl.material_override=fm;fl.cast_shadow=GeometryInstance3D.SHADOW_CASTING_SETTING_OFF;W.add_child(fl);fl.position=H+Vector3(1.96,5.05,.15);q.temp.append(fl)
	await q.wait(.4);await q.fade_in(1.2);await q.wait(.6);r.yaw=.5
	await q.say(["|You can still hear the singing from the square. Up here there is only the wind and the night sky."])
	await q.say(["remy|My mother taught me to count the stars when I couldn't sleep. I still do it every night, so I know how many there should be.","remy|There were two hundred and seven. Since you broke that seal, there are two hundred and six."]);var k=await q.ask(["remy|One seal, and one star. I don't understand it, and it scares me a little."],["Stars fall sometimes.","Then I'll find out why."]);await q.say(["remy|When a star falls, you can see it fall. This one just went out, like a lamp." if k==0 else "remy|I hoped you would say that. I was also a little afraid you would."])
	await q.say(["remy|The Regent has more of these seals in the north. Other villages need their magic back just as much as we did. So I won't ask you to stay.","remy|But promise me two things, {name}. Keep an eye on the sky. And come home again."]);await q.ask([],["I promise.","I'll try."]);await q.say(["remy|Good. That's all I wanted to hear. Now sit with me for a while, and we'll count them together.","remy|One. Two. Three."]);await q.fade_out(1.2)
	lk[0]=false;P.rig.seat=0.;if so:so.on=true
	P.locked=false;q.scene_off();q.scene_on();P.position.y=0.;P.warp(W.slide(foot+Vector3(0,0,1.1),Vector2(.01,0),.4));G.stage.view_to=v0;G.stage.view=v0;G.stage._scale();q.temp.erase(sky);sky.queue_free();q.bye(r);await q.fade_in(.8);q.scene_off();G.ui.toast("The way to Greyfog Ridge is open now, through the sealed gate on the North Road.")
## the night sky behind the roof: a picture that stands behind the ridge and hides the land there
func _stars(at:Vector3)->MeshInstance3D:
	var m:=MeshInstance3D.new();var b:=QuadMesh.new();b.size=Vector2(32,18);m.mesh=b;var mt:=ShaderMaterial.new();mt.shader=load("res://shaders/stars.gdshader");var im:=Image.new();im.load_webp_from_buffer(FileAccess.get_file_as_bytes("res://art/maps/starsky.webp"));mt.set_shader_parameter("tex",ImageTexture.create_from_image(im));m.material_override=mt;m.cast_shadow=GeometryInstance3D.SHADOW_CASTING_SETTING_OFF
	var c:Basis=G.stage.cam.global_transform.basis;G.stage.vp.add_child(m);m.global_transform=Transform3D(c,at-c.z*1.6+c.y*(9.-1.3));return m