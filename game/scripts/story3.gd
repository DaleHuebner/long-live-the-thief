extends Tale
## The Loomdeep
const DEEP:=Color(.78,.82,1.)
func quests(quest)->Array:
	q=quest
	return [
	{"id":"l1","title":"Cut Them Loose","area":3,"first":true,"why":"Six people are stuck in those webs. You can't leave them there.","steps":[
		{"map":"threadwell","text":"Cut the six weavers out of their webs.","fn":cocoons,"empty":true,"quiet":true,"at":"north","way":"Take the road between the two camps down into the Loomdeep.","stay":"Not while people are still hanging there."}]},
	{"id":"l2","title":"Down the Thread","area":3,"give":{"c3":20,"w3":20},"steps":[{"map":"deep_shaft","text":"Climb down the Deep Shaft, to the place where the seals were made.","fn":ropes,"at":"top","quiet":true}]},
	{"id":"l3","title":"Good as New","area":3,"give":{"m3":30},"steps":[{"map":"rockfall","text":"The Rockfall blocks the way deeper. Look at the broken golem there.","fn":golem,"at":"start"}]},
	{"id":"s6","title":"Button","area":3,"scene":true,"steps":[{"map":"threadwell","text":"Take the golem back to Threadwell.","fn":button}]},
	{"id":"l4","title":"A Polite Offer","area":3,"pts":150,"give":{"h3":20},"steps":[
		{"map":"threadwell","text":"A polite stranger is asking for you by the fire in Threadwell.","fn":arrest},
		{"map":"crown_cell","text":"Get out of the cell.","fn":cell,"fresh":true,"dark":true,"at":"cell","quiet":true,"tight":true,"stay":"Your weapons and armor are still in here somewhere."},
		{"map":"crown_cell","text":"Hear what Corvin Vale has to say.","fn":offer,"quiet":true}]},
	{"id":"s7","title":"Tea with Corvin","area":3,"scene":true,"steps":[{"map":"crown_cell","text":"Have a cup of tea with Corvin.","fn":tea,"quiet":true}]},
	{"id":"l5","title":"The Loom Mother's Picture","area":3,"steps":[{"map":"great_loom","text":"Find the three torn pieces of the Loom Mother's picture.","fn":picture,"at":"start"}]},
	{"id":"l6","title":"The Warden's Doors","area":3,"steps":[{"map":"warden_halls","text":"Get through the Warden's three locked doors.","fn":doors,"at":"start","quiet":true}]},
	{"id":"l7","title":"Skyrend's Chain","area":3,"steps":[
		{"map":"d3","text":"Go down to the third seal, where the great wyvern is chained.","fn":skyrend,"way":"Take both halves of the key to the sealed gate at the end of the Warden's Halls."},
		{"map":"threadwell","text":"Go back to Threadwell.","fn":dark,"dark":true,"empty":true,"at":"south"}]},
	]
func talk()->Dictionary:
	return {
	"polly":[["","I'm Polly Esther, and I look after the weavers here. Sit down if you like, dear. I have to keep working while I talk."],["l1","My name really is Polly Esther. My parents were weavers, too, and they thought it was funny.","We used to weave black robes for the Regent. He always paid on time. And he always looked as if he hadn't slept in weeks."],["s6","Quiet, please, Button is resting. I don't think he really sleeps, but he likes it when we say so."],["l5","So the Loom Mother tore up one of her own pictures? She never does that. People must have gotten something about it very wrong."],["b3_done","I used to look up through the shaft and weave the stars the way I saw them. Now I have to do half of them from memory."]],
	"silas":[["l1","I'm Silas. I hung upside down in that web for two days. If you hadn't come, I'd still be there."],["l4","That Collector wiped his feet before he came in, and then he knocked you out! I've never seen anyone so polite and so rude."]],
	"thea":[["l1","I'm Thea. I weave the cloth for armor. Our silk is light, but it stops a blade better than leather does.","The cloth from down here is much stronger than the linen they wear in Starbrook. If you find some, use it."],["l7","Skyrend pulled on that chain for years. We always thought it wanted to get away."]],
	"moss":[["l1","I'm Moss, and I sell mushrooms. The ones that glow are for light, and the others are for soup. Please don't mix them up."],["s6","(whispering) I've gotten so used to whispering that I can't stop. My customers seem to like it."]],
	"orin":[["l1","I'm Orin. I cut webs that night until my fingers hurt. We're weavers, so we know our way around a pair of scissors."],["l6","You were in the Warden's Halls? My father used to clean there. He said there were hundreds of beds, and he never found out who slept in them."]],
	"lace":[["l1","I'm Lace. Please watch your step. There are threads stretched through the whole city, and each of them is somebody's work."],["s7","I heard about you and that Collector, Corvin. I don't think he's a bad man. But he works for the Queen, so be careful."]],
	"hem":[["l1","I'm Hem. When I was stuck in that web, I sang so that somebody would hear me. It took two days, but you came."],["b3_done","I make a song about everything. I can't do it this time. Half the stars are gone, and nobody knows why."]],
	"w3a":[["","If you ever get caught in a web, don't pull. Hold still and cut it. My husband pulled, and it took us an hour to get him out."]],"w3b":[["","The stairs down here are crooked. The Regent's people built them long ago, in a great hurry. Nobody knows what the rush was."]],"w3c":[["","Some of the Regent's people slept in our house once, when I was small. In the morning, there was a thank-you letter under every pillow."]],
	}
# ---------------------------------------------------------------- Cut Them Loose
func cocoons()->void:
	var W=G.world;var P:=G.player;q.scene_on();q.cam("c5");await q.wait(1.)
	await q.say(["|The city of Threadwell is covered in webs. The weavers who live here are hanging in them, wrapped up tight.","silas|Is somebody there? Please help us! We've been hanging here for two days!","polly|The serpents are coming up from the deep to get us! Cut us loose, dear, and we'll help you fight them."]);q.scene_off()
	var who:=[["polly","weaver"],["orin","folk"],["silas","folk"],["thea","folk"],["moss","folk"],["hem","folk"]];var hp:=DB.at(DB.ND,maxi(1,G.lv()))*20.;var C:=[]
	for i in 6:
		var at:=walkable("c%d"%(i+1));var c=q.prop("cocoon",at,0.,1.15,true);var w=q.ward(at,hp,1.);C.append({"at":at,"pr":c,"w":w,"id":who[i][0],"slug":who[i][1],"free":false,"p":0.,"n":null,"cd":1.})
	var E:=[];var sp:=6.;var left:=6;var from:=["nw","se","ne","sw"];var k:=0;var T:={}
	for c in C:
		var t:={"pos":c.at,"label":"Cut %s loose"%c.id.capitalize(),"r":2.3,"h":2.6,"cb":func():T["on"]=c};G.things.append(t);q.things_.append(t);c.t=t
	q.obj("Cut the weavers loose. Everyone you free will help you cut.");G.ui.toast("Stay close while you cut.")
	while left>0:
		var dt=q.dt();sp-=dt;q.note="Free: %d of 6"%(6-left)
		E=E.filter(func(e):return is_instance_valid(e) and e.alive())
		if sp<=0. and E.size()<3:
			sp=9.;var o:=[C.filter(func(c):return not c.free)];var c:Dictionary=o[0][k%o[0].size()];var e:=G.spawn("twinfang-serpent",walkable(from[k%4]),{"awake":true,"home":c.at});k+=1;e.maxhp*=.55;e.hp=e.maxhp
			if k%2==0:e.tgt=c.w;e.home=c.at
			E.append(e)
		for e in E:
			if e.tgt!=null and e.tgt is Ward and (not is_instance_valid(e.tgt) or e.hits_on>0 or not G.wards.has(e.tgt)):e.tgt=null
			if e.tgt==null:e.home=P.position
		if T.get("on")!=null:
			var c:Dictionary=T.on
			if c.free or P.position.distance_to(c.at)>2.9:T.on=null
			else:
				c.p+=dt/2.2
				if randf()<dt*14.:G.fx.spark(c.at+Vector3(0,1.,.4),2,Color("e8f4ff"),2.);G.audio.play("cut",-14.)
		var best=null;var bd:=1e9
		for c in C:
			if not c.free:
				var d:float=c.at.distance_to(P.position);if d<bd:bd=d;best=c
				if c.p>0.:q.note+="\nCutting: %d%%"%int(minf(1.,c.p)*100.) if T.get("on")==c else ""
				if c.w.hp<=0.:await q.again("The serpents got to one of the weavers first. Try again.")
				if c.p>=1.:
					c.free=true;left-=1;T.on=null;G.things.erase(c.t);G.wards.erase(c.w);c.w.queue_free();W.drop_prop(c.pr);G.fx.puff(c.at,24,Color("e8f4ff"));G.audio.play("web");G.audio.play("find");c.n=q.npc(c.slug,c.id,walkable(c.at+Vector3(.4,0,.9)),0.)
					G.ui.toast({"polly":"Polly: \"Thank you, dear! I'll help you with the others.\"","orin":"Orin: \"Finally! Show me the next one, and I'll start cutting.\"","silas":"Silas: \"The ground! Oh, thank you. I'll help you cut.\"","thea":"Thea: \"Thank you! I still have my scissors. I'll help the others.\"","moss":"Moss: \"I can feel my legs again! I'll cut the next one down.\"","hem":"Hem: \"You heard me singing! Thank you. Come on, let's free the rest.\""}[c.id])
			else:
				var n:Npc=c.n;c.cd-=dt
				var o=c.get("job")   # everybody goes to a different cocoon, as long as there are enough
				if o==null or o.free:
					o=null;var od:=1e9
					for x in C:
						if x.free:continue
						var d:float=x.at.distance_to(n.position)+40.*C.filter(func(y):return y.free and y.get("job")==x).size();if d<od:od=d;o=x
					c["job"]=o;c["seat"]=randf_range(-.9,.9)
				if o:
					if o.at.distance_to(n.position)>2.5 and c.cd<=0.:c.cd=1.2;var u:Vector3=(n.position-o.at);u.y=0.;n.walk(Sneaker.route(n.position,walkable(o.at+u.normalized().rotated(Vector3.UP,c.seat)*1.7)),3.4)
					elif o.at.distance_to(n.position)<=2.6:
						o.p+=dt/9.;n.face_you=false;n.yaw=atan2(o.at.x-n.position.x,o.at.z-n.position.z);n.talk=.6;if randf()<dt*5.:G.fx.spark(o.at+Vector3(0,1.,.4),1,Color("e8f4ff"),2.)
		if best and T.get("on")==null:q.mk=best.at
		elif T.get("on")!=null:q.mk=T.on.at
		await q.f()
	q.note="";q.mk=null;E=E.filter(func(e):return is_instance_valid(e) and e.alive());q.obj("Drive out the rest of the serpents.");await q.beat(E);await q.wait(.6);q.scene_on();var pl=q.get_npc("polly");await q.you_to(walkable("plaza")+Vector3(0,0,1.5));pl.path.clear();pl.position=walkable(P.position+Vector3(1.8,0,.2));P.face(pl.position-P.position);q.cam(P.position)
	await q.say(["polly|That was the last of them. All six of us are alive, and the street is safe again. Thank you, dear.","polly|I'm Polly Esther, the master weaver here. You can laugh about the name if you like. Everybody does.","polly|We used to weave black robes for the Void Regent. He always looked tired. I once asked him when he had last slept, and he said, \"Not this year.\"","polly|From now on, you get a share of everything we weave.","polly|And if you're looking for his seal, climb down the Deep Shaft first. People say that's where he had the seals made."])
	q.town(3);G.ui.banner("Threadwell is your ally","The people here now gather Tungsten and Ebony for you.");await q.wait(2.6);q.scene_off()
# ---------------------------------------------------------------- Down the Thread
func ropes()->void:
	var W=G.world;var P:=G.player
	if not q.passed("half"):
		q.obj("Take hold of the ropes at the top of the shaft.","top");await q.use("top","Climb down",2.4);await _climb(1,["|Three ropes hang down into the dark. The people of Threadwell climb them every day, and they never look down."],14);q.mark_here("half","r3")
	P.warp(walkable("r3"));await q.fade_in(.5);var E=q.fight([["silkweaver",W.spot("r3")+Vector3(4,0,-3)],["silkweaver",W.spot("r3")+Vector3(-4,0,-3)]]);q.obj("The Silkweavers are cutting the ropes! Drive them off this ledge.");await q.beat(E);await q.wait(.5)
	q.obj("Take the next ropes down.",W.spot("r3"));await q.use("r3","Climb down",2.4);await _climb(2,[],17);P.warp(walkable("bottom"));await q.fade_in(.6);q.obj("Look at the wall at the bottom.","bottom");await q.use(W.spot("bottom")+Vector3(1.5,0,-1.),"Read the marks",2.4)
	await q.say(["|The rock down here was cut smooth by hand. This is the workshop where the black seals were made. The benches are still standing.","|The walls are covered in writing. It starts with one person's careful plans. Later there are many hands, and the letters get more and more hurried.","|The people who made these seals were running out of time. But what were they so afraid of?"])
func _climb(part:int,L:Array,n:int)->void:   ## three ropes. The red one is about to fall
	var P:=G.player;var W=G.world;var I:=G.input;q.scene_on();await q.fade_out(.35);var o:=Vector3(0,0,-W.h_() -60.) if W.has_method("h_") else Vector3(0,0,-190.);P.position=o;P.yaw=PI;P.rig.settle();var node:=Node3D.new();G.stage.vp.add_child(node);q.temp.append(node);var X:=[-2.6,0.,2.6];var R:=[];var S:=[]
	var mk:=func()->MeshInstance3D:var m:=MeshInstance3D.new();var b:=QuadMesh.new();b.size=Vector2(.17,26.);m.mesh=b;var mt:=StandardMaterial3D.new();mt.shading_mode=BaseMaterial3D.SHADING_MODE_UNSHADED;mt.cull_mode=BaseMaterial3D.CULL_DISABLED;mt.albedo_color=Color("f0e4c4");mt.albedo_texture=_twist();mt.uv1_scale=Vector3(1,90,1);m.material_override=mt;m.cast_shadow=GeometryInstance3D.SHADOW_CASTING_SETTING_OFF;node.add_child(m);return m
	var wall:=MeshInstance3D.new();var wq:=QuadMesh.new();wq.size=Vector2(60,34);wall.mesh=wq;var wm:=StandardMaterial3D.new();wm.shading_mode=BaseMaterial3D.SHADING_MODE_UNSHADED;wm.albedo_texture=_rock();wm.albedo_color=Color.WHITE;wm.uv1_scale=Vector3(6,3.4,1);wall.material_override=wm;wall.position=o+Vector3(0,0,-3.6);node.add_child(wall)
	var ghost:=[];for x in X:var g_:MeshInstance3D=mk.call();g_.material_override.albedo_color=Color(.85,.88,1.,.20);g_.material_override.transparency=BaseMaterial3D.TRANSPARENCY_ALPHA;g_.position=o+Vector3(x,2.,-.22);g_.visible=false;ghost.append(g_)
	var ar:=[];for i in 2:var a_:=G.fx.arrow();a_.reparent(node);ar.append(a_)
	for x in X:var m:MeshInstance3D=mk.call();m.position=o+Vector3(x,2.,-.16);R.append({"m":m,"st":0,"t":0.})
	for i in 16:   # the walls of the shaft go by
		var s:=G.fx.model(["crystals","shrooms","cocoon","boulder3","crystals"][i%5],randf_range(.9,1.5));s.reparent(node);var sd:=-1. if i%2 else 1.;s.position=o+Vector3(sd*randf_range(5.6,12.),randf_range(-9.,9.),randf_range(-2.4,-1.));S.append(s)
	var sp:=[];for i in 3:var a:=Npc.new().setup("silkweaver","sw",o+Vector3(X[i],7.4,-.1),0.);a.rig.scale*=.8;a.face_you=false;a.visible=false;node.add_child(a);sp.append(a)
	G.stage.focus=o+Vector3(0,1.,0);q.cam(o+Vector3(0,1.4,0),20.);var at:=1;P.position.x=o.x;P.locked=true;P.rig.play("free_climb",.9,true);G.stage.show.modulate=DEEP;var sky=G.stage.sky_mat.get_shader_parameter("sky");G.stage.sky_mat.set_shader_parameter("sky",0.);W.visible=false;await q.fade_in(.5)
	if L.size()>0:await q.say(L)
	G.no_exit=true;q.scene_off();P.locked=true;q.cam(o+Vector3(0,1.4,0),20.);P.rig.play("free_climb",.9,true)
	q.obj("Jump to another rope with %s before yours falls. The red one is about to go."%I.name("move"));var left:=n;var falls:=0;var cd:=1.6;var done_:=0;var was:=0.;var jump:=1.;var fx0:=0.;var v:=2.6
	while left>0:
		var dt=q.dt();q.note="Ropes to go: %d"%left;cd-=dt;v=lerpf(v,3.4,dt)
		wm.uv1_offset.y+=dt*v*.13
		for i in 2:
			var to_:=at+(1 if i else -1);var ok_:bool=to_>=0 and to_<3 and R[to_].st<2 and jump>=1.;ar[i].visible=ok_;ar[i].rotation=Vector3(0,0,0);ar[i].transform=Transform3D(Basis(Vector3(0,1 if i==0 else -1,0),Vector3(0,0,1),Vector3(1 if i else -1,0,0)).scaled(Vector3.ONE*.8),o+Vector3(X[at]+(1. if i else -1.)*(1.05+.12*sin(G.now*6.)),1.1,.3));ar[i].set_instance_shader_parameter("al",.9 if R[at].st==1 else .45)
		for s in S:
			s.position.y+=dt*v*1.5;if s.position.y>9.5:s.position.y=-10.;s.position.x=o.x+signf(s.position.x-o.x)*randf_range(5.6,12.)
		if cd<=0.:
			var free:=[];for i in 3:if R[i].st==0:free.append(i)
			if free.size()==3:   # never two at once: there is always a rope to jump to
				var i:int=at if (randf()<.62 and R[at].st==0) else free[randi()%free.size()];R[i].st=1;R[i].t=0.;sp[i].visible=true;sp[i].rig.strike("slam",1.,.2,.5);cd=lerpf(1.5,.95,1.-left/float(n))*(1. if part==1 else .9);done_+=1
		for i in 3:
			var r:Dictionary=R[i];var m:MeshInstance3D=r.m;r.t+=dt
			var w:=lerpf(1.45,1.0,1.-left/float(n))+(.5 if done_<=3 and part==1 else 0.)
			if r.st==1:
				m.material_override.albedo_color=Color("f0e4c4").lerp(Color("ff4a28"),minf(1.,r.t/.25));m.position.x=o.x+X[i]+sin(r.t*44.)*.05*r.t
				if r.t>=w:
					r.st=2;r.t=0.;left-=1;G.audio.play("cut",-4.)
					if at==i and jump>=1.:
						falls+=1;G.audio.play("hurt");G.stage.shake=.12;P.hp=maxf(1.,P.hp-P.maxhp*.18);G.ui.num(P,"-%d"%int(P.maxhp*.18),Color("ff8070"));var to:=(i+1)%3 if R[(i+1)%3].st==0 else (i+2)%3;fx0=P.position.x;at=to;jump=0.;P.rig.hit(Vector3(0,0,1));if R[to].st!=0:R[to].st=0;R[to].t=0.
						if falls>=4:G.no_exit=false;P.locked=false;W.visible=true;G.stage.sky_mat.set_shader_parameter("sky",sky);await q.again("You lost your grip and fell the rest of the way. Try again.")
			elif r.st==2:
				m.position.y-=dt*16.*(1.+r.t*3.)
				ghost[i].visible=true
				if r.t>.42:   # the next one drops down from above
					sp[i].visible=false;m.material_override.albedo_color=Color("f0e4c4");m.position.x=o.x+X[i];m.position.y=o.y+2.+26.*pow(1.-minf(1.,(r.t-.42)/.28),2.);if r.t>=.70:r.st=0;m.position.y=o.y+2.;ghost[i].visible=false
			else:m.position.x=o.x+X[i]
		var mx:=I.move().x
		if G.in_test and jump>=1. and R[at].st==1:mx=1. if at<2 and R[at+1].st==0 else -1. if at>0 and R[at-1].st==0 else 0.
		if absf(mx)>.5 and absf(was)<=.5 and jump>=1.:var to:=clampi(at+int(signf(mx)),0,2);if to!=at and R[to].st<2:fx0=P.position.x;at=to;jump=0.;G.audio.play("dodge",-6.)
		was=mx if not G.in_test else 0.
		jump=minf(1.,jump+dt/.24);P.position.x=lerpf(fx0,o.x+X[at],jump*jump*(3.-2.*jump));P.position.y=sin(jump*PI)*.35;P.position.z=o.z;P.yaw=PI;P.rig.yaw=PI
		await q.f()
	q.note="";await q.fade_out(.4);G.no_exit=false;W.visible=true;G.stage.sky_mat.set_shader_parameter("sky",sky);P.rig.stop();P.locked=false;P.position.y=0.;q.temp.erase(node);node.queue_free();q.scene_off();G.stage.show.modulate=Color.WHITE
# ---------------------------------------------------------------- Good as New
func golem()->void:
	var W=G.world;var P:=G.player;var at:=walkable("golem");var g=q.npc("tungsten-golem","golem",at,.3);g.sit=true;g.face_you=false;q.obj("Look at the broken golem.",g);await q.use(g,"Look at it",2.6);await q.say(["|A huge golem made of tungsten is sitting in the rubble, with its hands in its lap. Its light has gone out.","|The tunnel behind it is blocked, and there are Boulderbacks inside. You need somebody as strong as this golem to get through.","|Three of its parts are missing. They must be somewhere nearby."])
	var A:=[];var names:=["a winding key as long as your arm","one iron finger","a small round door, for the chest"];var got:=[0]
	for i in 3:
		var s:="p%d"%(i+1);var p:=walkable(s);var pr=q.prop(["bucket","spool","jar0"][i],p,20.,.9,false);var gl=W.glow(p.x,p.z,1.3,Color("ffd070"));A.append([p,"Pick it up",func():W.drop_prop(pr);gl.queue_free();got[0]+=1;G.audio.play("find");G.ui.toast("You have found %s."%names[i])])
	q.obj("Find three missing parts for the golem.");await q.each(A,"Parts",2.);q.obj("Put the golem back together.",g);await q.use(g,"Put it together",2.6);q.scene_on();P.face(g.position-P.position);P.rig.play("free_give",1.2);G.audio.play("craft");await q.wait(1.);G.audio.play("clang");await q.wait(.5);G.fx.rise(g.position,40,Color("ffb060"),.8,2.4);g.sit=false;G.audio.play("roll");await q.wait(1.)
	await q.say(["golem|KEEP IT DOWN.","you|What do you want me to keep down?","golem|KEEP IT DOWN. KEEP IT DOWN.","|It isn't talking to you. Somebody gave it this order long ago, and it's the only thing it can say."]);q.scene_off()
	var way:=[walkable("g5"),walkable("wall"),walkable("low")];var E:=[];for p in[way[0],way[1],way[1]+Vector3(3,0,4)]:E.append(G.spawn("boulderback",p,{"awake":false}))
	q.obj("Walk behind the golem while it clears the way. Keep the Boulderbacks off its back.",g);var i:=0;var hit:=1.;var L:=Sneaker.route(g.position,way[0]);g.spd=2.
	while i<3:
		var dt=q.dt();hit-=dt;var e:=G.nearest(g.position,4.2);var near=g.position.distance_to(P.position)<11.
		if e and hit<=0.:
			hit=2.1;g.path.clear();var d=e.position-g.position;g.yaw=atan2(d.x,d.z);g.rig.strike("slam",.45,.12,.5);var e2:=e;G.get_tree().create_timer(.5,false).timeout.connect(func():
				if is_instance_valid(e2) and e2.alive() and is_instance_valid(g):G.audio.play("boom",-4.);G.stage.shake=.1;G.fx.spark(e2.position+Vector3(0,.5,0),24,Color("ffd090"),4.);e2.take(e2.maxhp*.34,g.position,{"quiet":true}))
		elif e==null and near:
			if g.path.is_empty():
				if L.is_empty():
					i+=1
					if i<3:
						L=Sneaker.route(g.position,way[i])
						if i==2:g.rig.strike("slam",.5,.12,.5);await q.wait(.6);G.audio.play("break");G.stage.shake=.2;for p in W.props.duplicate():if is_instance_valid(p) and p.get_meta("n")=="boulder3" and p.position.distance_to(g.position)<9.:G.fx.puff(p.position,22,Color("a8a0b8"));W.drop_prop(p)
						G.ui.pop(g,"Keep it down.")
				else:g.walk([L.pop_front()],2.3)
		elif not near and g.path.size()>0 and e==null:g.path.clear()
		q.note="The golem is waiting for you." if not near else "";q.mk=g;await q.f()
	q.note="";E=E.filter(func(e):return is_instance_valid(e) and e.alive());await q.beat(E)
	q.scene_on();await q.wait(.5);await q.say(["golem|KEEP IT DOWN.","|The way through the Rockfall is open. The golem looks at you for a while. Then it gets in line behind you, like a very large dog."]);g.follow=P;g.path.clear();q.scene_off();G.S.flags["button"]=true;G.S.flags["golem_walk"]=true;G.ui.toast("The golem follows you. Take it back to Threadwell.")
func button()->void:
	var W=G.world;var P:=G.player;var c=W.spot("plaza");var b=golem_here();G.S.flags.erase("golem_walk");var pl=q.npc("weaver","polly",walkable(c+Vector3(-1.6,0,1.8)),.6);var N:=gather([["folk","silas",3.6,2.4],["folk","moss",-3.8,.4],["folk","thea",3.4,-.6]],c);q.obj("Take the golem to Polly in the square.",pl);await q.near(pl,5.);q.scene_on();q.cam(c+Vector3(0,0,2.));b.follow=null;q.walk(b,[walkable(c+Vector3(1.,0,1.5),.9)],3.,false);await q.you_to(walkable(c+Vector3(-.2,0,4.)),pl);var tb:=0.
	while not b.path.is_empty() and tb<4.:tb+=q.dt();await q.f()
	b.position=walkable(c+Vector3(1.,0,1.5),.9);b.path.clear();b.yaw=0.;await q.say(["polly|Oh, look at this big fellow! He's freezing cold. Wait, dear, I have something for you."]);G.fx.rise(b.position,30,Color("ff9080"),.8,2.4);G.audio.play("equip");q.bye(b);b=q.npc("button","button",walkable(c+Vector3(1.,0,1.5)),0.);b.face_you=false;await q.wait(.5)
	await q.say(["polly|There, now he won't be cold anymore. It's only a scarf, but it took us forty yards of wool.","silas|He's made of metal, Polly. He can't be cold.","polly|He sat alone in the dark for years, Silas. That would make anyone cold.","polly|We call him Button, because the little door on his chest looks like one. Do you like your name, dear?","button|KEEP IT DOWN.","|Polly lowers her voice to a whisper.","polly|Oh, of course. Everyone, please! He would like it a little quieter.","moss|For how long?","button|KEEP IT DOWN."]);await q.say(["|So all of Threadwell began to whisper, eight hundred people and their looms. It went on for three days.","|Nobody asked the golem what he really meant. What was he supposed to keep down?"]);q.scene_off();for n in N:n.face_you=true
## the golem walks behind you, on every map, until you bring it to the square
func golem_here()->Npc:
	var P:=G.player;var g=q.npc("tungsten-golem","golem",walkable(P.position-Vector3(sin(P.yaw),0,cos(P.yaw))*2.2,.9),P.yaw);g.follow=P;return g
static var rope_t:ImageTexture
static var rock_t:ImageTexture
static func _rock()->ImageTexture:   ## the stone wall of the shaft
	if rock_t:return rock_t
	var no:=FastNoiseLite.new();no.noise_type=FastNoiseLite.TYPE_CELLULAR;no.frequency=.022;no.cellular_return_type=FastNoiseLite.RETURN_DISTANCE2_SUB;no.cellular_jitter=.9;no.domain_warp_enabled=true;no.domain_warp_amplitude=14.
	var im:=no.get_seamless_image(256,256);im.convert(Image.FORMAT_RGB8)
	for y in 256:for x in 256:
		var v:=im.get_pixel(x,y).r;im.set_pixel(x,y,Color("10183a").lerp(Color("2c3f7c"),smoothstep(.0,.45,v)).lerp(Color("37509a"),smoothstep(.5,1.,v)*.5))
	im.generate_mipmaps();rock_t=ImageTexture.create_from_image(im);return rock_t
static func _twist()->ImageTexture:   ## strands that wind around each other
	if rope_t:return rope_t
	var im:=Image.create(16,24,false,Image.FORMAT_RGB8)
	for y in 24:for x in 16:
		var u:=fposmod(x/16.*1.+y/24.,.5)*2.;var e:=sin((x+.5)/16.*PI);var v:=(.45+.55*sin(u*PI))*(.45+.55*e);im.set_pixel(x,y,Color(v,v*.95,v*.86))
	im.generate_mipmaps();rope_t=ImageTexture.create_from_image(im);return rope_t
# ---------------------------------------------------------------- A Polite Offer
func arrest()->void:
	var W=G.world;var P:=G.player;var f0=W.spot("fire");var c=q.npc("corvin","corvin",walkable(f0+Vector3(1.8,0,.6)),0.);q.obj("Somebody is waiting for you by the fire.",c);await q.use(c,"Talk to the stranger",2.2);q.scene_on()
	await q.say(["corvin|Good evening. You must be the thief everyone is looking for. Please don't run. My name is Corvin Vale, and I only want to talk.","corvin|I'm a Collector, so I work for Queen Maren. I've been following you since Starbrook, because I have an offer for you.","corvin|It's a very good offer. But the last three people I made it to ran away before I had finished. So I have to make sure that you stay.","corvin|I'm truly sorry about this."]);G.audio.play("thud");G.stage.shake=.1;G.ui.fade_c=Color(.03,.03,.06);await q.fade_out(.12);await q.cards(["Then something hits you on the head, and everything goes dark."]);_stash()
func _stash()->void:
	var S:=G.S
	if S.flags.has("stash"):return
	S.flags["stash"]={"weapons":S.weapons.duplicate(true),"wear":S.wear.duplicate(true),"cur":S.cur};var k:Dictionary=S.wear.duplicate();S.weapons=[null,null];S.wear={};for x in["cape","neck","ring1","ring2","ring"]:if k.has(x):S.wear[x]=k[x]
	G.player.refresh()
func _unstash()->void:
	var S:=G.S
	if not S.flags.has("stash"):return
	var s:Dictionary=S.flags.stash;var n:Dictionary=S.wear;S.weapons=s.weapons;S.wear=s.wear;S.cur=int(s.cur)
	for k in n:if not S.wear.has(k):S.wear[k]=n[k]
	S.flags.erase("stash");G.player.refresh()
func cell()->void:
	var W=G.world;var P:=G.player;_stash();q.scene_on();G.ui.fade_=1.;var c0:=walkable("cell");P.position=c0;P.rig.want_kneel=true;await q.wait(.4);await q.fade_in(1.);await q.say(["|You wake up in a prison cell. It's clean, and somebody has folded the blanket for you.","|Your weapons and your armor are gone. There's a note instead: \"I'm sorry about your head. Let's talk when you feel better. Corvin Vale\""]);P.rig.want_kneel=false;q.scene_off()
	var sp:=[null];var A:=[[W.spot("bed"),"Look under the bed",func():
		P.rig.play("free_reach",1.);G.ui.toast("There's a spoon under the bed. Somebody has sharpened it.");G.audio.play("find");G.fx.rise(P.position+Vector3(0,.8,0),10,Color("e8eef8"),.3,.6)
		if W.leafs.has("cell"):var s=G.fx.model("spoon",1.6);sp[0]=s;q.temp.append(s)],[W.spot("wall"),"Read the wall",func():G.ui.toast("Somebody scratched words into the stone: \"The lock is old. Use the spoon.\"");G.audio.play("find")]]
	q.every(func(_d):if is_instance_valid(sp[0]):sp[0].position=P.position+Vector3(sin(P.rig.shown_yaw)*.34,.86,cos(P.rig.shown_yaw)*.34)+Vector3(cos(P.rig.shown_yaw),0,-sin(P.rig.shown_yaw))*.2;sp[0].rotation=Vector3(.5,P.rig.shown_yaw,0))
	q.obj("Look around the cell.");await q.each(A,"Looked at",2.)
	var d:=W.spot("cdoor");q.obj("Unlock the door with the spoon.",d);await q.use(d,"Pick the lock with the spoon",2.4);q.scene_on();P.face(W.leafs.cell.mid-P.position if W.leafs.has("cell") else Vector3(0,0,1));P.rig.want_kneel=true
	for i in 3:P.rig.play("free_reach",.7);G.audio.play("tick",-2.,.8+.15*i);G.fx.spark(P.position+Vector3(sin(P.yaw)*.6,.8,cos(P.yaw)*.6),4,Color("ffe0a0"),2.,.3);await q.wait(.6)
	P.rig.want_kneel=false;G.audio.play("key");await q.wait(.35);W.swing("cell");await q.wait(.9);q.scene_off()
	if is_instance_valid(sp[0]):sp[0].queue_free()
	var a=q.npc("collector","ga",walkable("hall"),0.);var b2=q.npc("collector","gb",walkable("mid"),0.);var g0=W.spot("gear");q.guards=[Sneaker.new().go(q,a,[W.spot("hall"),W.spot("hall")+Vector3(7,0,-7),W.spot("hall")+Vector3(4,0,5)],5.6),Sneaker.new().go(q,b2,[W.spot("mid"),g0+Vector3(-5,0,4.),W.spot("mid")+Vector3(4,0,9)],5.6)]
	q.obj("Find the red chest with your weapons and armor. Stay out of the guards' light.",g0);var gl=W.glow(g0.x,g0.z,1.6,Color("ffd070"));await q.use(g0,"Open the chest",2.2);q.guards=[];q.scene_on();var ch=W.find("chestp",g0.x,g0.z,3.)
	if ch:P.face(ch.position-P.position)
	P.rig.play("free_reach",1.);await q.wait(.5);G.audio.play("open")
	if ch:var cp:Vector3=ch.position;var cy:=rad_to_deg(ch.rotation.y);W.drop_prop(ch);W.prop("chestpo",cp.x,cp.z,cy,1.,true);G.fx.rise(cp+Vector3(0,.5,0),26,Color("ffe0a0"),.4,1.4)
	await q.say(["|The chest has a tag on it, in very neat handwriting: \"Property of the thief. Please do not touch.\""]);gl.queue_free();q.bye(a);q.bye(b2);_unstash();G.audio.play("equip");P.rig.play("free_hold",1.2);q.scene_off();G.ui.toast("All your things are here. Somebody even cleaned them.");await q.wait(1.2)
func offer()->void:
	_unstash();var W=G.world;var P:=G.player;var c0=W.spot("corvin");var c=q.npc("corvin","corvin",walkable(c0+Vector3(1.6,0,-1.2)),-.8);q.obj("Corvin Vale is waiting for you. The table is set for two.",c);await q.near(c,4.);q.scene_on();await q.you_to(walkable(c0+Vector3(-1.4,0,.6)),c);q.cam(c0)
	await q.say(["corvin|There you are! It took you only four minutes. I put that spoon under the bed, you know. I didn't want you to feel like a prisoner.","corvin|You can leave whenever you like. But you came to my table, so let me tell you what this is about.","corvin|The Queen will forgive you everything. The wisps, the seals, all the magic you carry. This is your pardon, and she has already signed it.","corvin|She asks for one thing. The Void Regent sits in his keep in the Ghostwood and drains the magic out of our land. She wants you to stop him."]);var k=await q.ask([],["She wants me to kill him.","And then I can go home?"])
	await q.say(["corvin|Yes. That's what it means. I don't like saying it, and I won't pretend it's something nicer." if k==0 else "corvin|Then you can go home, and no Collector will ever knock on your door again. You have the Queen's word."])
	await q.say(["|No more posters and no more hiding. You could go back to Starbrook and stay there. And the stars would be safe.","|You take the pardon. It is tied with a blue ribbon."]);q.scene_off();G.S.flags["pardon"]=true
func tea()->void:
	var W=G.world;var P:=G.player;var c0=W.spot("corvin");var c=q.npc("corvin","corvin",walkable(c0+Vector3(1.6,0,-1.2)),-.8);q.scene_on();await q.you_to(walkable(c0+Vector3(-1.4,0,.6)),c);q.cam(c0);await q.wait(.4)
	await q.say(["corvin|Have a cup of tea before you go. It's a long way to the Ghostwood.","corvin|You're wondering how I can work for people who hunt others down. It's a fair question.","corvin|I have a sister, Wren. When she was eleven, she healed a sparrow with her bare hands. She could carry magic, just like you.","corvin|Somebody saw it, and the Crown took her away. They promised me that she can come home when the work is done.","corvin|So I do the work."]);var k=await q.ask([],["How long ago was that?","What if the work is never done?"])
	await q.say(["corvin|Nine years. She writes me letters. Lately, the handwriting doesn't look like hers anymore. I try not to think about it." if k==0 else "corvin|I've asked myself that question every night for nine years. Please don't ask it out loud."]);await q.say(["corvin|If the Regent falls, the magic comes back, and nobody has to collect it anymore. Then she can come home. So good luck, thief. I mean it."]);q.scene_off();G.S.flags["sides_open"]=true;G.ui.banner("Three sides want you","The Collectors, the Voidguard and the Lamplighters each want you to join them. You can pick one side, or none. They're waiting in Threadwell.");await q.wait(2.5)
# ---------------------------------------------------------------- The Loom Mother's Picture
func picture()->void:
	var W=G.world;var P:=G.player
	if not q.passed("pic"):
		q.obj("Find the three torn pieces of the picture.");var A:=[];var L:=["The first piece of a woven picture. It shows the night sky.","The second piece. Two hands are holding something very bright.","The last piece. It shows the face of a young man who is out of breath."]
		for i in 3:
			var p:=walkable("pic%d"%(i+1));var pr=q.prop("page",p,0.,1.3,false);var gl=W.glow(p.x,p.z,1.2,Color("c8a0ff"));A.append([p,"Take the piece",func():W.drop_prop(pr);gl.queue_free();G.audio.play("web");G.ui.toast(L[i]);var E=q.fight([["silkweaver",p+Vector3(5,0,-2)]] if i<2 else [["silkweaver",p+Vector3(5,0,-2)],["silkweaver",p+Vector3(-5,0,-2)]]);q.set_meta("e",E)])
		await q.each(A,"Pieces",2.)
		if q.has_meta("e"):await q.beat(q.get_meta("e"));q.remove_meta("e")
		await q.say(["|The three pieces fit together. They show a young thief who runs through the night with a star in his hands.","|He wears the mark of the Void Regent. So he stole a star right out of the sky. No wonder it's getting dark."]);q.mark_here("pic","start")
	q.obj("Somebody at the big loom has stopped weaving.","boss");await q.boss("loom-mother","boss",{"say":["loom|I am the Loom Mother, and I weave what really happened. I tore up this picture so that nobody would misunderstand it.","loom|Now you've sewn it back together. You see a thief stealing a star, and that's exactly the mistake I was afraid of."],"at_half":"Her nets come faster now. Step aside when she throws one!"});q.won("m3a");q.scene_on()
	await q.say(["loom|You think that he is running away with the star. Look again, child.","loom|Look at the place he is running to."]);q.key_half(3,"l");await q.wait(2.);await q.say(["|You look again. He's running toward a deep, black hole in the ground. But why would a thief bring a star there?"]);q.scene_off()
# ---------------------------------------------------------------- The Warden's Doors
func doors()->void:
	var W=G.world;var P:=G.player;var D:=[[-24.,1.1],[3.4,.1],[25.8,1.5]];var B:=[]
	if not q.passed("doors"):
		for d in D:
			var L:=[];var n_:="wd%d"%B.size()   # two big barred doors with a lock, and fixed bars beside them
			W.leaf(n_+"a","doorbar",d[0],d[1]-2.32,-90.,1.35,105.,false);W.leaf(n_+"b","doorbar",d[0],d[1]+2.32,90.,1.35,-105.,false)
			for u in[-1,1]:for k in 2:var pz:float=d[1]+u*(3.3+k*1.9);if W.raw(d[0],pz-u*.8)<0.:L.append(q.prop("barsw",Vector3(d[0],0,pz),90.,1.,true))
			B.append(L)
		q.obj("Go into the first hall.","h1");await q.near("h1",6.);var b:Boss=G.spawn("tungsten-warden",walkable("h1")+Vector3(3,0,0),{"lv":G.lv()});b.immune=true;b.dmgv*=.45;q.scene_on();q.cam(b);await q.wait(.8);await q.say(["|This is the Tungsten Warden. It has guarded these halls for longer than anyone can remember, and it keeps every door locked.","|Your weapon can't even scratch it. But when it hits the ground, the whole hall shakes, and so do the locks."]);q.scene_off();b.begin();G.no_exit=true;G.arena=Vector3.INF;b.mt=3.
		for i in 3:
			var at:=Vector3(D[i][0],0,D[i][1]);var seen:={};q.set_meta("bot",func(P2,I,bt)->bool:
				if bt.danger(P2.position)!=null or P2.position.distance_to(at)<7.:return false
				var v=G.world.path_dir(P2.position,at-Vector3(4.,0,0));I.fake_move=Vector2(v.x,v.z);return true)
			q.obj("Make it hit the ground close to the locked door. Jump over the wave, or dash through it.",at);var open:=[false]
			while not open[0]:
				q.note="Doors: %d of 3"%i
				if b.mt>4.5:b.mt=4.5
				for h in G.fx.haz:
					if h.o.k=="wave" and h.o.get("src")==b and not seen.has(h):
						seen[h]=true
						if Vector2(h.o.pos.x-at.x,h.o.pos.z-at.z).length()<9.5:open[0]=true
						else:G.ui.toast("The door rattles. The Warden has to hit the ground closer to it.")
				if b.position.distance_to(P.position)>24. and not b.in_mech:b.position=walkable(P.position+Vector3(-7,0,0),b.rad);G.fx.puff(b.position,20,Color("a8a0b8"))
				b.home=P.position
				if b.st in["home","idle"]:b.st="chase"
				await q.f()
			await q.wait(.45);G.audio.play("break");G.stage.shake=.22
			G.fx.puff(at,16,Color("c0b8c8"));G.fx.spark(at+Vector3(0,1.1,0),26,Color("ffd090"),4.5);W.swing("wd%da"%i,"open",.7,false);W.swing("wd%db"%i,"",.7,false)
			G.ui.toast(["The first door is open.","The second door is open.","The last door is open."][i])
			if i==0:_beds()
			if i==1:hunter(W.spot("h3")+Vector3(5.5,0,-3.),["|At the far end of the hall stands the pale figure again. It looks at you, and then it's gone."])
		q.remove_meta("bot");q.note="";G.no_exit=false;for h in G.fx.haz:h.cancel()
		G.audio.boss(false);G.ui.boss_bar(null);G.boss=null;G.enemies.erase(b);G.fx.puff(b.position,40,Color("a8a0b8"));b.queue_free();q.mark_here("doors","h3")
	q.obj("The Warden has gone ahead to the last room.","boss");q.every(func(_d):if G.boss and is_instance_valid(G.boss) and G.boss.alive() and randf()<(.25 if G.boss.hp>G.boss.maxhp*.5 else .55):G.fx.rise(G.boss.position+Vector3(0,.6,0),1,Color("ffc060"),1.1,2.6));await q.boss("tungsten-warden","boss",{"r":9.,"say":["|The Warden is standing in front of the last door. The falling doors have cracked its armor, and light shines through.","|This time you can hurt it. But it still won't let you pass."],"at_half":"Now it sends three waves at a time!"});q.won("m3b");q.scene_on();await q.say(["|The Warden sits down slowly, like someone at the end of a very long day.","|The other half of the key is in its hand. It held on so tight that the metal is bent."]);q.key_half(3,"r");await q.wait(2.);q.scene_off()
func _beds()->void:
	var W=G.world;var r=q.run;var seen:=[false];var at=W.spot("beds")+Vector3(0,0,1.);Fill.use(at,"Read the letters",func():
		if not seen[0]:seen[0]=true;G.ui.say([["","Row after row of empty beds, all neatly made. On every pillow lies a letter."],["","\"Thank you for giving some of your magic. It bought us one more night. Sleep well, and go home safely tomorrow. A.\""],["","Every letter carries the Regent's mark, and he signed them all by hand."]]),2.4,func():return q.run==r and not seen[0])
# ---------------------------------------------------------------- Skyrend's Chain
func skyrend()->void:
	var W=G.world;var P:=G.player
	if not q.passed("E"):q.obj("Find Skyrend. Rest at a fire if you pass one.","E");await q.near("E",4.);q.mark_here("E","E")
	G.ui.toast("A chain as thick as a tree leads into the dark. It's pulled so tight that it hums.");q.obj("Follow the chain.","Z");await q.boss("skyrend","Z",{"r":9.5,"say":["|This is Skyrend, the Great Wyvern. One end of the chain is around its neck, and the other end is fixed to the black seal.","|It pulls with all its strength. Its claws have dug deep lines into the rock, as if it had been pulling for years."],"at_half":"The chain hums higher and higher!"});q.won("b3")
	var seal=W.find("seal",W.spot("Z").x,W.spot("Z").z,20.);var sp:Vector3=seal.position if seal else W.spot("Z");q.scene_on();await q.say(["|The great wyvern lays its head down, and the chain goes loose.","|Then the seal begins to move."]);G.stage.shake=.2;G.audio.play("roll");await q.wait(1.);await q.say(["|It rises by itself, like a lid when something underneath pushes it up.","|Skyrend wasn't trying to get free. It was holding the seal shut."]);q.scene_off();q.obj("The seal is bursting. Break it before the whole cave comes down.",sp);await q.use(sp,"Break the seal",2.6);await break_seal(sp,"fire",["|The seal bursts almost before you touch it. Red light shoots past you and up through the rock.","|A little of it stays with you, and it burns."]);await q.wait(.3)
	for i in 5:G.audio.play("roll",-2.);G.stage.shake=.22;await q.wait(.7)
	await q.say(["|The caves shake for a whole hour.","|You sit against the wall and count, because that's what Remy does when she can't sleep. It helps a little."]);q.scene_off();G.S.flags["b3_done"]=true;await q.fade_out(.5);_home.call_deferred()
func _home()->void:G.go("threadwell","south")
func dark()->void:
	var W=G.world;var P:=G.player;q.scene_on();G.ui.fade_=1.;G.audio.scene("quiet");var c=W.spot("plaza");P.warp(walkable(c+Vector3(0,0,8)));P.yaw=PI;q.tint=Color(.60,.62,.88)
	var N:=gather([["weaver","polly",-1.6,1.6],["button","button",1.9,.6],["folk","silas",3.6,2.4],["folk","thea",-4.2,2.4],["folk","moss",-3.4,-1.4],["folk","hem",4.6,-.6]],c);await q.fade_in(1.2);q.cam(c+Vector3(0,0,2));await q.you_to(c+Vector3(0,0,5));await q.say(["polly|Every lamp in the city is burning again! We all ran to the gate to tell you the good news.","polly|And then we looked up at the sky.","silas|Half of the stars are gone. Not just one, like the last two times. Half of them!","hem|They went out from one side to the other, as if somebody had pulled a curtain across the sky."]);await q.wait(.6);await q.say(["button|KEEP IT DOWN.","|This time nobody whispers. They all look at the golem with his scarf.","|He isn't looking at them. He is looking at the ground, as if there was something under it.","polly|It has to be the Regent, dear. He used to take our magic, and now he's taking the stars. Please go to his keep and stop him."]);await q.fade_out(.8);G.audio.scene("");q.scene_off();await q.f();G.ui.fade_=0.;q.tint=Color.WHITE;G.ui.toast("The way to the Ghostwood is open, through the Warden's Halls.")
