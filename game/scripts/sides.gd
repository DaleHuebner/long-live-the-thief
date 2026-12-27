extends Tale
## The three sides. You can join one of them, and each has three quests of its own.
const WHO:={"collectors":["corvin","corvin","The Collectors"],"voidguard":["nodd","nodd","The Voidguard"],"lamplighters":["tilda","folk","The Lamplighters"]}
const TOWN:={0:"threadwell",1:"dimwick",2:"afterglow"}
func quests(quest)->Dictionary:
	q=quest;var a=q.find_q("s7")+1;var b=q.find_q("s9")+1;var c=q.find_q("s12")+1
	return {
	"collectors":[
		{"id":"c1","title":"Overdue","area":3,"from":a,"give":{"m3":20},"steps":[{"map":"threadwell","text":"Three weavers in Threadwell owe the Crown their magic. Visit them.","fn":overdue,"empty":true}]},
		{"id":"c2","title":"The Wrong Road","area":4,"from":b,"give":{"h4":30},"steps":[{"map":"west_path","text":"Help Corvin send his own army the wrong way.","fn":wrong_road,"at":"start","quiet":true,"tint":DUSK}]},
		{"id":"c3","title":"Return to Sender","area":5,"from":c,"give":{"m5":30},"steps":[{"map":"drake_yard","text":"Walk into the Queen's storehouse with your badge, and send the stolen jars back home.","fn":sender,"at":"start","quiet":true}]}],
	"voidguard":[
		{"id":"v1","title":"Night Shift","area":3,"from":a,"give":{"w3":20},"steps":[{"map":"rockfall","text":"Keep watch with Nodd in the Rockfall.","fn":night_shift,"at":"start","quiet":true,"dark":true}]},
		{"id":"v2","title":"Wake-Up Call","area":4,"from":b,"give":{"m4":30},"steps":[{"map":"west_path","text":"Wake the three sleeping guards before the Shadow Stalkers find them.","fn":wake_up,"at":"start","quiet":true,"tint":NIGHT}]},
		{"id":"v3","title":"Bring Him Home","area":5,"from":c,"give":{"c5":30},"steps":[{"map":"bellridge","text":"Carry Alden's old cloak back to Bellridge, where he grew up.","fn":home,"empty":true}]}],
	"lamplighters":[
		{"id":"i1","title":"Pass It On","area":3,"from":a,"give":{"c3":20},"steps":[{"map":"rockfall","text":"Carry a small flame through the dark, from lamp to lamp.","fn":pass_on,"at":"start","quiet":true,"tint":Color(.55,.58,.80)}]},
		{"id":"i2","title":"Room for Four","area":4,"from":b,"give":{"w4":30},"steps":[{"map":"west_path","text":"Lead a family past the Queen's patrols.","fn":family,"at":"start","quiet":true,"tint":NIGHT}]},
		{"id":"i3","title":"Light the Way","area":5,"from":c,"give":{"h5":30},"steps":[{"map":"light_wall","text":"Light six lamps along the dark road.","fn":light_way,"at":"start","tint":NIGHT}]}]}
# ---------------------------------------------------------------- people who offer
func here(map:String)->void:   ## called when a map is filled
	var S:=G.S
	if not S.flags.get("sides_open",false) or q.on_side():return
	var st=q.step()
	if st.size()>0 and st.map==map:return
	if S.side=="" and map=="threadwell" and q.done_n()<q.find_q("s14"):
		var i:=0
		for s in["collectors","voidguard","lamplighters"]:_person(s,walkable(G.world.spot("fire")+Vector3([2.6,-2.8,-.4][i],0,[.6,.8,3.][i])),func():_offer(s));i+=1
	elif S.side!="":
		var L:Array=q.sides[S.side];var k:=int(S.side_q.get("i",0))
		if k<L.size() and int(L[k].from)<=q.done_n() and TOWN[k]==map:_person(S.side,walkable(G.world.spot("plaza" if G.world.spots.has("plaza") else "fire")+Vector3(3.,0,2.2)),func():
			if q.side_taken():q.follow("side")   # you have it already and followed something else
			else:_start(L[k]))
func _person(s:String,at:Vector3,cb:Callable)->void:
	var W:Array=WHO[s];var n:=Npc.new().setup(W[1],W[0],at,0.);G.stage.vp.add_child(n);G.npcs.append(n);n.tick(.02);n.set_meta("solid",G.world.solid_box(at.x,at.z,.34,-1.));G.fx.rise(at,8,Color("ffe070"),.4,1.6);G.things.append({"node":n,"label":"Talk to "+G.ui.who(W[0])[0],"r":2.,"h":2.3,"cb":func():if not G.busy:cb.call(),"on":func():return q.can()})
const PITCH:={"collectors":["corvin|Good evening, thief. I wanted to ask you something. Would you like to join us, the Collectors? We work for the Queen.","corvin|We collect magic from people who carry it. I know what you think of that. But as one of us, you could see for yourself where it all goes.","corvin|You would get a badge. People in the towns give you better trades when they see it, three things for the price of two."],"voidguard":["nodd|It's me, Nodd. We sat by the fire in Bellridge. I came because we need help, and because you didn't laugh at me.","nodd|Join the Voidguard. We guard something important for the Regent. I may not say what it is. There are eleven of us left, and there used to be ninety.","nodd|You would get one of our shoulder plates. It's so light that you can dodge again half a second sooner."],"lamplighters":["tilda|You won't remember me, thief. I'm Tilda. When you were small, I hid you from the Queen's soldiers in a barrel of flour.","tilda|I belong to the Lamplighters. We help people who carry magic to get away before the Crown can take them. Remy helps us, too.","tilda|Somebody hid you once. Now you could do the same for others. We'd give you a lamp for your belt, and one more drink from your flask."]}
func _offer(s:String)->void:
	await G.ui.say(PITCH[s].map(func(l):return [l.get_slice("|",0),l.get_slice("|",1)]));var k:int=await G.ui.say([["","You can only join one side, and you can't change it later. The main story goes on either way."],{"ask":["Join them.","Not now."]}])
	if k!=0:return
	G.S.side=s;G.S.side_q={"i":0,"step":0};G.audio.play("quest");G.ui.banner("You joined "+WHO[s][2].to_lower().replace("the ","the ").replace("collectors","Collectors").replace("voidguard","Voidguard").replace("lamplighters","Lamplighters"),"They have three quests for you that nobody else gets.");G.save();await q.get_tree().create_timer(1.8).timeout;await _start(q.sides[s][0])
func _start(c:Dictionary)->void:
	var w:Array=WHO[G.S.side];var L:={"c1":"Three weavers in this town owe the Crown some magic. Please collect it, but be polite. How you settle it is up to you.","c2":"I'm supposed to lead four hundred soldiers to you. I'd rather lose them. Help me turn the road signs and light some false campfires.","c3":"The jars with the stolen light are in a storehouse behind the Drake Yard. With your badge on, you can walk right in. Let's send them back.","v1":"I have the night watch in the Rockfall, and I'm afraid that I'll fall asleep. Would you sit with me? You'll hear why it matters.","v2":"Three of our guards fell asleep at their posts on the Path of Memories. The Shadow Stalkers are already looking for them. Please wake them up!","v3":"We kept the Regent's old cloak. He came from Bellridge, and nobody there knows what became of him. I think they should hear it from you.","i1":"When we light a lamp for somebody who's hiding, the flame has to come from Starbrook. Please carry it through the Rockfall, from lamp to lamp.","i2":"A family is hiding in the woods. Their youngest daughter glows in the dark, and the Queen's soldiers want to take her away. Get them out of there.","i3":"Many families want to get away tonight, but the road along the wall is pitch dark. Light six lamps for them. Remy is waiting there to help you."}
	var k:int=await G.ui.say([[w[0],L[c.id]],{"ask":["I'll do it now.","Later."]}])
	if k!=0:return
	G.S.track="side";G.S.side_q.step=0;G.S.side_q.took=int(G.S.side_q.get("i",0));G.save();G.ui.toast("New quest: "+c.title);q.arrived() if q.step().map==G.map_id else null
func _done(n:int,L:Array)->void:
	q.scene_on();await q.say(L);q.scene_off()
	if n==3:
		G.S.flags["side3"]=true;G.player.refresh();var t={"collectors":["A Collector's badge","The towns now give you three things for the price of two."],"voidguard":["A Voidguard shoulder plate","You can dodge again half a second sooner."],"lamplighters":["A lamp for your belt","You can drink from your flask one more time."]}[G.S.side];G.ui.banner(t[0],t[1]);G.audio.play("equip");await q.wait(2.4)
# ---------------------------------------------------------------- the Collectors
func overdue()->void:
	var W=G.world;var P:=G.player;q.cam_done();var L:=[["silas","The Crown wants my magic? It's only a little. It helped me to hold on when I was hanging in that web. But I don't want any trouble.",Vector3(-6,0,5)],["thea","It isn't much. It's the light that I use to thread my needle at night. If I give it to you, I can only work during the day.",Vector3(7,0,3)],["hem","Take it, if you have to. I only use it to reach the high notes when I sing.",Vector3(3,0,-6)]];var took:=0;var c0=W.spot("plaza")
	for i in 3:
		var n=q.npc("folk","o"+L[i][0],walkable(c0+L[i][2]),0.);G.ui.who_more["o"+L[i][0]]=str(L[i][0]).capitalize();q.note="Accounts: %d of 3"%i;q.obj("Visit %s."%str(L[i][0]).capitalize(),n);await q.use(n,"Knock politely",2.1);q.scene_on();P.face(n.position-P.position);await q.say(["o%s|%s"%[L[i][0],L[i][1]]]);var can:bool=int(G.S.mats.get("c3",0))+int(G.S.mats.get("h3",0))>=10
		var k=await q.ask([],["Pay it for them. (10 Silk or Wyvernhide)","Collect the magic."] if can else ["Collect the magic."])
		if can and k==0:
			var a:=mini(10,int(G.S.mats.get("c3",0)));G.S.mats["c3"]=int(G.S.mats.get("c3",0))-a;G.S.mats["h3"]=int(G.S.mats.get("h3",0))-(10-a);G.audio.play("equip");await q.say(["o%s|You want to pay it for me? Out of your own bag? I've never met a Collector like you. Thank you!"%L[i][0]])
		else:took+=1;G.fx.rise(n.position,24,Color("ffe9a0"),.5,2.4);G.audio.play("enchant");await q.say(["|The magic comes off as easily as a thread. The room looks a little darker now."])
		q.scene_off();q.bye(n)
	q.note="";var c=q.npc("corvin","corvin",walkable(W.spot("fire")+Vector3(2,0,1)),0.);q.obj("Go back to Corvin.",c);await q.use(c,"Report",2.1);await _done(1,["corvin|You've been to all three of them, and nobody was hurt. Let me see how you settled it. "+("You paid for all of them yourself." if took==0 else "You paid for some of them yourself." if took<3 else "You collected all of it, down to the last spark."),"corvin|I've done this work for nine years. I never even thought of simply paying for them. I have to think about that." if took<3 else "corvin|Well done. That's what one says, isn't it? But I don't think I'll write this one down.","corvin|I'll write \"settled\" next to their names. Nobody will bother them again."])
func _patrol(L:Array,slug:="collector",r:=5.6)->void:
	for i in L.size():var n=q.npc(slug,"pt%d"%i,walkable(L[i][0]),0.);q.guards.append(Sneaker.new().go(q,n,L[i],r))
func wrong_road()->void:
	var W=G.world;var P:=G.player;await q.say(["corvin|The army will be here within the hour. Two scouts are walking ahead of it. Don't let them see you, or all of this was for nothing.","corvin|If anyone asks, I was never here. I'm good at that by now."]);var A:=[];var S:=["a2","a4","a5"];var F:=["a3","a6"]
	_patrol([[W.spot("a3")+Vector3(8,0,-8),W.spot("a2")+Vector3(-7,0,7),W.spot("a3")+Vector3(10,0,2)],[W.spot("a5")+Vector3(7,0,-8),W.spot("a4")+Vector3(-7,0,3),W.spot("a5")+Vector3(-3,0,-10)]],"collector",4.8)
	for s in S:var p:=walkable(s);var sg=q.prop("sign",p,0.,1.,true);A.append([p,"Turn the sign around",func():var y=sg.rotation.y+PI;sg.rotation.y=y;G.audio.play("roll",-10.,1.5);G.ui.toast("Now the sign points straight into a swamp.")])
	for s in F:var p:=walkable(W.spot(s)+Vector3(1,0,1));var f0=q.prop("fire0",p,0.,1.,true);A.append([p,"Light a false fire",func():W.drop_prop(f0);q.prop("fire",p,0.,1.,true);W.glow(p.x,p.z,3.4,Color("ffb060"));G.audio.play("element",-8.);G.ui.toast("From far away, it looks like the campfire of a whole army.")])
	q.obj("Turn the signs and light the false fires. Don't let the scouts see you.");await q.each(A,"Tricks",2.);q.guards=[];await q.wait(.6);await _done(2,["|Far away, somebody blows a trumpet. A second one answers from even farther away. The army is marching in the wrong direction.","corvin|There they go, four hundred soldiers, straight to the south. There's a river that way. They'll need days to get across.","corvin|I've never broken a rule before. My hands are still shaking. But I think it was the right thing to do."])
func sender()->void:
	var W=G.world;var P:=G.player;var dr:=[];for i in 2:var n=q.npc("sunscale-drake","sd%d"%i,walkable(W.spot("dk%d"%(i+1))+Vector3(0,0,-8)),0.);n.sit=true;dr.append(n)
	await q.say(["|The drakes look at your badge, and then at you. They put their heads back down and let you pass.","|There are four carts in the yard. The name of a village is written on each one, and there's a jar for each of them. Bring them together."]);var T:=["Hopton","Nether Wick","Three Elms","Starbrook"];var X:=[-24.,-6.,12.,32.];var order:=[2,0,3,1];var base:=walkable(W.spot("start")+Vector3(5,0,0));var J:=[];var C:=[]
	for i in 4:var p:=walkable(Vector3(X[i],0,W.spot("dk1").z-3.5));C.append(p);q.prop("cart5",p+Vector3(0,0,-1.4),0.,1.,true);var sg=q.prop("sign",p+Vector3(1.7,0,-.4),0.,.9,false)
	for i in 4:var j=q.prop("jarbig",walkable(base+Vector3((i%2)*1.6,0,(i/2)*1.8-1.)),0.,.7,true);j.set_meta("h",.7);J.append(j)
	for i in 4:
		var w:int=order[i];q.note="Jars sent home: %d of 4"%i;q.obj("This jar says %s. Bring it to the cart for %s."%[T[w],T[w]],J[i]);var stop:=[false]
		var help=q.every(func(_d):
			if P.carry==J[i]:for k in 4:if P.position.distance_to(C[k])<2.6 and k!=w and not stop[0]:stop[0]=true;G.ui.toast("This cart is for %s."%T[k])
			elif not P.carry:stop[0]=false)
		await carry(J[i],C[w],"Load it for "+T[w],"Pick up the jar for "+T[w]);q.evs.erase(help);J[i].position=C[w]+Vector3(0,.55,-1.3);G.audio.play("equip");G.fx.rise(J[i].position,14,Color("ffe9a0"),.5,2.);G.ui.toast("One jar for %s."%T[w])
	q.note="";var c=q.npc("corvin","corvin",walkable(P.position+Vector3(2.2,0,.6)),0.);await _done(3,["corvin|Look at the names on these jars. Hopton. I collected that light myself. An old man there even said thank you to me.","corvin|I had to write down a reason for the carts. I wrote: \"Because it was theirs.\" That's the first true thing I've ever put on one of these forms.","corvin|Please keep the badge. I'd like to know that somebody good is wearing it."])
# ---------------------------------------------------------------- the Voidguard
func night_shift()->void:
	var W=G.world;var P:=G.player;var at:=walkable("golem");var n=q.npc("nodd","nodd",walkable(at+Vector3(1.6,0,.4)),0.);q.prop("fire",at+Vector3(0,0,1.8),0.,1.,true);W.glow(at.x,at.z+1.8,4.4,Color("ffb060"));q.obj("Find Nodd by his fire.",n);await q.near(n,3.6);q.scene_on();await q.say(["nodd|You came! I'm so glad. The others think that this watch is easy, because nothing ever happens. But I've heard something down there.","nodd|You have to put your ear on the ground and listen. When something knocks from below, we knock back. Then it knows that we're still here."]);q.scene_off();var dirs:=[Vector3(9,0,-5),Vector3(-10,0,2),Vector3(3,0,9)];var F:=[["boulderback","boulderback"],["silkweaver","twinfang-serpent"],["boulderback","twinfang-serpent","silkweaver"]]
	for r in 3:
		q.note="Hours until morning: %d"%(3-r);q.obj("Something is knocking. Put your ear to the ground.",at);await q.use(at+Vector3(-1.2,0,.6),"Listen",2.2);P.rig.want_kneel=true;P.locked=true;await q.wait(.9);for k in 3:G.audio.play("thud",-4.+k*2.);G.stage.shake=.05;await q.wait(.45)
		P.rig.want_kneel=false;P.locked=false;var p:=walkable(at+dirs[r]);G.fx.puff(p,30,Color("b0a8c0"));G.audio.play("roll");q.obj("Something is coming up out of the ground!",p);var L:=[];for i in F[r].size():L.append([F[r][i],p+Vector3(i*2.-1.,0,(i%2)*1.6)])
		var E=q.fight(L);await q.beat(E);await q.wait(.5)
		if r<2:n.sit=true;G.audio.play("snore",-6.);q.obj("Nodd has fallen asleep. Wake him up.",n);await q.use(n,"Wake him up",2.1);n.sit=false;G.ui.pop(n,"!");G.ui.toast(["Nodd: \"I'm awake! Is it morning? Did it knock?\"","Nodd: \"Sorry! I only closed my eyes for a second.\""][r])
	q.note="";await _done(1,["nodd|It's morning, and it's quiet again. We did it. Thank you for staying with me.","nodd|Everybody thinks that we guard the Regent. But we don't. We guard the floor.","nodd|Oh no, I wasn't supposed to say that. Please forget it. If the Captain asks, I was talking in my sleep."])
func wake_up()->void:
	var W=G.world;var P:=G.player;var M:=[];var hp:=DB.at(DB.ND,maxi(1,G.lv()))*18.;var sp:=["a2","a4","a6"];await q.say(["nodd|There are three posts along this path, and all three guards are asleep. I can hear them snoring from here, and the Shadow Stalkers can, too.","nodd|You have to go alone. I'm so tired that I would only lie down next to them."])
	for i in 3:var n=q.npc("voidsteel-knight","sl%d"%i,walkable(sp[i]),0.);n.sit=true;n.face_you=false;var w=q.ward(n,hp,.6);w.node=n;M.append({"n":n,"w":w,"st":0,"E":[]})
	var left:=150.;var up:=0;q.meter_c=Color("b48aff");var T:=[{}];var sn:=1.
	for m in M:var t:={"node":m.n,"label":"Wake the guard","r":2.2,"h":2.,"cb":func():
			if m.st<2:m.st=2;m.n.sit=false;G.audio.play("clang");G.ui.pop(m.n,"Awake!")};G.things.append(t);q.things_.append(t);m.t=t
	q.obj("Wake the three guards. The Shadow Stalkers are already on their way.")
	while up<3:
		var dt=q.dt();left-=dt;sn-=dt;q.meter=maxf(0.,left/150.);q.note="Awake: %d of 3"%up;var best=null;var bd:=1e9
		if sn<=0.:sn=3.;G.audio.play("snore",-12.)
		for i in 3:
			var m:Dictionary=M[i]
			if m.st==0 and (150.-left>10.+i*14. or P.position.distance_to(m.n.position)<9.):
				m.st=1;for k in 2:var e:=G.spawn("shadow-stalker",walkable(m.n.position+Vector3(4.-8.*k,0,-3.)),{"awake":true});e.maxhp*=.7;e.hp=e.maxhp;e.tgt=m.w;e.home=m.n.position;m.E.append(e)
			if m.st in[1,2] and m.w.hp<=0.:await q.again("A Shadow Stalker got to the guard first. Try again.")
			if m.st==2:
				for e in m.E:if is_instance_valid(e) and e.alive() and e.tgt==m.w:e.tgt=null;e.home=P.position
				G.wards.erase(m.w);G.things.erase(m.t);m.st=3;up+=1;m.n.face_you=true
			if m.st<2:var d:=P.position.distance_to(m.n.position);if d<bd:bd=d;best=m.n
		q.mk=best
		if left<=0.:await q.again("You were too late for one of the guards. The Shadow Stalkers have him.")
		await q.f()
	q.meter=-1.;q.note="";q.mk=null;var E:=[];for m in M:E.append_array(m.E.filter(func(e):return is_instance_valid(e) and e.alive()))
	q.obj("Drive the Shadow Stalkers away.");await q.beat(E);await _done(2,["sl2|I wasn't asleep! I was counting the trees, and then somebody turned off the light. All right, I was asleep. Thank you.","nodd|We're all so tired. The Regent never asks us to stay awake. But he hasn't slept in years himself, and we don't want to leave him alone.","nodd|Thank you, thief. I won't tell the Captain. I think the Captain knows anyway."])
func home()->void:
	var W=G.world;var P:=G.player;q.scene_on();await q.say(["|The cloak is old and gray, with patches on the elbows. Somebody sewed a name into the collar in big, crooked letters: ALDEN."]);q.scene_off();var c0=W.spot("plaza");var L:=[["stone",Vector3(5,0,2),["stone|Let me see that. Yes, I know this cloth. This is wool from Bellridge. Where did you get it?","stone|I remember a boy who wore it. He stole my hat once. The next day, he brought it back, and he had even washed it."]],["hob",Vector3(-5,0,3),["hob|Alden? Little Alden, from the last house? He told us that he was going to rob the Crown and give the light back to everyone. We all laughed.","hob|What became of him?","you|He really did it.","hob|He did? Well. Then I'm sorry that we laughed."]],["greta",Vector3(1,0,-4),["greta|My sister sewed that name. She never could write a proper A. Alden was her son.","greta|She set a place for him at dinner every evening until she died. Forty years. We told her that he had forgotten about us.","you|He never forgot you. He was holding something down that would have hurt everyone. He couldn't let go of it, not even for a day.","|Greta puts the cloak around her shoulders. For a while, she says nothing.","greta|So he was looking after us.","you|Yes. After all of us."]]]
	for i in 3:var n=q.npc("folk",L[i][0],walkable(c0+L[i][1]),0.);q.note="Told: %d of 3"%i;q.obj("Show the cloak to people in Bellridge who might remember Alden.",n);await q.use(n,"Show the cloak",2.1);q.scene_on();P.face(n.position-P.position);await q.say(L[i][2]);q.scene_off()
	q.note="";var nd=q.npc("nodd","nodd",walkable(P.position+Vector3(-2.4,0,1.)),0.);G.audio.play("gong",-6.);await q.wait(1.);await _done(3,["|Somebody starts to ring the bell, very slowly. That's how they ring it in Bellridge when one of their own has died.","nodd|Ninety of us worked for him, and not one of us ever asked him where he came from. I wish I had.","nodd|You've earned this shoulder plate. It belonged to him before it was mine. I think he would have liked you."])
# ---------------------------------------------------------------- the Lamplighters
func pass_on()->void:
	var W=G.world;var P:=G.player;var S:=["start","p3","golem","p1","wall","low"];var L:=[];for s in S:L.append(walkable(W.spot(s)+Vector3(0,0,-1.)))
	var pr:=[];for p in L:pr.append(q.prop("lantern",p,0.,1.,true))
	await q.say(["tilda|This flame was lit in Starbrook. It has traveled through four towns, and it has never gone out. People see it and know that they can trust us.","|You take the flame in both hands. It's hardly bigger than your thumbnail."]);q.obj("Take the flame from the first lamp.",L[0]);await q.use(L[0],"Take the flame",2.2);W.drop_prop(pr[0]);pr[0]=q.prop("lanternl",L[0],0.,1.,true);W.glow(L[0].x,L[0].z,3.6,Color("ffc060"));var o:=G.fx.orb(Color("ffc060"),.16);o.reparent(W);var gl=W.glow(P.position.x,P.position.z,2.4,Color("ffc060"));q.meter_c=Color("ffb040");var gust:=4.
	for i in range(1,6):
		var len_:=0.;var a=L[i-1];for w in Sneaker.route(a,L[i]):len_+=a.distance_to(w);a=w
		var full:=len_/3.0+4.;var left:=[full];q.obj("Carry the flame to the next lamp before it burns down.",L[i]);q.note="Lamps: %d of 5"%(i-1);var hit:=[false];var t:={"pos":L[i],"label":"Light the lamp","r":2.3,"h":2.2,"cb":func():hit[0]=true};G.things.append(t);q.things_.append(t)
		while not hit[0]:
			var dt=q.dt();left[0]-=dt*(1.+(.6 if P.dash_t>0. else 0.));gust-=dt;q.meter=maxf(0.,left[0]/full);var f:=P.position+Vector3(sin(P.rig.shown_yaw)*.45,1.05,cos(P.rig.shown_yaw)*.45);o.position=f+Vector3(0,sin(G.now*9.)*.03,0);gl.position=Vector3(P.position.x,gl.position.y,P.position.z);gl.scale=Vector3.ONE*(.45+.55*left[0]/full)
			if gust<=0.:
				gust=5.2;var d:=Vector3(1 if randf()<.5 else -1,0,randf_range(-.3,.3)).normalized();var p:=P.position+P.vel*.7-d*9.;_gust(p,d,left,full)
			if left[0]<=0.:await q.again("The flame went out. Go back to the last lamp and take a new one.")
			await q.f()
		G.things.erase(t);q.things_.erase(t);W.drop_prop(pr[i]);pr[i]=q.prop("lanternl",L[i],0.,1.,true);W.glow(L[i].x,L[i].z,3.6,Color("ffc060"));G.audio.play("element",-6.);G.fx.rise(L[i],16,Color("ffc060"),.4,2.)
	q.meter=-1.;q.note="";o.queue_free();gl.queue_free();await _done(1,["|You look back. Six small lights are burning in the dark behind you, one after another, all the way back to the start.","tilda|Do you see that? Tonight, somebody will find their way out of here, and they'll never know that it was you.","tilda|A stranger once did that for me. That's how I became a Lamplighter."])
func _gust(p:Vector3,d:Vector3,left:Array,full:float)->void:
	var land:=func()->void:
		var P:=G.player;var v:=P.position-p;var s:=absf(v.x*d.z-v.z*d.x)
		if s<1.4 and P.dash_t<=0.:left[0]-=full*.30;G.ui.pop(P,"A gust!");G.audio.play("whoosh")
	Haz.new({"k":"line","w":1.25,"len":18.,"wid":2.4,"pos":Vector3(p.x,0,p.z),"dir":d,"info":{"none":true},"sound":"whoosh","col":"a8c8ff","land":land,"look":["wind","c8dcff"]})
func family()->void:
	var W=G.world;var P:=G.player;var N:=[];var id:=["fa","fb","fc","fd"];var nm:=["Joan","Peter","Kit","Little Bea"]
	for i in 4:G.ui.who_more[id[i]]=nm[i];var n=q.npc("folk",id[i],walkable(W.spot("a1")+Vector3(-1.+i*.9,0,.8*(i%2))),0.);N.append(n);if i>1:n.rig.scale*=.76 if i==2 else .62
	q.obj("Meet the family at the edge of the woods.",N[0]);await q.near(N[0],3.6);q.scene_on();await q.say(["fa|Are you the one Tilda sent? Thank goodness. This is my family. We've been hiding here since yesterday, and we'll do whatever you say.","fd|I'm Bea, and I can glow in the dark! Do you want to see it?","fb|Not now, Bea! When she laughs, she lights up the whole forest. The soldiers would see us at once.","|There are four of them. Once, somebody hid you like this, too, without even knowing your name. You still remember the smell of flour."]);q.scene_off();var X:=N[3] as Npc;var gl=W.glow(X.position.x,X.position.z,1.3,Color("ffe9a0"))
	var last:Node3D=P
	for i in 4:N[i].follow=last;last=N[i]
	_patrol([[W.spot("a2")+Vector3(-5,0,3),W.spot("a2")+Vector3(6,0,5)],[W.spot("a4")+Vector3(-5,0,-4),W.spot("a3")+Vector3(-7,0,-5)],[W.spot("a5")+Vector3(4,0,-7),W.spot("a5")+Vector3(-7,0,-3)]],"collector",5.4);q.every(func(_d):if is_instance_valid(gl) and is_instance_valid(X):gl.position=Vector3(X.position.x,gl.position.y,X.position.z))
	q.obj("Lead them to the far end of the path. Stay out of the patrols' light.","a6");await q.near("a6",3.4);q.guards=[];await q.wait(.6);q.obj("Wait until all of them have caught up.");var t:=0.
	while N.any(func(n):return n.position.distance_to(P.position)>5.) and t<12.:t+=q.dt();await q.f()
	for n in N:n.follow=null
	await _done(2,["fa|We made it? We're really out? Thank you. I don't know how to repay you.","fd|Am I allowed to laugh now?","you|Yes. Now you can.","|And she does. For a moment it's as bright as day, and everybody can see the way to the road."])
## people who come along the road, past the place where you stand, and go on
func _folk(at:Vector3,S:Array)->void:
	var W=G.world;var E:=S.map(func(n):return walkable(W.spot(n))).filter(func(p):return p.distance_to(at)>8.)
	E.sort_custom(func(x,y):return x.distance_to(at)<y.distance_to(at));var side:=Vector3(0,0,1.6)
	var way:=[E[0]]+Sneaker.route(E[0],walkable(at+side));var on:=[];var P:=[way[-1]]   # points half a step apart, from here back to where they come from
	for k in range(way.size()-2,-1,-1):
		var d:Vector3=way[k]-way[k+1];var m:=int(d.length()/.5)+1
		for j in range(1,m+1):P.append(way[k+1]+d*(float(j)/m))
	var back:Vector3=(P[mini(8,P.size()-1)]-P[0]).normalized();var bs:=9.
	for x in W.j.exits:E.append(walkable(Vector3(x.x,0,x.z)))
	for k in range(1,E.size()):   # on to the place that lies most straight ahead
		var r:=Sneaker.route(P[0],E[k])
		if not r.is_empty() and (r[0]-P[0]).normalized().dot(back)<bs:bs=(r[0]-P[0]).normalized().dot(back);on=r
	if bs>.3:on=[]   # nowhere to go but back
	for i in 5:
		var k0:=mini(P.size()-1,14+i*3);var L:=[]
		for k in range(k0-1,-1,-4):L.append(walkable(P[k]+Vector3(0,0,(i%2)*.7)))
		var n=q.npc("folk","wk%d"%i,walkable(P[k0]+Vector3(0,0,(i%2)*.7)),-PI/2);n.face_you=false;n.walk(L+on,2.2)
func light_way()->void:
	var W=G.world;var P:=G.player;var S:=["start","t1","t2","t3","boss","low"];var r=q.npc("remy","remy",walkable(P.position+Vector3(-1.4,0,1.)),0.);await q.wait(.3);q.scene_on();await q.say(["remy|I'm so glad that it's you! We'll light this road together. The lamps are ready, they only need a flame.","remy|The families are waiting at the far end. The soldiers took everything from them, so they're afraid of the dark now. I can understand that."]);q.scene_off();r.follow=P;var A:=[]
	for i in 6:var p:=walkable(W.spot(S[i])+Vector3(1.6,0,-1.));var l=q.prop("lantern",p,0.,1.1,true);A.append([p,"Light the lamp",func():
			W.drop_prop(l);q.prop("lanternl",p,0.,1.1,true);W.glow(p.x,p.z,5.,Color("ffc060"),.03,.6);G.audio.play("element",-6.);G.fx.rise(p,20,Color("ffc060"),.5,2.2);G.player.heal(G.player.maxhp*.1)])
	q.obj("Light the six lamps along the road.");await q.each(A,"Lamps",2.3);r.follow=null;var at:=P.position;q.scene_on();_folk(at,S)
	q.cam(at);await q.wait(2.4);await _done(3,["|People come out of the dark in small groups, with bags and sleeping children. Nobody says a word. But they look at every lamp as they walk by.","remy|Did you see their faces? That was you. You did that with six lamps.","remy|Here, I want you to have this lamp. It was mine when I was little. Wear it on your belt, so that you always have a light with you."])
