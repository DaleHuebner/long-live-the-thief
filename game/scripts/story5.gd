extends Tale
## The Sunhold
const LOW:=Color(.72,.66,.86)
func quests(quest)->Array:
	q=quest
	return [
	{"id":"h1","title":"The Day the Lamps Went Out","area":5,"first":true,"why":"The Queen's soldiers are stealing the light out of the lamps of Afterglow. Stop them before the last one goes dark.","steps":[
		{"map":"afterglow","text":"Break the jars before the last lamp goes dark.","fn":lamps,"empty":true,"quiet":true,"at":"west","tint":LOW,"way":"Take the road east out of the Ghostwood, toward the great light.","stay":"The soldiers are still taking the lamps. You can't leave now."}]},
	{"id":"h2","title":"The Last Page","area":5,"give":{"m5":30,"c5":20},"steps":[{"map":"in_library","text":"Break into the Queen's library and find the page she cut out of the Regent's journal.","fn":library,"at":"in","quiet":true}]},
	{"id":"s11","title":"The Queen's Question","area":5,"scene":true,"steps":[{"map":"in_library","text":"The Queen herself is standing between you and the door.","fn":queen,"quiet":true}]},
	{"id":"h3","title":"First Vault: The Drake Yard","area":5,"give":{"h5":30},"steps":[{"map":"drake_yard","text":"Carry the jar with the stolen light across the yard.","fn":yard,"at":"start","quiet":true}]},
	{"id":"h4","title":"Second Vault: The Sleeping Garden","area":5,"give":{"w5":30},"steps":[{"map":"garden","text":"Take the jars from the Titan's roots without waking it up.","fn":garden,"at":"start","quiet":true}]},
	{"id":"h5","title":"Out on Bright Wings","area":5,"pts":150,"give":{"h5":20},"steps":[{"map":"in_tower","text":"Break Remy and the other healers out of the tower.","fn":wings,"at":"in","quiet":true}]},
	{"id":"s12","title":"Wren","area":5,"scene":true,"steps":[{"map":"afterglow","text":"Corvin Vale came to the town gate alone, and he isn't wearing his hat.","fn":wren,"at":"plaza","fresh":true}]},
	{"id":"h6","title":"Sunspear's Mirrors","area":5,"steps":[{"map":"towers","text":"Turn the mirrors so that the light opens the big door. Then climb up to Sunspear.","fn":mirrors,"at":"start"}]},
	{"id":"h7","title":"The Emberweaver's Wall","area":5,"steps":[{"map":"light_wall","text":"Cut the three threads that hold up the Wall of Light.","fn":wall,"at":"start","quiet":true}]},
	{"id":"h8","title":"The Queen's Giant","area":5,"pts":300,"steps":[{"map":"d5","text":"Go into the Queen's last vault, where she keeps all the stolen magic.","fn":giant,"way":"Take both halves of the key to the sealed gate behind the Wall of Light."}]},
	{"id":"s13","title":"The Crown on the Floor","area":5,"scene":true,"steps":[{"map":"d5","text":"Queen Maren is sitting on the steps of her palace, and she has no guards.","fn":crown,"quiet":true}]},
	]
func talk()->Dictionary:
	return {
	"phil":[["","We always leave a lamp on when somebody goes away. That way, they know that somebody is waiting for them."],["h1","I'm Phil Ament, and I fix lamps. My father was called Phil, and so was his father. We've been doing this for a long time.","You can see the Wall of Light from everywhere in town. It's so bright that you could read by it. But we're on the wrong side of it."],["b5_done","The wall is down, and I can see the whole sky again! I just wish there were more stars in it."]],
	"dawn":[["h1","My name is Dawn, and I work the night shift. Yes, everybody laughs about that."],["h5","A phoenix flew right over my roof, with people on its back! I found one of its feathers, and it's still warm."]],
	"cole":[["h1","The Queen promised to open the gate for us if things ever got bad. When they did, we knocked and knocked. Nobody came."]],
	"ray":[["h1","I sell oil for lamps. There aren't many lamps left to fill, so right now I mostly carry an empty can around."]],
	"ember":[["h1","I used to clean in the Queen's vaults. There are drakes in the yard, a sleeping Titan in the garden, and the healers' tower behind that.","Watch out for anything up there with burning feathers. When it falls, it gets up again. So don't turn your back on it."]],
	"vesper":[["h2","You broke into the Queen's own library, and you only took one page? I hope it was a good one!"],["s13","The Queen walked through our gate this morning. She wasn't wearing her crown, and she carried a bucket of water. She wants to help."]],
	"aria":[["h1","I once sang for the Queen in the great hall. It was beautiful, and it was empty. I think she's very lonely up there."]],
	"wren":[["s12","I'm Wren. Hold still, please. This cut is from a sword, and that one is from a thorn bush. You should really take a break sometime.","My brother Corvin still writes me letters, even though we live in the same town now. He says he can't stop."]],
	"w5a":[["","We all sleep with our boots on, in case the soldiers come back. You get used to it. But nobody should have to."]],"w5b":[["","From my window, I can count eleven of their towers. Every one of them is full of light, and we sit here with candles."]],"w5c":[["","I was born outside the wall, and my brother was born inside. So he may live in the city, and I may not. That's all it takes."]],
	}
# ---------------------------------------------------------------- The Day the Lamps Went Out
func lamps()->void:
	var W=G.world;var P:=G.player;G.S.flags["drained"]=true;q.scene_on();q.cam(P.position+Vector3(4,0,-2));await q.wait(.8)
	await q.say(["|Behind the last trees stands a wall of light, as high as the sky. The Sunhold lies behind it, the golden city of Queen Maren.","|On this side of the wall, there's only a small town in the mud. It's called Afterglow. While you're looking at it, a lamp goes out.","dawn|Help us! The Queen's soldiers are taking the light out of our lamps and putting it into jars! They say that the city needs it more than we do!"]);q.scene_off()
	var J:=[];var total:=12;var lit:=total;var left:=[10.];var E:=[];var LS:=[]
	for p in W.props:if is_instance_valid(p) and str(p.get_meta("n"))=="lamp5":LS.append(p)
	for i in 4:
		var at:=walkable("j%d"%(i+1));var j=q.prop("jarbig",at,0.,1.1,true);var gl=W.glow(at.x,at.z,2.,Color("ffd84a"));var s=q.fight([["aether-sentinel",at+Vector3(3,0,-1.6)]],{"awake":false});E.append_array(s);J.append([at,"Smash the jar",func():
			G.audio.play("break");G.stage.shake=.1;G.fx.puff(at,20,Color("fff0b0"));for k in 12:G.fx.rise(at,4,Color("ffd84a"),1.,3.)
			W.drop_prop(j);gl.queue_free();lit=mini(total,lit+3) if false else lit;q.set_meta("lit",3)])
	q.meter_c=Color("ffd84a");q.obj("Smash the four jars before the last lamp goes dark.");q.set_meta("on",true)
	var ev=q.every(func(_d):
		if G.busy or not q.has_meta("on"):return
		if q.has_meta("lit"):LS.shuffle();q.set_meta("n",mini(12,int(q.get_meta("n",12))+2));q.remove_meta("lit");G.ui.toast("Two lamps are burning again!")
		left[0]-=q.dt()
		if left[0]<=0.:left[0]=11.;q.set_meta("n",int(q.get_meta("n",12))-1);G.audio.play("shut",-10.);if int(q.get_meta("n"))<=0:q.remove_meta("on");q.again("The last lamp went out, and the whole street is dark. Try again.")
		q.meter=float(q.get_meta("n",12))/12.)
	q.set_meta("n",12);await q.each(J,"Jars",2.3);q.remove_meta("on");q.evs.erase(ev);q.meter=-1.;E=E.filter(func(e):return is_instance_valid(e) and e.alive());q.obj("Drive the Aether Sentinels out of town.");await q.beat(E);await q.wait(.6);q.remove_meta("n")
	q.scene_on();var c0=W.spot("plaza");var ph=q.npc("glassmaker","phil",walkable(c0+Vector3(1.8,0,1.2)),0.);var da=q.npc("folk","dawn",walkable(c0+Vector3(3.4,0,.2)),0.);da.talk=0.;q.cam(c0);await q.you_to(walkable(c0+Vector3(-.4,0,2.6)),ph);var t0=q.tint
	for k in 40:q.tint=t0.lerp(Color.WHITE,k/39.);await q.wait(.02)
	await q.say(["phil|Thank you! I'm Phil Ament, I fix the lamps here. I made those jars, too. The palace ordered hundreds of them, and I never asked what for.","phil|Wait, I know your face from the posters. You're the thief from Starbrook, aren't you? Oh no. Then nobody has told you yet.","you|Told me what?","phil|They went to Starbrook first, a week ago. They went from door to door with their jars. There's not a single lamp burning there now.","phil|And they took the healers away. One of them had a green scarf, and she shouted at the soldiers the whole time. I'm sorry."]);G.S.flags["remy_taken"]=true;await q.wait(.5)
	await q.say(["|That's Remy. They took Remy. And you still have the Queen's pardon in your pocket.","|All the magic of the land is behind that wall now, and so is Remy. The thing under the ground is waking up, and you need both of them.","|The Queen calls you a thief. Fine. Then you'll steal it all back."]);q.town(5);G.ui.banner("Afterglow is your ally","The people here now gather Aetherium and Glowbark for you.");await q.wait(2.6);q.scene_off()
# ---------------------------------------------------------------- The Last Page
func library()->void:
	var W=G.world;var P:=G.player;var c:Vector3=W.spot("rings");var X:=[-3.3,0.,3.3];var STEP:=3.7;q.scene_on();q.cam(c+Vector3(0,0,-4.));await q.wait(.7)
	await q.say(["|This is the entrance hall of the Queen's library. Rings of fire are burning on the floor, three in every row.","|In each row, one of the three is only light, and you can walk through it. When the guards change, it shines blue for a moment. Watch closely."]);q.scene_off()
	var way:=[randi()%3]
	for i in 4:way.append(clampi(way[-1]+[-1,0,1,-1,1].pick_random(),0,2))
	var H:=[];var at:=func(i:int,k:int)->Vector3:return Vector3(c.x+X[k],0,c.z-i*STEP)
	var fire:=func(i:int,k:int,blue:bool)->void:   # real flames: orange ones burn, blue ones are safe
		if H.size()>i and H[i][k]:H[i][k].cancel()
		H[i][k]=Haz.new({"k":"circ","rad":1.12,"w":.02,"stay":9999.,"dps":0.,"pos":at.call(i,k),"info":{},"col":"58b8ff" if blue else "ff6a20","spark":"a8dcff" if blue else "ffb060","look":["flame","58b8ff" if blue else "ff7a28"]})
	for i in 5:H.append([null,null,null]);for k in 3:fire.call(i,k,false)
	var show:=func(from:int)->void:
		G.no_exit=true;P.locked=true;q.obj("Watch which rings turn blue.")
		for i in range(from,5):
			fire.call(i,way[i],true);G.fx.rise(at.call(i,way[i]),16,Color("a8dcff"),.7,2.4);G.audio.play("tick",0.,.9+i*.12);await q.wait(.85);fire.call(i,way[i],false);await q.wait(.1)
		P.locked=false;G.no_exit=false;q.obj("Cross the rings, and only step where it was blue.")
	q.cam(c+Vector3(0,0,-6.));await show.call(0);G.cam_to=Vector3.INF;var rw:=0;var bad:=0;var tch:=0.
	q.set_meta("rw",0);q.set_meta("bot",func(P2,I,_b)->bool:
		var r_:int=q.get_meta("rw");var goal:Vector3=at.call(r_,way[r_]) if r_<5 else W.spot("libin")
		if r_<5 and absf(goal.x-P2.position.x)>.35:goal.z+=STEP*.5   # sideways on the free stones first
		var d:Vector3=goal-P2.position;d.y=0;I.fake_move=Vector2(d.x,d.z).normalized();return true)
	var ask_:={"pos":c+Vector3(0,0,2.),"label":"Look at the rings again","r":2.2,"h":1.6,"cb":func():q.set_meta("again",true)};G.things.append(ask_);q.things_.append(ask_)
	while rw<5:
		var dt=q.dt();q.mk=null;q.note="Rows: %d of 5"%rw;q.set_meta("rw",rw);var pz:=P.position.z;var burn:=false;ask_.pos=Vector3(c.x,0,c.z-rw*STEP+STEP*.5+.2)
		if q.has_meta("again"):q.remove_meta("again");await show.call(rw);continue
		for k in 3:
			if P.position.distance_to(at.call(rw,k))<.85 and k!=way[rw]:burn=true
		var line:float=c.z-rw*STEP
		if pz<line+.35 and absf(P.position.x-(c.x+X[way[rw]]))<1.35:   # through the right one
			fire.call(rw,way[rw],true);rw+=1;bad=0;G.audio.play("tick",0.,1.+rw*.1);G.fx.rise(P.position,14,Color("a8dcff"),.6,2.)
			if rw==5:break
			continue
		if pz<line-.7:burn=true;tch=1.   # past the row somewhere else
		tch=tch+dt if burn else 0.
		if burn and randf()<dt*20.:G.fx.spark(P.position+Vector3(0,.4,0),2,Color("ff8a30"),2.)
		if tch>.2:
			tch=0.;bad+=1;G.audio.play("boom",-6.);G.fx.spark(P.position+Vector3(0,.4,0),26,Color("ff8a30"),5.);G.stage.shake=.12;P.hp=maxf(1.,P.hp-P.maxhp*.08);G.ui.num(P,"-%d"%int(P.maxhp*.08),Color("ff8070"))
			await q.fade_out(.2);P.warp(Vector3(c.x+X[way[rw-1]] if rw>0 else c.x,0,line+STEP*.55));await q.fade_in(.2);G.ui.toast("That was the wrong ring. You're back at the last safe row.")
			if bad>=2:await show.call(rw);G.fx.rise(at.call(rw,way[rw]),30,Color("a8dcff"),.7,2.6)
		await q.f()
	q.remove_meta("bot");q.note="";G.things.erase(ask_);q.things_.erase(ask_)
	for r in H:for h in r:if h:h.cancel()
	G.audio.play("shut",-6.);G.ui.toast("The fire goes out behind you.")
	q.obj("Find the missing page. It must be on the big table.","page");await q.near("page",7.);G.ui.toast("There are ten thousand books in here, and every one of them is in its place. Only one is lying open on the table.");await q.use("page","Take the page",2.2);q.scene_on();P.face(W.spot("table")-P.position);P.rig.play("free_reach",1.2);G.audio.play("find");await q.wait(.9)
	await q.say(["|This is the page that was cut out of the journal. It's the Regent's small, neat handwriting.","|\"The thing under the land can be locked up again. But that takes all the magic there is, from everywhere, down to the last lamp.\"","|\"And it takes one more thing, which is the hardest of all. It takes\"","|The rest of the page is burned.","|So the Queen had this page the whole time. She knew what the Regent was holding down, and she still sent you to stop him."]);q.scene_off()
func queen()->void:
	var W=G.world;var P:=G.player;var at:=walkable(W.spot("libin")+Vector3(0,0,3.2));var m=q.npc("maren","maren",at,PI);q.obj("Queen Maren is standing in the doorway. She's alone.",m);await q.near(m,4.2);q.scene_on();await q.you_to(walkable(at+Vector3(-1.4,0,-2.4)),m);q.cam(at);await q.wait(.4)
	await q.say(["maren|People told me that you're very quiet on your feet. Now I can see it for myself. Good evening, thief.","maren|I'm Maren, the Queen. You can keep that page. I've read it so often that I know it by heart.","you|You knew what he was holding down. Why did you send me to stop him?","maren|Because he was dying, thief. He would have dropped it one day, this winter or the next. I wanted to be ready when it happened.","maren|So I'm collecting all the light I can get. It's enough to protect one city behind a wall. I did the math a hundred times. It's never enough for two.","maren|I had to choose, and I chose mine. So tell me, because I really want to know. Which city would you have saved?"]);var k=await q.ask([],["Starbrook.","I wouldn't have chosen. I would have asked for help.","(Say nothing.)"])
	await q.say([["maren|Of course. Everybody would save their own. You see? You're not so different from me.","maren|I was too proud for that. And then I was too afraid. If I had told people the truth, they would all have come to my gate.","maren|You don't know, either. I couldn't answer it for a whole year. Then I built the wall."][k],"maren|I'm sorry about your friends in Starbrook. I truly am. But I can't let you leave with what you know. Guards!"]);G.audio.play("notice");await q.fade_npc(m);q.scene_off();var E=q.fight([["aether-sentinel",at+Vector3(-3,0,6)],["aether-sentinel",at+Vector3(3,0,6)],["ember-oracle",at+Vector3(0,0,10)]]);q.obj("Fight your way out of the library.");await q.beat(E);G.S.flags["maren_ans"]=k
# ---------------------------------------------------------------- First Vault: The Drake Yard
func yard()->void:
	var W=G.world;var P:=G.player;var ta:Vector3=W.spot("t_a");var tb:Vector3=W.spot("t_b");var ja=W.find("jartable",ta.x,ta.z,4.);var jb=W.find("jartable",tb.x,tb.z,4.);var pa:Vector3=ja.position if ja else ta;var pb:Vector3=jb.position if jb else tb
	var D:=[];var M:=[];var V:=[];var on:=[true];var HT:=.95
	for i in 3:
		var s=W.spot("dk%d"%(i+1));var n=q.npc("sunscale-drake","dk%d"%i,walkable(s+Vector3(0,0,-8.5)),0.);n.face_you=false;D.append(n)
		for u in[-1.,1.]:M.append(n);V.append(Vector3(u*3.7,0,8.6).normalized())
	var jar=q.prop("jarbig",pa,0.,.8,false);jar.position.y=HT;jar.set_meta("h",.7);q.scene_on();q.cam(ta+Vector3(5,0,2));await q.say(["|This is the first of the Queen's vaults. The stolen light is in the jar on this table. You have to take it to the other table, on the far side of the yard.","|Three Sunscale Drakes are in the way, and they breathe walls of fire. Watch the burning line on the ground. When it reaches the end, the fire goes up."]);q.scene_off()
	# safe places between the walls of fire
	var S_:=[Vector3(ta.x,0,ta.z+1.2)];var sx:Array=[W.spot("dk1").x,(W.spot("dk1").x+W.spot("dk2").x)*.5,W.spot("dk2").x,(W.spot("dk2").x+W.spot("dk3").x)*.5,W.spot("dk3").x,W.spot("dk3").x+9.]
	for x in sx:var z:float=lerpf(ta.z,tb.z,(x-ta.x)/(tb.x-ta.x));var p:=walkable(Vector3(x,0,z if absf(x-W.spot("dk2").x)>1. else W.spot("dk2").z));S_.append(p);var tl=q.prop("sunfloor",p,0.,.14,false);tl.position.y=.015
	var PER:=5.4;var FU:=1.4;var UP:=1.3;var T:=[]   # one round: the line burns 1.4 s, the wall stands 1.3 s, and the two of a drake take turns
	for i in 6:T.append(fposmod(-(i/2)*.9-(i%2)*2.7,PER))
	var lx:=func(i:int,z:float)->float:var v:Vector3=V[i];return M[i].position.x+v.x/v.z*(z-M[i].position.z)
	var ev=q.every(func(dt):
		if G.busy or not on[0]:return
		for i in 6:
			var t0:float=T[i];T[i]=fposmod(t0+dt,PER);var mouth:Vector3=M[i].position+V[i]*1.3
			if T[i]<t0:
				M[i].yaw=atan2(V[i].x,V[i].z);strikes(M[i],"shoot");G.audio.play("tick",-10.,.7+.1*(i/2))
				Haz.new({"k":"line","w":FU,"len":24.,"wid":1.5,"stay":UP,"dps":0.,"tall":true,"pos":mouth,"dir":V[i],"info":{"d":DB.at(DB.ND,maxi(1,G.lv())),"c":"magic","m":1.1,"src":null},"sound":"boom","col":"ff6a20","spark":"ffb060","look":["flame","ff8a28"]})
			if T[i]<FU:
				var e:Vector3=mouth+V[i]*24.*T[i]/FU
				if W.raw(e.x,e.z)<.2:G.fx.spark(e+Vector3(0,.25,0),3,Color("ffd070"),2.4,.4)
			elif T[i]<FU+UP and P.carry==jar and absf(P.position.x-lx.call(i,P.position.z))*V[i].z<.95 and P.position.z>mouth.z:P.carry=null)
	q.set_meta("bot",func(P2,I,b)->bool:
		if P2.carry!=jar:return false
		var v:=3.4*G.walk_x();var gx:=1.
		for i in 6:
			var d:float=lx.call(i,P2.position.z)-P2.position.x
			if d>-1.1 and d<4.:
				for k in 6:
					var tt:float=(d-1.4+k*.55)/v
					if tt<0.:continue
					var c:=fposmod(T[i]+tt,PER)
					if c>FU-.12 and c<FU+UP+.12:gx=0.
				if d<1.4 and gx==0.:gx=1.   # already in it: get out quickly
		if gx==0.:I.fake_move=Vector2.ZERO;return true
		b._go(P2,I);return true)
	q.obj("Carry the jar to the table on the far side.");var done:=[false];var last:=0
	var job:=func()->void:await carry(jar,Vector3(tb.x,0,tb.z),"Set the jar on the table","Pick up the jar");done[0]=true
	job.call()
	while not done[0]:
		if P.carry==jar:
			for k in S_.size():if k>last and P.position.x>S_[k].x-.6:last=k
		elif jar.position.distance_to(S_[last])>.6 and not (last==0 and jar.position.distance_to(pa)<1.2):
			await q.wait(.45)
			if P.carry!=jar and not done[0]:G.audio.play("roll",-4.);G.ui.toast("You dropped the jar! It rolled back to the last safe stone." if last>0 else "You dropped the jar! It rolled back to the table.");G.fx.puff(jar.position,12,Color("ffe9a0"));jar.position=S_[last];G.fx.puff(jar.position,12,Color("ffe9a0"))
		await q.f()
	on[0]=false;q.evs.erase(ev);q.remove_meta("bot");for h in G.fx.haz:h.cancel()
	jar.position=Vector3(pb.x,HT,pb.z);G.audio.play("equip");G.fx.rise(jar.position,24,Color("ffe9a0"),.5,1.6);G.audio.play("quest",-8.);await q.wait(.6);q.scene_on();await q.say(["|There's a small label on the jar, written in brown ink. All the other jars along the wall have one, too.","|They're the names of villages. Hopton. Nether Wick. Three Elms. This is where the light was taken from.","|The jar that you've just carried across the yard says STARBROOK."]);q.scene_off()
	var E:=[]
	for n in D:q.bye(n)
	E=q.fight([["sunscale-drake",walkable(tb+Vector3(-6,0,-1))],["sunscale-drake",walkable(tb+Vector3(-6,0,6))]]);q.obj("The drakes have seen you. Drive them off.");await q.beat(E);G.ui.toast("You take back the light of forty villages. It's bright, and it hums.");W.drop_prop(jar)
# ---------------------------------------------------------------- Second Vault: The Sleeping Garden
func garden()->void:
	var W=G.world;var P:=G.player;var ti:=walkable("titan",1.);var tn=q.npc("glowbark-titan","titan",ti,0.);tn.sit=true;tn.face_you=false;var had:Array=q.ck.get("jars",[]);q.scene_on();q.cam(ti);await q.wait(.8)
	if had.is_empty():await q.say(["|This is the second vault, and it's a garden. There's real grass here, and there are bees. Outside the wall, everything has turned gray.","|A huge Glowbark Titan is sleeping in the middle. It has wrapped its roots around the jars, like a child holding a doll.","|It wakes up every few seconds and listens. When its eye opens, stand still. The closer you are, the better it hears you."])
	q.scene_off();var noise:=[0.];var got:=[had.size()];var A:=[]
	for i in 4:
		if i in had:continue
		var at:=walkable("j%d"%(i+1));var j=q.prop("jarbig",at,0.,.8,false);var g=W.glow(at.x,at.z,1.5,Color("ffe070"));A.append([at,"Take the jar",func():W.drop_prop(j);g.queue_free();got[0]+=1;had.append(i);q.ck["jars"]=had;noise[0]=minf(.7,noise[0]+.05);G.audio.play("find",-8.);G.ui.toast(["It turns over in its sleep.","A branch creaks, and then another.","One of its eyes isn't quite shut.",""][clampi(got[0]-1,0,3)])])
	var snore:=[2.];var ear:=[5.];var over:=[-1.];var still:=[0.]   # counts down: sleeps, stirs for a second, listens for two
	var ev=q.every(func(_d):
		if G.busy or got[0]>=4:return
		var dt=q.dt();var moves_:bool=P.vel.length()>1. or P.dash_t>0.;var was:float=ear[0];ear[0]-=dt
		if ear[0]<=-1.9:ear[0]=5.-.5*got[0]
		var hears:bool=ear[0]<=-.35;var open:bool=ear[0]<=0.   # a moment to stop after the eye opens
		if was>1.1 and ear[0]<=1.1:G.audio.play("notice",-6.);G.ui.pop(tn,"!")
		if was>0. and open:G.audio.play("shut",-12.,.6)
		var near_:=clampf(1.2-P.position.distance_to(ti)/26.,.18,1.);var loud:=.62*near_*(2. if P.dash_t>0. else 1.)
		noise[0]=clampf(noise[0]+dt*(loud if hears and moves_ else -.14 if not moves_ else -.05),0.,1.);tn.gaze=clampf(wrapf(atan2(P.position.x-ti.x,P.position.z-ti.z)-tn.yaw,-PI,PI),-.8,.8) if open else 0.
		q.meter=noise[0];q.meter_c=Color("ff6a50") if open else Color("ffc850") if ear[0]<=1.1 else Color("7fd87f");q.meter_w=open and moves_;q.meter_eye=1. if open else .5 if ear[0]<=1.1 else 0.;q.meter_left=clampf((ear[0]+1.9)/1.9 if open else ear[0]/1.1 if ear[0]<=1.1 else (ear[0]-1.1)/3.9,0.,1.)
		q.note="It's listening. Hold still!" if open else "It's waking up. Get ready to stop." if ear[0]<=1.1 else "It's fast asleep. Go!";snore[0]-=dt
		if snore[0]<=0. and ear[0]>1.1:snore[0]=3.4;G.audio.play("snore",-10.,.7);G.fx.rise(ti+Vector3(0,2.4,0),6,Color("d8ffd0"),.6,1.4)
		if over[0]>=0.:   # it growls first, and you have a second to stand still
			over[0]+=dt;still[0]=0. if moves_ else still[0]+dt;q.note="It growls. Don't move!";q.meter=1.;q.meter_w=true
			if still[0]>.7:over[0]=-1.;noise[0]=.55;G.ui.toast("It shuts its eye again. That was close!")
			elif over[0]>1.9:over[0]=-1.;noise[0]=0.;q.again("The Titan has woken up! You keep the jars you already have.")
		elif noise[0]>=1.:over[0]=0.;still[0]=0.;G.audio.play("roar",-10.,.7);G.stage.shake=.08)
	q.set_meta("quietly",func()->bool:return ear[0]<=.35);q.obj("Take the four jars without waking the Titan.");await q.each(A,"Jars",2.);q.evs.erase(ev);q.remove_meta("quietly");q.meter=-1.;q.meter_eye=-1.;q.meter_w=false;q.note="";await q.wait(.4);q.scene_on();q.cam(ti);G.audio.play("roar");G.stage.shake=.2;tn.sit=false;await q.wait(.8)
	await q.say(["|The Titan is awake. It looks at the empty place between its roots, and then it looks at you."]);q.bye(tn);q.scene_off();var E=q.fight([["glowbark-titan",ti]]);q.obj("Fight the Glowbark Titan until it goes back to sleep.");await q.beat(E);q.scene_on();await q.say(["|The Titan lies back down in the tall grass. It sighs, and it's asleep again.","|You take a short rest under the last green trees in the land. There's a bench here, and on it stands a single cup.","|The Queen comes here, too. And she always comes alone."]);q.scene_off()
# ---------------------------------------------------------------- Out on Bright Wings
func wings()->void:
	var W=G.world;var P:=G.player;var cg:Vector3=W.spot("cage");var N:=[];var B:=W.spot("bird")
	for a in[["remy","remy",-.7,.7],["wren","wren",.7,.5],["folk","healer1",-1.3,-.5],["folk","healer2",1.2,-.7],["folk","healer3",-.3,-1.2],["folk","healer4",.3,-.1]]:var n=q.npc(a[0],a[1],cg+Vector3(a[2],0,a[3]),0.);n.face_you=true;N.append(n)
	var rem=N[0];var wr=N[1];q.scene_on();q.cam(cg+Vector3(0,0,2.));await q.wait(.7)
	await q.say(["|You're standing on top of the highest tower of the city. In the middle there's a golden cage, and it's full of people. You know one of the voices.","remy|...and I told that guard, I'll look at your elbow when you let these people go! I don't care how much it hurts!","remy|It's you! You came! Watch out, there's a phoenix behind you!"]);q.scene_off();var E=q.fight([["dawn-phoenix",B]]);q.obj("Beat the Dawn Phoenix. It gets up again after it falls.");await q.beat(E);await q.wait(.6)
	var d:=cg+Vector3(0,0,3.4);q.obj("Open the cage.",d);await q.use(d,"Pick the lock",2.4);q.scene_on();P.face(cg-P.position);P.rig.want_kneel=true
	for i in 3:P.rig.play("free_reach",.7);G.audio.play("tick",-2.,.8+.15*i);G.fx.spark(P.position+Vector3(0,.8,-.6),4,Color("ffe0a0"),2.,.3);await q.wait(.5)
	P.rig.want_kneel=false;G.audio.play("key");await q.wait(.3);W.swing("cage","open",1.2);await q.wait(.9);q.cam(Vector3(0,0,1.6));await q.you_to(Vector3(-2.2,0,3.4),cg);rem.face_you=false
	var to:=[Vector3(.2,0,2.7),Vector3(2.4,0,1.9),Vector3(4.2,0,.4),Vector3(5.2,0,2.2),Vector3(3.9,0,3.4),Vector3(6.2,0,.8)]
	for i in[0,1,5,3,4,2]:N[i].walk([Vector3(.0,0,-2.5),Vector3(.0,0,-1.),to[i]],3.);await q.wait(.45)
	while not rem.path.is_empty():await q.f()
	for n in N:n.face_you=true
	P.face(rem.position-P.position);await q.say(["remy|I knew you would come! I told everyone in here, every single day. I think they were getting tired of it.","remy|I counted the stars every night, so that I could tell you.","remy|There are only eleven left."]);var tt:bool=bool(G.S.flags.get("told_truth",true))
	await q.say(["remy|You told me the truth back at the gate, about the thing under the ground. I was scared, but I was glad that I knew. It helped me in here." if tt else "remy|You told me it was over, back at the gate. But he was holding something down, wasn't he? I could see that something was wrong.","remy|I'm not angry with you." if tt else "remy|But I had to find it out from the guards. Next time, please tell me yourself, even if it's bad.","wren|I'm sorry to interrupt you two. I'm Wren. There are about forty guards on the stairs, and they're coming up."])
	if not tt:await q.ask([],["I won't lie to you again."])
	var bird=q.npc("dawn-phoenix","bird",B,PI*.5);bird.face_you=false;G.fx.rise(bird.position,50,Color("ffb040"),1.,3.);G.audio.play("element");q.cam(B+Vector3(1.5,0,.5));await q.say(["|The ashes on the floor begin to move. The Dawn Phoenix climbs out of them, small and bright.","|It looks at the open cage. It was a prisoner here, too. Then it lowers one wing to the floor, so that you can climb up."])
	bird.sit=true;for n in N:n.face_you=false;n.walk([B+Vector3(2.,0,.4)],3.)
	P.auto=B+Vector3(1.7,0,1.2);P.auto_on=true;await q.wait(1.5);await q.fade_out(.6);P.auto_on=false;await _fly();G.S.flags["remy_back"]=true;for n in N+[bird]:q.bye(n)
	q.scene_off();G.ui.toast("The phoenix brings Remy home to Starbrook, and then it takes you to Afterglow. Starbrook gathers at full speed again.")
func _fly()->void:   ## a ride over the clouds
	var P:=G.player;var W=G.world;var o:=Vector3(0,0,-190.);var node:=Node3D.new();G.stage.vp.add_child(node);q.temp.append(node);var sky=G.stage.sky_mat.get_shader_parameter("sky");G.stage.sky_mat.set_shader_parameter("sky",0.);W.visible=false;var b=q.npc("dawn-phoenix","fly",o,PI/2);b.face_you=false;b.rig.scale*=.9;P.visible=false;var C:=[]
	for i in 26:var m=W.glow(randf_range(-16,16),o.z+randf_range(-9,9),randf_range(1.2,3.6),Color("fff0d8") if i%3 else Color("ffc890"),-.6,.5);m.scale=Vector3(1.8,1,.6);m.reparent(node);C.append(m)
	var vc=G.stage.sky_mat.get_shader_parameter("void_c");G.stage.sky_mat.set_shader_parameter("void_c",Color("e8a878"));G.stage.focus=o;q.cam(o+Vector3(0,2.2,0),20.);await q.fade_in(.8);var t:=0.;var lines:=["|So six healers and one thief fly out of the Queen's tower on the back of a phoenix.","remy|I can see Starbrook! I can see my own roof! Nobody has fixed that hole while I was gone!","wren|It's all so big. I was in that tower for nine years. I had forgotten how much of everything there is."];var talking:=[false];var li:=[0]
	var speak:=func()->void:
		talking[0]=true;await q.say(lines);talking[0]=false;li[0]=1
	speak.call()
	while (li[0]==0 or t<4.) and t<60.:
		var dt=q.dt();t+=dt;b.position=o+Vector3(sin(t*.7)*.8,1.1+sin(t*1.7)*.25,cos(t*.9)*.3);b.yaw=PI/2;b.rig.vel=Vector3(3,0,0);if q.luck(.7):G.fx.rise(b.position+Vector3(-1.2,0,0),1,Color("ffb040"),.5,-.4)
		for m in C:
			m.position.x-=dt*(5.+m.scale.x);if m.position.x<-17.:m.position.x=17.;m.position.z=o.z+randf_range(-9,9)
		await q.f()
	await q.fade_out(.6);W.visible=true;G.stage.sky_mat.set_shader_parameter("sky",sky);G.stage.sky_mat.set_shader_parameter("void_c",vc)
	P.visible=true;q.bye(b);q.temp.erase(node);node.queue_free()
func wren()->void:
	var W=G.world;var P:=G.player;var c0=W.spot("plaza");var wr=q.npc("wren","wren",walkable(c0+Vector3(1.6,0,.6)),0.);var c=q.npc("corvin","corvin",walkable(c0+Vector3(-7,0,2.6)),PI/2);c.face_you=false;q.obj("Corvin Vale is standing at the town gate.",wr);await q.near(wr,5.);q.scene_on();await q.you_to(walkable(c0+Vector3(3.,0,2.4)),wr);q.cam(c0+Vector3(0,0,1.));c.walk([walkable(c0+Vector3(-1.4,0,1.4))],1.6);await q.wait(2.8)
	await q.say(["corvin|Thief. The Queen has ordered me to catch you again. I came to tell you that I'm not going to do it, and I wanted to...","|He stops in the middle of the sentence. He's looking at somebody behind you.","wren|Corvin?","corvin|Wren. You've cut your hair.","wren|Nine years ago."]);await q.wait(.5)
	await q.say(["corvin|They had me guard a door in that tower. The whole last year, every night from sunset to sunrise.","corvin|I asked who was behind it, and they told me that it wasn't my business. Sometimes I said good night to the door. It seemed polite.","wren|That was you? I always said good night back. I thought it was just some friendly guard.","|She laughs, and then she cries, and he doesn't know what to do with his hands.","|He sits down on the edge of the fountain. He takes off his Collector's gloves and folds them. He won't put them on again.","corvin|I believed everything she told me, for nine years. There's one last vault under the palace, thief. I have the key, and I want to help you."]);q.scene_off();G.S.flags["wren_free"]=true
# ---------------------------------------------------------------- Sunspear's Mirrors
func ray(a:Vector3,b:Vector3,c:=Color(1.,.92,.55,.55))->MeshInstance3D:
	var m:=MeshInstance3D.new();var x:=BoxMesh.new();var l:=a.distance_to(b);x.size=Vector3(.22,.05,l);m.mesh=x;var mt:=StandardMaterial3D.new();mt.shading_mode=BaseMaterial3D.SHADING_MODE_UNSHADED;mt.transparency=BaseMaterial3D.TRANSPARENCY_ALPHA;mt.albedo_color=c;m.material_override=mt;m.cast_shadow=GeometryInstance3D.SHADOW_CASTING_SETTING_OFF;G.stage.vp.add_child(m);m.position=(a+b)*.5+Vector3(0,1.1,0);m.rotation.y=atan2(b.x-a.x,b.z-a.z);q.temp.append(m);return m
func mirrors()->void:
	var W=G.world;var P:=G.player;var bs=W.spot("boss")
	if not q.passed("mir"):
		var M:=[];var pos_:=[]
		for i in 3:var s=W.spot("m%d"%(i+1));var m=W.find("mirror",s.x,s.z,9.);var mp:Vector3=m.position if m else walkable(s);if m==null:m=q.prop("mirror",mp,0.,1.,true)
		for i in 3:var s=W.spot("m%d"%(i+1));var m=W.find("mirror",s.x,s.z,9.);M.append(m);pos_.append(m.position)
		var src:Vector3=pos_[0]+Vector3(5,0,14);var want:=[];var turn:=[1,3,2];var L:=[ray(src,pos_[0])];var T:=[3.]
		for i in 3:
			var to:Vector3=pos_[i+1] if i<2 else bs;want.append(atan2(to.x-pos_[i].x,to.z-pos_[i].z));M[i].rotation.y=want[i]+turn[i]*PI/4.
		q.obj("Turn the first mirror until the light hits the next one.");await q.say(["|Three mirrors hang on these walls, and a strong beam of light shines on the first. High above you, Sunspear leans on its spear and watches.","|Sunspear guards one half of the key. The big door up to it is locked with light, so you need light to open it."])
		var ev=q.every(func(_d):
			if G.busy:return
			T[0]-=q.dt()
			if T[0]<=0.:T[0]=3.6;var d=(P.position-bs);d.y=0;d=d.normalized();var a=P.position-d*9.;Haz.new({"k":"line","w":1.3,"len":15.,"wid":1.6,"pos":Vector3(a.x,0,a.z),"dir":d,"info":{"d":DB.at(DB.ND,maxi(1,G.lv())),"c":"ranged","m":1.1,"src":null},"sound":"beam","col":"ffd23e","look":["light","ffd860"]}))
		for i in 3:
			q.note="Mirrors: %d of 3"%i;q.mk=pos_[i];var stray:MeshInstance3D=null
			while turn[i]%8!=0:
				var yaw:float=want[i]+turn[i]*PI/4.
				if is_instance_valid(stray):q.temp.erase(stray);stray.queue_free()
				stray=ray(pos_[i],pos_[i]+Vector3(sin(yaw),0,cos(yaw))*7.,Color(1.,.7,.35,.35));var hit:=[false];var th:={"pos":pos_[i]+Vector3(0,0,.4),"label":"Turn the mirror","r":2.6,"h":2.2,"cb":func():hit[0]=true};G.things.append(th);q.things_.append(th)
				while not hit[0]:await q.f()
				G.things.erase(th);q.things_.erase(th);turn[i]=(turn[i]+7)%8;G.audio.play("roll",-10.,1.6);var y1:float=want[i]+turn[i]*PI/4.;for k in 8:M[i].rotation.y=lerp_angle(M[i].rotation.y,y1,.4);await q.f()
				M[i].rotation.y=y1
			if is_instance_valid(stray):q.temp.erase(stray);stray.queue_free()
			L.append(ray(pos_[i],pos_[i+1] if i<2 else bs));G.audio.play("element",-4.);G.fx.rise(pos_[i],24,Color("ffe9a0"),.8,2.6);G.ui.toast(["The light jumps to the second mirror.","The light jumps to the third mirror.","The light hits the big door, and the door swings open."][i])
		q.evs.erase(ev);q.note="";q.mark_here("mir","m3")
	q.obj("Climb to Sunspear.","boss");await q.boss("sunspear","boss",{"stay":"sunspear_","r":9.,"say":["|You're at the top of the highest tower. Sunspear stands in front of you, and its armor is as bright as the sun.","|It salutes you, like a knight before a duel. Then it raises its shield, and the shield begins to glow.","|There are stone pillars up here. When the shield shines at you, hide behind one of them."],"at_half":"The beam turns faster. Keep a pillar between you and the light!"});q.won("m5a");q.scene_on();await q.say(["|Sunspear lays down its spear. From up here, you can see the whole golden city, and the Wall of Light all around it.","|Right behind the wall, you can see the roofs of Afterglow. The wall stops at their front doors. Somebody planned it that way.","|You think of all the jars down there, and of the names on the labels."]);await q.key_drop(5,"l",q.fell,"Pick up the half of the key that Sunspear left for you.");await q.wait(1.8)
# ---------------------------------------------------------------- The Emberweaver's Wall
func wall()->void:
	var W=G.world;var P:=G.player
	if not q.passed("cut"):
		q.mk=W.spot("start");await q.near("start",9.);await q.say(["|From close up, you can see that the Wall of Light is woven, like cloth. Somebody makes it out of burning thread, day and night.","|Three threads hold it up. When you cut one, a ring of fire will close in around you. So stay close to the thread."])
		for i in 3:
			var at:=walkable("t%d"%(i+1));var gl=W.glow(at.x,at.z,1.4,Color("ffb040"));var up:=ray(at,at+Vector3(.01,0,-9.));q.note="Threads: %d of 3"%i;q.obj("Find a thread of the wall.",at);await q.use(at,"Cut the thread",2.2);var p:=0.;var rad:=9.;var h:=Haz.new({"k":"out","w":99.,"rad":9.,"pos":at,"info":{},"col":"ff6a20","look":["flame","ff7a28"],"hold":true});var E:=[G.spawn("ember-oracle",walkable(at+Vector3(5.,0,3.)),{"awake":true})];var burn:=0.;E[0].home=at;q.obj("Stay close to the thread until it breaks. The ring of fire is closing in!",at);q.set_meta("bot",func(P2,I,b)->bool:
				if b.danger(P2.position)!=null and b.danger(P2.position)!=h:return false
				if P2.position.distance_to(at)>1.8:b._go(P2,I);return true
				b._fight(P2,I);I.fake_move=Vector2.ZERO;return true)
			while p<1.:
				var dt=q.dt();var d:=P.position.distance_to(at)
				if d<3.1:p+=dt/7.;if q.luck(.3):G.fx.spark(at+Vector3(0,1.2,0),3,Color("ffc060"),3.)
				rad=maxf(2.9,rad-dt*.85);h.o.rad=rad;for m in h.meshes:Fx.setp(m,"a",Vector4(rad,0,0,0));Fx.setp(m,"p",.55)
				burn-=dt
				if d>rad+.2 and burn<=0.:burn=.8;P.take({"d":DB.at(DB.ND,maxi(1,G.lv()))*.7,"c":"magic","m":1.,"src":null},at);G.fx.spark(P.position+Vector3(0,.5,0),8,Color("ff8a30"),3.)
				q.note="Threads: %d of 3\nCutting: %d%%"%[i,int(minf(p,1.)*100.)];await q.f()
			q.remove_meta("bot");h.cancel();q.temp.erase(up);up.queue_free();gl.queue_free();G.audio.play("break");G.stage.shake=.2;G.fx.puff(at,30,Color("ffd890"));G.ui.toast(["The wall is flickering.","A hole opens in the wall, and you can see stars through it.","The last thread breaks. The weaver has heard you."][i])
		q.note="";q.mark_here("cut","t3")
	q.obj("Face the Emberweaver.","boss");await q.boss("emberweaver","boss",{"stay":"weaver5","r":9.,"say":["weaver5|Stop that! I'm the Emberweaver, and this wall is my work. Do you know how long it took me to weave it?","weaver5|The Queen told me that everyone behind it will be safe. So I can't let you tear it down."],"at_half":"The ring of fire closes in faster. Run to the middle!"});q.won("m5b");q.scene_on()
	await q.say(["weaver5|Enough. I can't weave anymore. My hands have been burned for years, and nobody ever asked me about them.","weaver5|There are houses outside the wall. I once told the Queen that I could make it bigger, so that they would be safe, too. I only needed until spring.","weaver5|She told me never to ask again. So I stopped asking. I shouldn't have.","|The Emberweaver opens a burned hand, and the second half of the key falls to the ground."]);await q.key_drop(5,"r",q.fell,"Pick up the half of the key.");await q.wait(1.8)
# ---------------------------------------------------------------- The Queen's Giant
func giant()->void:
	var W=G.world;var P:=G.player
	if not q.passed("in"):
		q.obj("Meet Corvin at the door of the last vault.","G");var c=q.npc("corvin","corvin",walkable(P.position+Vector3(3,0,-2)),0.);await q.wait(.4);q.scene_on();await q.you_to(walkable(c.position+Vector3(-1.6,0,1.)),c);await q.say(["corvin|This is it, the last vault. Every Collector swears never to open this door. The Queen gave me the only key, because she knew I would never use it.","|He takes an old iron key from around his neck. For a moment he only looks at it."]);var ky:=G.fx.model("keyi",1.5);ky.position=c.position+Vector3(.25,1.15,.45);q.temp.append(ky);await q.wait(.9);G.audio.play("key");await q.wait(.5);G.audio.play("open");G.fx.spark(ky.position,10,Color("ffe0a0"),2.,.4);await q.say(["corvin|She was wrong about me. I'm glad she was.","|He turns the key, and somewhere behind the wall a heavy lock falls open. Then he takes off his Collector's badge and puts it on the floor.","corvin|I won't need this anymore. Go on, thief. I'll wait on the stairs and keep the guards busy. I'm good at talking."]);q.temp.erase(ky);ky.queue_free();var bd=q.prop("page",c.position+Vector3(-.7,0,.6),20.,.5,false);q.scene_off();c.face_you=true;q.mark_here("in","down")
	q.obj("The Queen's giant stands in front of all the stolen magic.","Z");await q.boss("solmarch","Z",{"r":9.5,"say":["|Here it is, the light of every lamp and every wisp in the land. It hangs in the air like a second sun. In front of it stands Solmarch, the Aether Giant.","|The Queen built this giant to protect the light. He doesn't know that it was stolen."],"at_half":"The giant is burning! Hide from the beam, and stay inside the ring of fire!"});q.won("b5",100);q.scene_on();var z0=W.spot("Z")
	await q.say(["|Solmarch drops to one knee, and the light in his chest goes out. The fight is over. Nobody is guarding the stolen magic anymore.","|You hold out your hands, just like you did with the first wisp in the Briarwood."]);P.rig.play("free_reach",2.4);G.audio.play("cast");for i in 60:G.fx.rise(P.position+Vector3(randf_range(-4,4),0,randf_range(-4,4)),5,Color("ffe9a0"),1.6,3.4);G.stage.shake=.06;await q.wait(.05)
	await q.say(["|All the stolen magic comes to you and gathers around your hands. It should be too much for one person, but you can carry it. That scares you a little.","|Outside, the Wall of Light goes out like a candle. For the first time in years, people in the golden city can see the night.","|And far below, in the dark, something turns its head. You're the brightest thing that it has ever seen."]);for i in 4:G.audio.play("roll",-2.);G.stage.shake=.3;await q.wait(.6)
	q.scene_off();G.S.flags["b5_done"]=true
	while G.lv()<50:
		var l0:=G.lv();G.points(100)
		if G.lv()==l0:break
func crown()->void:
	var W=G.world;var P:=G.player;var at:=Vector3(-1.5,0,43.5);var m=q.npc("maren","maren",at,0.);m.seat=2.;m.face_you=false;if m.rig is MobRig:m.rig.hide=["crown"]
	var cr=q.prop("crownm",at+Vector3(1.25,0,.25),24.,1.,false);cr.rotation.z=.12;var cg=W.glow(cr.position.x,cr.position.z,.9,Color("ffd870"));q.obj("Queen Maren is sitting on the steps.",m);await q.near(m,4.);q.scene_on();await q.you_to(at+Vector3(3.2,0,-.6),m,true);q.cam(at+Vector3(1.2,0,-.6));await q.wait(.5)
	await q.say(["|She's alone. Her crown lies on the step next to her, as if it had become too heavy.","maren|It's dark out there. It hasn't been dark here since I was a girl. The people are standing in the street and holding hands with strangers.","maren|You have all the magic now, so I can't order you to do anything. And after all I've done to you, I have no right to ask.","maren|But I'm asking anyway. My people didn't know about any of this. Please don't leave them in the dark."]);var k=await q.ask([],["Share some of the light with her city.","Keep all of it. You'll need it down there."])
	if k==0:
		for i in 30:G.fx.rise(P.position,5,Color("ffe9a0"),.8,3.);await q.wait(.04)
		await q.say(["|You give back a little of the light, just enough for every street. And you make sure that it reaches Afterglow, too.","maren|You didn't even ask what you would get for it. I would have asked.","maren|When you go down there and need help, call for us. My city will come, and I'll carry a lamp myself."])
	else:await q.say(["maren|No. I understand. In your place, I wouldn't have done it, either. That's what I have to live with.","|She looks at the crown on the step next to her. She doesn't pick it up."])
	G.S.flags["shared"]=k==0;await q.say(["maren|Take this key. It opens the door below the last vault. Behind it is Longshot, a town at the edge of the pit where the thing sleeps.","maren|The people there found out about it eleven years ago. I locked them in, so that nobody else would hear of it. I never opened that door again.","maren|Thieves have held it down for more than a thousand years, and Alden did it for forty, all alone. I knew it, and I let people call him a monster. Go and do it better than we did."]);q.scene_off();G.S.flags["key_longshot"]=true;G.audio.play("key");G.ui.banner("The key to Longshot","Go down the stairs next to the Queen. They lead straight to Longshot.");await q.wait(2.2)
