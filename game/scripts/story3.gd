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
		q.obj("Climb down the ropes at the top of the shaft.","hole1");await q.use("hole1","Climb down",2.2);q.scene_on();P.face(Vector3(0,0,-1));await q.say(["|Three ropes hang down into a deep, dark hole. The road winds all the way around the shaft, but the ropes go straight down.","|The people of Threadwell climb them every day, and they never look down."]);await _over("hole1");await _climb(1,16);q.mark_here("half","land1")
	P.warp(walkable("land1"));await q.fade_in(.5);var E=q.fight([["silkweaver",W.spot("land1")+Vector3(4,0,3)],["silkweaver",W.spot("land1")+Vector3(-4,0,4)]]);q.obj("The Silkweavers are cutting the ropes! Drive them off this ledge.");await q.beat(E);await q.wait(.5)
	q.obj("There's a second hole on this ledge. Climb down the next ropes.","hole2");await q.use("hole2","Climb down",2.2);await _over("hole2");await _climb(2,22);P.warp(walkable("land2"));await q.fade_in(.6);q.obj("Look at the wall at the bottom.","bottom");await q.use(W.spot("bottom")+Vector3(1.5,0,-1.),"Read the marks",2.4)
	await q.say(["|The rock down here was cut smooth by hand. This is the workshop where the black seals were made. The benches are still standing.","|The walls are covered in writing. It starts with one person's careful plans. Later there are many hands, and the letters get more and more hurried.","|The people who made these seals were running out of time. But what were they so afraid of?"])
func _over(s:String)->void:   ## over the rim, and down into the dark
	var W=G.world;var P:=G.player;q.scene_on();var h=W.find("shafthole",W.spot(s).x,W.spot(s).z,6.)
	if h==null:return
	var so:Variant=h.get_meta("solid") if h.has_meta("solid") else null
	if so:so.on=false
	var a:=P.position;var b:Vector3=h.position+Vector3(0,0,.35);var t:=0.;P.locked=true;P.yaw=PI;P.rig.yaw=PI;P.rig.play("free_climb",.9,true);q.cam(b)
	while t<1.5:
		t+=q.dt();var u:=smoothstep(0.,.6,t);P.position=Vector3(lerpf(a.x,b.x,u),-2.2*smoothstep(.6,1.6,t),lerpf(a.z,b.z,u));P.vel=Vector3.ZERO
		if t>1.15 and G.ui.fade_<=0.:q.fade_out(.35)
		await q.f()
	P.position.y=0.
	if so:so.on=true
## three ropes. The red ones are about to fall. The second part goes on where the first one ended: faster, and with less time to jump
func _climb(part:int,n:int)->void:
	var P:=G.player;var W=G.world;var I:=G.input;q.scene_on();G.ui.fade_=1.;var o:=Vector3(0,0,-W.h_() -60.) if W.has_method("h_") else Vector3(0,0,-190.);P.position=o;P.yaw=PI;P.rig.settle();var node:=Node3D.new();G.stage.vp.add_child(node);q.temp.append(node);var X:=[-2.6,0.,2.6];var R:=[]
	var mk:=func()->MeshInstance3D:var m:=MeshInstance3D.new();var b:=QuadMesh.new();b.size=Vector2(.17,26.);m.mesh=b;var mt:=StandardMaterial3D.new();mt.shading_mode=BaseMaterial3D.SHADING_MODE_UNSHADED;mt.cull_mode=BaseMaterial3D.CULL_DISABLED;mt.albedo_color=Color("f0e4c4");mt.albedo_texture=_twist();mt.uv1_scale=Vector3(1,90,1);m.material_override=mt;m.cast_shadow=GeometryInstance3D.SHADOW_CASTING_SETTING_OFF;node.add_child(m);return m
	var pane:=func(z:float,c:Color,tex:Texture2D)->StandardMaterial3D:
		var m:=MeshInstance3D.new();var b:=QuadMesh.new();b.size=Vector2(60,40);m.mesh=b;var mt:=StandardMaterial3D.new();mt.shading_mode=BaseMaterial3D.SHADING_MODE_UNSHADED;mt.albedo_color=c
		if tex:mt.albedo_texture=tex;mt.uv1_scale=Vector3(6,4,1)
		else:mt.transparency=BaseMaterial3D.TRANSPARENCY_ALPHA
		m.material_override=mt;m.cast_shadow=GeometryInstance3D.SHADOW_CASTING_SETTING_OFF;m.position=o+Vector3(0,0,z);node.add_child(m);return mt
	var wm:StandardMaterial3D=pane.call(-9.,Color(.62,.66,.8),_rock());pane.call(-5.6,Color(.02,.03,.09,.55),null)
	# the walls of the shaft: rock in layers on both sides, near ones and, darker, far ones. They go by without an end
	var deep0:=0. if part==1 else .5;var walls:=[];var last_:=[-1];var pick:=func(pr:float)->String:
		var k:int=last_[0]
		while k==last_[0]:k=([3,0,1,4,3] if pr<.3 else [0,1,2,4,1] if pr<.65 else [2,2,0,2,4])[randi()%5]
		last_[0]=k;return "shaftw%d"%k
	var H:=5.7;var LX:=[5.,3.,10.4]
	for far in 3:for sd in[-1.,1.]:for k in 5:
		var s:=G.fx.model(pick.call(deep0),1.);s.reparent(node);s.scale=Vector3(sd,1,1)*Bank.U*(.92 if far==1 else 1.);s.position=o+Vector3(sd*(LX[far]+randf()*.5),(k-2)*H*(.9 if far==1 else 1.),[-2.2,-6.6,-2.5][far]);walls.append([s,sd,far])
	var ghost:=[];for x in X:var g_:MeshInstance3D=mk.call();g_.material_override.albedo_color=Color(.85,.88,1.,.20);g_.material_override.transparency=BaseMaterial3D.TRANSPARENCY_ALPHA;g_.position=o+Vector3(x,2.,-.22);g_.visible=false;ghost.append(g_)
	var ar:=[];for i in 2:var a_:=G.fx.arrow();a_.reparent(node);ar.append(a_)
	for x in X:var m:MeshInstance3D=mk.call();m.position=o+Vector3(x,2.,-.16);R.append({"m":m,"st":0,"t":0.,"w":1.})
	var sp:=[];for i in 3:var a:=Npc.new().setup("silkweaver","sw",o+Vector3(X[i],7.4,-.1),0.);a.rig.scale*=.8;a.face_you=false;a.visible=false;node.add_child(a);sp.append(a)
	G.stage.focus=o+Vector3(0,1.,0);q.cam(o+Vector3(0,1.4,0),20.);var at:=1;P.position.x=o.x;P.locked=true;P.rig.play("free_climb",.9,true);G.stage.show.modulate=DEEP;var sky=G.stage.sky_mat.get_shader_parameter("sky");G.stage.sky_mat.set_shader_parameter("sky",0.);W.visible=false;await q.fade_in(.5)
	G.no_exit=true;q.scene_off();P.locked=true;q.cam(o+Vector3(0,1.4,0),20.);P.rig.play("free_climb",.9,true)
	q.obj("Jump to another rope with %s before yours falls. The red ones are about to go."%I.name("move"));var left:=n;var falls:=0;var cd:=1.6;var done_:=0;var was:=0.;var jump:=1.;var fx0:=0.;var v:=2.6;var ez:=1.-.16*mini(3,int(q.ck.get("lost",0)));var foot:MeshInstance3D=null;var end_:=0.;var step_:=0.
	while left>0 or end_<1.:
		var dt=q.dt();var pr:=clampf(deep0+.5*(1.-left/float(n)),0.,1.)*ez;q.note="Ropes to go: %d"%maxi(0,left);cd-=dt;v=lerpf(v,lerpf(2.6,7.,pr) if left>0 else 1.2,dt*1.5);G.stage.show.modulate=DEEP.lerp(Color(.44,.46,.62),pr)
		P.rig.act_len=lerpf(.9,.5,pr)
		if left<=0:   # the floor comes up
			if foot==null:foot=G.fx.model("shaftend",1.);foot.reparent(node);foot.position=o+Vector3(0,-9.5,-1.4)
			end_+=dt/2.;foot.position.y=o.y+lerpf(-9.5,-.5,1.-pow(1.-minf(1.,end_),2.))
		wm.uv1_offset.y+=dt*v*.055
		for q_ in walls:
			var s:MeshInstance3D=q_[0];var hh:=H*(.9 if q_[2]==1 else 1.);s.position.y+=dt*v*(.8 if q_[2]==1 else 1.5)
			if s.position.y>o.y+hh*2.5:s.position.y-=hh*5.;s.mesh=Bank.mesh([["prop/"+pick.call(pr),"a"]],false);s.position.x=o.x+q_[1]*(LX[q_[2]]+randf()*.5)
		for i in 2:
			var to_:=at+(1 if i else -1);var ok_:bool=left>0 and to_>=0 and to_<3 and R[to_].st<2 and jump>=1.;ar[i].visible=ok_;ar[i].transform=Transform3D(Basis(Vector3(0,1 if i==0 else -1,0),Vector3(0,0,1),Vector3(1 if i else -1,0,0)).scaled(Vector3.ONE*.8),o+Vector3(X[at]+(1. if i else -1.)*(1.05+.12*sin(G.now*6.)),1.1,.3));ar[i].set_instance_shader_parameter("al",.9 if R[at].st==1 else .45)
		if cd<=0. and left>0:
			var free:=[];for i in 3:if R[i].st==0:free.append(i)
			if free.size()==3:
				var red:=[at if randf()<.62 else free[randi()%3]]
				if pr>.62 and left>1 and randf()<.75:   # two at once: there is always one rope left, and always time to get there
					var o_:=[0,1,2].filter(func(k):return k!=red[0]);red.append(o_[randi()%2])
				var safe:=[0,1,2].filter(func(k):return not red.has(k));var far_:=99;for k in safe:far_=mini(far_,absi(k-at))
				for i in red:R[i].st=1;R[i].t=0.;R[i].w=lerpf(1.45,.72,pr)+(.5 if done_<=3 and part==1 else 0.)+(.24 if far_>1 else 0.);sp[i].visible=true;sp[i].rig.strike("slam",R[i].w*.8,.2,.4)
				cd=lerpf(1.5,.55,pr);done_+=1
		for i in 3:
			var r:Dictionary=R[i];var m:MeshInstance3D=r.m;r.t+=dt
			if r.st==1:
				m.material_override.albedo_color=Color("f0e4c4").lerp(Color("ff4a28"),minf(1.,r.t/.18));m.position.x=o.x+X[i]+sin(r.t*44.)*.05*r.t
				if r.t>=r.w:
					r.st=2;r.t=0.;left-=1;G.audio.play("cut",-4.)
					if at==i and jump>=1.:
						falls+=1;G.audio.play("hurt");G.stage.shake=.12;P.hp=maxf(1.,P.hp-P.maxhp*.18);G.ui.num(P,"-%d"%int(P.maxhp*.18),Color("ff8070"));var to:=(i+1)%3 if R[(i+1)%3].st==0 else (i+2)%3;fx0=P.position.x;at=to;jump=0.;P.rig.hit(Vector3(0,0,1));if R[to].st!=0:R[to].st=0;R[to].t=0.
						if falls>=4:G.no_exit=false;P.locked=false;W.visible=true;G.stage.sky_mat.set_shader_parameter("sky",sky);G.stage.show.modulate=Color.WHITE;await q.again("You lost your grip and fell the rest of the way. Try again.")
			elif r.st==2:
				m.position.y-=dt*16.*(1.+r.t*3.)
				ghost[i].visible=true
				if r.t>.42:   # the next one drops down from above
					sp[i].visible=false;m.material_override.albedo_color=Color("f0e4c4");m.position.x=o.x+X[i];m.position.y=o.y+2.+26.*pow(1.-minf(1.,(r.t-.42)/.28),2.);if r.t>=.70:r.st=0;m.position.y=o.y+2.;ghost[i].visible=false
			else:m.position.x=o.x+X[i]
		var mx:=I.move().x
		if G.in_test and jump>=1. and R[at].st==1:
			mx=0.;for k in 3:if R[k].st==0:mx=signf(k-at)
		if absf(mx)>.5 and absf(was)<=.5 and jump>=1. and left>0:var to:=clampi(at+int(signf(mx)),0,2);if to!=at and R[to].st<2:fx0=P.position.x;at=to;jump=0.;G.audio.play("dodge",-6.)
		was=mx if not G.in_test else 0.
		jump=minf(1.,jump+dt/.24);P.position.x=lerpf(fx0,o.x+X[at],jump*jump*(3.-2.*jump));P.position.y=sin(jump*PI)*.35;P.position.z=o.z;P.yaw=PI;P.rig.yaw=PI
		await q.f()
	q.note="";await q.fade_out(.4);G.no_exit=false;W.visible=true;G.stage.sky_mat.set_shader_parameter("sky",sky);P.rig.stop();P.locked=false;P.position.y=0.;q.temp.erase(node);node.queue_free();q.scene_off();G.stage.show.modulate=Color.WHITE
# ---------------------------------------------------------------- Good as New
func golem()->void:
	var W=G.world;var P:=G.player;var at:=walkable("golem");var g=q.npc("tungsten-golem","golem",at,.3);g.sit=true;g.face_you=false
	if not q.passed("parts"):await _parts(g)
	g.sit=false;await _clear(g)
func _parts(g:Npc)->void:
	var W=G.world;var P:=G.player;q.obj("Look at the broken golem.",g);await q.use(g,"Look at it",2.6);await q.say(["|A huge golem made of tungsten is sitting in the rubble, with its hands in its lap. Its light has gone out.","|The tunnel behind it is blocked, and there are Boulderbacks inside. You need somebody as strong as this golem to get through.","|Three of its parts are missing. They must be somewhere nearby."])
	var A:=[];var names:=["a winding key as long as your arm","one iron finger","a small round door, for the chest"];var got:=[0]
	for i in 3:
		var s:="p%d"%(i+1);var p:=walkable(s);var pr=q.prop(["bucket","spool","jar0"][i],p,20.,.9,false);var gl=W.glow(p.x,p.z,1.3,Color("ffd070"));A.append([p,"Pick it up",func():W.drop_prop(pr);gl.queue_free();got[0]+=1;G.audio.play("find");G.ui.toast("You have found %s."%names[i])])
	q.obj("Find three missing parts for the golem.");await q.each(A,"Parts",2.);q.obj("Put the golem back together.",g);await q.use(g,"Put it together",2.6);q.scene_on();P.face(g.position-P.position);P.rig.play("free_give",1.2);G.audio.play("craft");await q.wait(1.);G.audio.play("clang");await q.wait(.5);G.fx.rise(g.position,40,Color("ffb060"),.8,2.4);g.sit=false;G.audio.play("roll");await q.wait(1.)
	await q.say(["golem|KEEP IT DOWN.","you|What do you want me to keep down?","golem|KEEP IT DOWN. KEEP IT DOWN.","|It isn't talking to you. Somebody gave it this order long ago, and it's the only thing it can say."]);q.scene_off();q.mark_here("parts","golem")
func _clear(g:Npc)->void:
	var W=G.world;var P:=G.player
	var wl:Vector3=W.spot("rockw");var way:=[walkable("g5"),walkable(wl+Vector3(0,0,-3.),1.),walkable("low")];var E:=[];for p in[way[0],way[1],way[1]+Vector3(3,0,-3)]:E.append(G.spawn("boulderback",p,{"awake":false}))
	q.obj("Walk behind the golem while it clears the way. Keep the Boulderbacks off its back.",g);var i:=0;var hit:=1.;var L:=Sneaker.route(g.position,way[0]);g.spd=2.
	while i<3:
		var dt=q.dt();hit-=dt;var e:=G.nearest(g.position,6.5);var near=g.position.distance_to(P.position)<11.
		if e:
			var d:Vector3=e.position-g.position;d.y=0.
			if d.length()>2.7+e.rad:
				if hit<=0. and g.path.is_empty():g.walk(Sneaker.route(g.position,e.position-d.normalized()*1.6),3.4)   # it goes up to them
				elif not g.path.is_empty() and randf()<dt*3.:g.path.clear()
			elif hit<=0.:hit=2.4;g.path.clear();g.yaw=atan2(d.x,d.z);_fling(g,e)
		elif near:
			if g.path.is_empty() and hit<=0.:
				if L.is_empty():
					i+=1
					if i==2:await _smash(g,wl);E.append(G.spawn("boulderback",wl+Vector3(0,0,4.),{"awake":true}))
					if i<3:L=Sneaker.route(g.position,way[i]);G.ui.pop(g,"Keep it down.")
				else:g.walk([L.pop_front()],2.3)
		elif g.path.size()>0:g.path.clear()
		q.note="The golem is waiting for you." if not near else "";q.mk=g;await q.f()
	q.note="";E=E.filter(func(e):return is_instance_valid(e) and e.alive());await q.beat(E)
	q.scene_on();await q.wait(.5);await q.say(["golem|KEEP IT DOWN.","|The way through the Rockfall is open. The golem looks at you for a while. Then it gets in line behind you, like a very large dog."]);g.follow=P;g.path.clear();q.scene_off();G.S.flags["button"]=true;G.S.flags["golem_walk"]=true;G.ui.toast("The golem follows you. Take it back to Threadwell.")
## it grabs an enemy and throws it
func _fling(g:Npc,e:Enemy)->void:
	g.rig.strike("throw",.42,.14,.5);e.stun=maxf(e.stun,.5);await q.wait(.45)
	if not is_instance_valid(e) or not e.alive() or not is_instance_valid(g):return
	var u:Vector3=e.position-g.position;u.y=0.;u=u.normalized().rotated(Vector3.UP,randf_range(-.5,.5));var W=G.world;var a:=e.position;var b:Vector3=W.slide(a,Vector2(u.x,u.z)*4.6,e.rad);G.audio.play("clang",-4.);var t:=0.
	while t<.55 and is_instance_valid(e) and e.alive():
		t+=q.dt();e.stun=maxf(e.stun,.8);var k:=minf(1.,t/.55);e.position=a.lerp(b,k)+Vector3(0,sin(k*PI)*1.9,0);e.rig.rotation.z=sin(k*PI)*.9;await q.f()
	if is_instance_valid(e):e.position.y=0.;e.rig.rotation.z=0.
	if is_instance_valid(e) and e.alive():G.audio.play("boom",-4.);G.stage.shake=.12;G.fx.puff(e.position,18,Color("a8a0b8"));G.fx.spark(e.position+Vector3(0,.4,0),24,Color("ffd090"),4.);e.take(e.maxhp*.34,g.position,{"quiet":true})
## three blows, and the way is open. Then the roof comes down, and it holds it up for you
func _smash(g:Npc,at:Vector3)->void:
	var W=G.world;var P:=G.player;var w:MeshInstance3D=W.find("rockwall0",at.x,at.z,4.);q.scene_on();g.path.clear();q.cam(at+Vector3(0,0,-1.4));await q.you_to(walkable(at+Vector3(-2.6,0,-5.4)),at);g.walk([walkable(at+Vector3(0,0,-2.4),.8)],2.6)
	var tt:=0.
	while not g.path.is_empty() and tt<3.:tt+=q.dt();await q.f()
	for k in 3:
		g.yaw=0.;g.rig.strike("slam",.55,.12,.45);await q.wait(.6);G.audio.play("boom");G.stage.shake=.16+.06*k;G.fx.puff(at+Vector3(0,.4,-.8),30,Color("a8a0b8"));G.fx.spark(at+Vector3(0,1.4,-.8),40,Color("c8c0d8"),6.,.8,Vector3(0,2,-2),4.)
		if w:W.drop_prop(w)
		if k<2:w=W.prop("rockwall%d"%(k+1),at.x,at.z,0.,1.,true)
		else:_bits(at)
		await q.wait(.75)
	G.audio.play("break");await q.wait(.4)
	# a last big rock falls, right where you stand
	var ro:=G.fx.model("boulder3",2.2);q.temp.append(ro);var top:=P.position+Vector3(0,7.,0);ro.position=top;G.audio.play("roll");G.stage.shake=.1;P.rig.want_kneel=true;P.face(g.position-P.position);g.position=walkable(P.position+Vector3(.9,0,.5),.5);g.yaw=atan2(P.position.x-g.position.x,P.position.z-g.position.z)+.6;g.rig.strike("roar",.3,.2,2.);var t:=0.
	while t<.5:t+=q.dt();ro.position=g.position+Vector3(-.2,lerpf(8.,3.1,minf(1.,t/.5)),0);await q.f()
	G.audio.play("clang");G.stage.shake=.22;G.fx.puff(ro.position,20,Color("a8a0b8"));await q.wait(.9);G.audio.play("break");_bits(ro.position);q.temp.erase(ro);ro.queue_free();await q.wait(.5);P.rig.want_kneel=false
	await q.say(["|A big rock comes down from the roof, right above you. The golem catches it with both hands and crushes it.","golem|KEEP IT DOWN."]);q.scene_off()
func _bits(at:Vector3)->void:   ## pieces that fly off and lie down
	var L:=[]
	for k in 12:
		var m:=G.fx.model("boulder3",randf_range(.25,.6));q.temp.append(m);m.position=at+Vector3(randf_range(-2,2),randf_range(.4,1.6),0);L.append([m,Vector3(randf_range(-4,4),randf_range(3,6),randf_range(-2.5,3.5))])
	var t:=[0.];q.every(func(dt):
		t[0]+=dt
		if t[0]>2.6:return
		for p in L:
			if not is_instance_valid(p[0]):continue
			p[1].y-=14.*dt;p[0].position+=p[1]*dt;p[0].rotation+=Vector3(3,1,2)*dt
			if p[0].position.y<0.:p[0].position.y=0.;p[1]=Vector3(p[1].x*.4,-p[1].y*.3,p[1].z*.4)
			if t[0]>1.8:p[0].scale*=maxf(0.,1.-dt*5.))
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
	await q.say(["corvin|Good evening. You must be the thief everyone is looking for. Please don't run. My name is Corvin Vale, and I only want to talk.","corvin|I'm a Collector, so I work for Queen Maren. I've been following you since Starbrook, because I have an offer for you.","corvin|The Queen ordered me to arrest you. But I need your help, so I'm going to do this my own way.","corvin|I can't let you walk away before you've heard me out. I'm sorry about this."]);G.audio.play("thud");G.stage.shake=.1;G.ui.fade_c=Color(.03,.03,.06);await q.fade_out(.12);await q.cards(["Then something hits you on the head, and everything goes dark."]);_stash()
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
	await q.say(["corvin|You got out in four minutes! I hid that spoon for you. My orders were to lock you up, and nobody said that I had to do it well.","corvin|Now I can tell the Queen that you escaped. But first, please hear what she's offering.","corvin|The Queen will forgive you everything. The wisps, the seals, all the magic you carry. This is your pardon, and she has already signed it.","corvin|She asks for one thing. The Void Regent sits in his keep in the Ghostwood and drains the magic out of our land. She wants you to stop him."]);var k=await q.ask([],["She wants me to kill him.","And then I can go home?"])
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
	q.obj("Somebody at the big loom has stopped weaving.","boss");await q.boss("loom-mother","boss",{"stay":"loom","say":["loom|I am the Loom Mother, and I weave what really happened. I tore up this picture so that nobody would misunderstand it.","loom|Now you've sewn it back together. You see a thief stealing a star, and that's exactly the mistake I was afraid of."],"at_half":"Her nets come faster now. Step aside when she throws one!"});q.won("m3a");q.scene_on()
	await q.say(["loom|You think that he is running away with the star. Look again, child.","loom|Look at the place he is running to. And take the key. You'll need it down there."]);await q.key_drop(3,"l",q.fell,"Pick up the half of the black key.");await q.wait(1.8);q.scene_on();await q.say(["|You look again. He's running toward a deep, black hole in the ground. But why would a thief bring a star there?"]);q.scene_off()
# ---------------------------------------------------------------- The Warden's Doors
func doors()->void:
	var W=G.world;var P:=G.player;var D:=[[-24.,1.1],[3.4,.1],[25.8,1.5]];var B:=[]
	if not q.passed("doors"):
		for d in D:
			var L:=[];var n_:="wd%d"%B.size()   # two big barred doors with a lock, and fixed bars beside them
			W.leaf(n_+"a","doorbar",d[0],d[1]-2.32,-90.,1.35,105.,false);W.leaf(n_+"b","doorbar",d[0],d[1]+2.32,90.,1.35,-105.,false)
			for u in[-1,1]:for k in 2:var pz:float=d[1]+u*(3.3+k*1.9);if W.raw(d[0],pz-u*.8)<0.:L.append(q.prop("barsw",Vector3(d[0],0,pz),90.,1.,true))
			B.append(L)
		q.obj("Go into the first hall.","h1");await q.near("h1",6.);var b:Boss=G.spawn("tungsten-warden",walkable("h1")+Vector3(3,0,0),{"lv":G.lv()});b.immune=true;b.dmgv*=.45;q.scene_on();q.cam(b);await q.wait(.8);await q.say(["|This is the Tungsten Warden. It has guarded these halls for longer than anyone can remember, and it keeps every door locked.","|Your weapon can't even scratch it. But when it hits the ground, the whole hall shakes, and so do the locks."]);q.scene_off();b.begin();_cracks(b);G.no_exit=true;G.arena=Vector3.INF;b.mt=3.
		for i in 3:
			var at:=Vector3(D[i][0],0,D[i][1]);var seen:={};q.set_meta("bot",func(P2,I,bt)->bool:
				if bt.danger(P2.position)!=null or P2.position.distance_to(at)<7.:return false
				var v=G.world.path_dir(P2.position,at-Vector3(4.,0,0));I.fake_move=Vector2(v.x,v.z);return true)
			q.obj("Make it hit the ground close to the locked door. Dash through the wave.",at);var open:=[false]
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
			b.set_meta("crack",[.45,.68,.9][i])
			await q.wait(.45);G.audio.play("break");G.stage.shake=.22
			G.fx.puff(at,16,Color("c0b8c8"));G.fx.spark(at+Vector3(0,1.1,0),26,Color("ffd090"),4.5);W.swing("wd%da"%i,"open",.7,false);W.swing("wd%db"%i,"",.7,false)
			G.ui.toast(["The first door is open.","The second door is open.","The last door is open."][i])
			if i==0:_beds()
			if i==1:hunter(W.spot("h3")+Vector3(5.5,0,-3.),["|At the far end of the hall stands the pale figure again. It looks at you, and then it's gone."])
		q.remove_meta("bot");q.note="";G.no_exit=false;for h in G.fx.haz:h.cancel()
		G.audio.boss(false);G.ui.boss_bar(null);G.boss=null;G.enemies.erase(b);G.fx.puff(b.position,40,Color("a8a0b8"));b.queue_free();q.mark_here("doors","h3")
	q.obj("The Warden has gone ahead to the last room.","boss");q.every(func(d):
		var w:Node=null
		for e in G.enemies:if is_instance_valid(e) and e.slug=="tungsten-warden":w=e   # also while the talk before the fight still runs
		if w==null:return
		if not w.has_meta("crack"):w.set_meta("crack",.9);w.set_meta("crk",.9);w.rig.param("crack",.9);_cracks(w)
		if not w.alive():return
		if w.hp<=w.maxhp*.5:w.set_meta("crack",1.3)
		if randf()<(.25 if w.hp>w.maxhp*.5 else .55)*d*60.:G.fx.rise(w.position+Vector3(0,.6,0),1,Color("ffc060"),1.1,2.6))
	await q.boss("tungsten-warden","boss",{"stay":"warden_","r":9.,"say":["|The Warden is standing in front of the last door. It hit the ground so hard, again and again, that its own armor cracked. Now light shines through.","|This time you can hurt it. But it still won't let you pass."],"at_half":"Now it sends three waves at a time!"});q.won("m3b");q.scene_on();await q.say(["|The Warden sits down slowly, like someone at the end of a very long day.","|It opens its big hand and drops the other half of the key. It held on so tight that the metal is bent."]);await q.key_drop(3,"r",q.fell,"Pick up the half of the black key.");await q.wait(1.8)
func _cracks(w)->void:   # light breaks out of the Warden's armor: more with every door it hits, most below half its health
	var B:=[w]
	q.every(func(d):
		if not is_instance_valid(B[0]):return
		var x:Node=B[0];var c:float=x.get_meta("crk",0.);var to:float=x.get_meta("crack",0.)
		if c<to:c=minf(to,c+d*.35);x.set_meta("crk",c);x.rig.param("crack",c))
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
