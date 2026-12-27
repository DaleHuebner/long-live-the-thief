extends Tale
## The Starfall, and both endings
func quests(quest)->Array:
	q=quest
	return [
	{"id":"p1","title":"Hold On, Longshot","area":6,"first":true,"why":"A Starmetal Colossus is pulling the houses of Longshot into the pit, and there are still people inside.","steps":[
		{"map":"longshot","text":"Beat the Starmetal Colossus before the last house falls.","fn":houses,"empty":true,"quiet":true,"at":"north","way":"Take the stairs below the Queen's last vault, down to Longshot.","stay":"The houses are still falling. You can't leave now."}]},
	{"id":"p2","title":"The Long Way Down","area":6,"give":{"m6":30,"w6":30},"steps":[{"map":"broken_pit","text":"Cross the pit from island to island and find a way to the wall of names.","fn":pit,"at":"i0","quiet":true,"tight":true,"stay":"There's no way back up from here. Keep going down."}]},
	{"id":"p3","title":"Names on the Wall","area":6,"give":{"m6":40,"c6":40},"steps":[{"map":"name_wall","text":"Find the names of the thieves who held the star before Alden.","fn":names,"at":"start","fresh":true}]},
	{"id":"s14","title":"Alden's Letter","area":6,"scene":true,"steps":[{"map":"name_wall","text":"One of the stones behind Alden's name is loose.","fn":letter,"quiet":true}]},
	{"id":"p4","title":"The Hunger","area":6,"steps":[{"map":"dark_island","text":"Find the monster that swallowed the stars.","fn":hunger,"at":"start"}]},
	{"id":"p5","title":"The One Who Went Alone","area":6,"steps":[{"map":"arena_island","text":"The strongest fighter of all time is guarding the last door.","fn":titan,"at":"start"}]},
	{"id":"p6","title":"Keep It or Give It Back","area":6,"give":{"h6":40,"c6":20},"steps":[{"map":"signal_fire","text":"Talk to Remy, and decide what to do with all the magic.","fn":choose,"at":"start"}]},
	{"id":"s15","title":"The Last Quiet Night","area":6,"scene":true,"steps":[{"map":"signal_fire","text":"Sit down by the fire. This is the last quiet night.","fn":night,"quiet":true,"tint":NIGHT,"at":"fire"}]},
	{"id":"p7","title":"Himothy, the Last Star","area":6,"pts":0,"steps":[{"map":"d6","text":"Go down to the bottom of the pit and face the star.","fn":himothy,"way":"Rest and get ready first. Then take both halves of the key to the sealed gate on the Island of the Titan."}]},
	]
func talk()->Dictionary:
	return {
	"seymour":[["","It's a clear night, and there's almost nothing left to look at. I hope you can do something about it, friend."],["p1","I'm Seymour Skye, the lookout. I used to watch the stars. Now I mostly watch the pit, in case something climbs out.","There's a star at the bottom of that pit, and it's hungry. We found it eleven years ago. We told the Queen, and she locked us in."],["p6","So you've decided what to do. I'll write it all down tonight. People should know what really happened here."]],
	"comet":[["p1","That monster dragged my house three feet closer to the edge. I've tied it to a rock now, just to be safe."]],
	"nova":[["p1","I'm Nova. My mother thought it was a pretty name for a star. Nobody told her that a nova is a star that explodes."]],
	"dot":[["p1","I'm Dot, and I draw a map of the sky, with one dot for every star. I used to need the biggest paper in town."],["p4","Some stars came back last night! I've drawn them in again. So the ones that were eaten aren't lost, are they?"]],
	"gale":[["p1","Hold on to something while you talk to me. The wind from the pit is strong tonight, and it always blows down."]],
	"luna":[["p1","We all tie our doors open here. If somebody's house starts to slide, the neighbors have to get in fast."],["p3","So you've read the wall. Each of them held that star for a whole lifetime. And we don't even know most of their names."]],
	"rook":[["p1","I tried to climb down to the bottom once. I got as far as the second island. Then I heard something breathing, and I came home."]],
	"w6a":[["","You came in through the door? The big one? Mom, it's open! The door is open!"]],"w6b":[["","I put a lamp in my window every night, so that nobody gets too close to the edge in the dark."]],"w6c":[["","There's a wall down there with names on it. If you find it, please read them out loud. Somebody should remember them."]],
	}
# ---------------------------------------------------------------- Hold On, Longshot
func houses()->void:
	var W=G.world;var P:=G.player;q.scene_on();q.cam("col");await q.wait(.8);await q.say(["|This is Longshot, the last town of all. It hangs on the edge of a pit so wide that you can't see the other side.","|A Starmetal Colossus is standing at the edge. It pulls everything toward it, and a whole house is already sliding into the pit.","seymour|Help us, friend! Don't fight against the pull, you can't win! Let it pull you in close, and then hit it as hard as you can!"]);q.scene_off()
	var at:=walkable("col",1.);var e:=G.spawn("starmetal-colossus",at,{"awake":true});e.maxhp*=2.4;e.hp=e.maxhp;e.home=at;var H:=[];for i in 3:var s=W.spot("h%d"%(i+1));var h=W.find("house6",s.x,s.z,12.);if h==null:h=W.find("houseb6",s.x,s.z,12.)
	for p in W.props.duplicate():if is_instance_valid(p) and str(p.get_meta("n")) in["house6","houseb6"]:H.append(p)
	H.sort_custom(func(a,b):return a.position.distance_to(at)<b.position.distance_to(at));H=H.slice(0,3);var left:=30.;var i:=0;q.meter_c=Color("b48aff");q.obj("Let the Colossus pull you in, and beat it before the last house falls.",e)
	while is_instance_valid(e) and e.alive():
		var dt=q.dt();left-=dt;q.meter=maxf(0.,left/30.);q.note="Houses holding on: %d of 3"%(3-i);var v:=at-P.position;v.y=0;var d:=v.length()
		if d>3.4 and P.dash_t<=0.:P.position=W.slide(P.position,Vector2(v.x,v.z)/d*(1.7 if d<24. else .8)*dt,.38)
		if q.luck(.5):var a:=randf()*TAU;G.fx.sp.append([at+Vector3(cos(a)*9.,.7,sin(a)*7.),Vector3(-cos(a),0,-sin(a))*7.,0.,.8,Color("b48aff"),2.,0.])
		if i<H.size() and is_instance_valid(H[i]):H[i].rotation.z=sin(left*9.)*.012*(1.-left/30.);H[i].position.y=.03*absf(sin(left*7.))*(1.-left/30.)
		if left<=0.:
			left=30.
			if i<H.size() and is_instance_valid(H[i]):G.fx.puff(H[i].position,50,Color("c0a8f0"));W.drop_prop(H[i])
			i+=1;G.audio.play("break");G.stage.shake=.25;G.ui.toast(["The first house falls into the pit. Luckily, it was empty.","The second house falls into the pit!",""][mini(i-1,2)])
			if i>=3:await q.again("The last house falls into the pit. Try again.")
		e.home=at;await q.f()
	for k in range(i,H.size()):if is_instance_valid(H[k]):H[k].rotation.z=0.;H[k].position.y=0.
	q.meter=-1.;q.note="";q.mk=null;await q.wait(.8);q.scene_on();var c0=W.spot("plaza") if W.spots.has("plaza") else walkable("north");var s=q.npc("lookout","seymour",walkable(P.position+Vector3(1.8,0,-.6)),0.);q.cam(P.position);await q.wait(.3);P.face(s.position-P.position)
	await q.say(["seymour|You did it! It's gone, and everybody is alive. Thank you, friend. Nobody has helped us for a very long time.","seymour|I'm Seymour Skye, the lookout of this town. Where did you come from? There's only one way in, and it's been locked for years.","you|I came through the door. The Queen gave me the key.","seymour|The door is open? Really? I think I have to sit down for a moment.","seymour|Eleven years ago, we found out what's sleeping in this pit. It's a star, and it eats the other stars. We told the Queen, and she locked the door.","seymour|You want to go down there, don't you? Then take whatever we have. The thieves who held it before you wrote their names on a wall. Look for it."])
	q.town(6);G.ui.banner("Longshot is your ally","The people here now gather Starmetal and Starbark for you.");await q.wait(2.6);q.scene_off()
# ---------------------------------------------------------------- The Long Way Down
func _edge(a:Vector3,b:Vector3)->Vector3:   ## the last firm place on the way from one island to the next
	var d:=b-a;d.y=0;var n:=d.normalized();var p:=a;var last:=a
	while (p-a).length()<d.length():
		p+=n*.3
		if G.world.clear(p.x,p.z)>.7:last=p
		elif (p-a).length()>3. and G.world.raw(p.x,p.z)>0.:break
	return last
func pit()->void:
	var W=G.world;var P:=G.player;await q.say(["|The way down is broken into pieces. Islands of rock float in the dark, and there are no bridges between them.","|But there's a Colossus on every island, and each of them pulls. You can use that. Let go of the ground, and it will pull you across.","|When you're close enough, let go of the Colossus, too. If you wait too long, it'll slam you into the ground."])
	for k in 4:
		var a=W.spot("i%d"%k);var b=W.spot("i%d"%(k+1));var ed:=_edge(a,b);var land:=_edge(b,a);var c=q.npc("starmetal-colossus","co%d"%k,walkable(b.lerp(land,.25),1.),0.);c.face_you=false;c.yaw=atan2(ed.x-b.x,ed.z-b.z);var gl=W.glow(ed.x,ed.z,1.3,Color("b48aff"))
		q.obj("Go to the edge and let the next Colossus pull you across.",ed);await q.use(ed,"Let go of the ground",2.);G.no_exit=true;P.locked=true;P.carried=true;P.vel=Vector3.ZERO;await _fly(c,ed,walkable(land,.6))
		P.carried=false;P.locked=false;P.position.y=0.;P.rig.rotation.x=0.;P.rig.stop();G.no_exit=false;gl.queue_free();var p1=c.position;q.bye(c)
		if k in[1,3]:q.obj("Beat all enemies on this island.");var E=q.fight([["comet-archer",walkable(p1+Vector3(2,0,-2))],["nebula-seer",walkable(p1+Vector3(-2,0,1))]]);await q.beat(E)
		else:q.obj("Beat the Colossus before it pulls you off the island again.");var E2=q.fight([["starmetal-colossus",p1]]);await q.beat(E2)
	await q.say(["|You look back up. High above you, very small, you can see the bottom of the Sunhold. It's made of gold.","|The Queen built her golden city right on top of this pit. She always knew what was down here.","|On the last island, you find steps cut into the rock. They lead under the islands, all the way to a long gray wall."])
## the pull: it streams past you toward the one who pulls
func _pull(c:Node3D,at:Vector3,n:=2)->void:
	var to:Vector3=c.position+Vector3(0,1.7,0)
	for i in n:
		var p:Vector3=at.lerp(to,randf()*.75)+Vector3(randf_range(-.7,.7),randf_range(.1,1.5),randf_range(-.7,.7));var d:Vector3=to-p;G.fx.sp.append([p,d.normalized()*randf_range(7.,11.),0.,minf(.5,d.length()/11.),Color("b48aff") if i%2 else Color("e4d4ff"),3.2,0.])
func _fly(c:Npc,ed:Vector3,land:Vector3)->void:
	var W=G.world;var P:=G.player;var dir:Vector3=(land-ed);dir.y=0;var far:=dir.length();dir/=maxf(far,.01);var side:=Vector3(-dir.z,0,dir.x);P.yaw=atan2(dir.x,dir.z);P.rig.yaw=P.yaw;P.position=walkable(ed);var from:=P.position
	# stones that come loose and go first
	var St:=[];for i in 5:var m=W.prop("pitrock%d"%(i%4),from.x+randf_range(-1.6,1.6),from.z+randf_range(-1.2,1.2),randf()*360.,.34+randf()*.2,false);St.append([m,m.position,randf_range(.15,.9),randf_range(-1.6,1.6),randf_range(.6,2.)])
	# 1: you hold on, and it pulls
	G.audio.play("pull");strikes(c,"roar");P.rig.play("free_brace",1.,true);var t:=0.
	while t<.75:
		t+=q.dt();var u:=t/.75;_pull(c,from,2);P.position=from+dir*.12*u+side*sin(t*46.)*.015*u;P.rig.rotation.x=.12*u;G.stage.shake=maxf(G.stage.shake,.03*u);_stones(St,dir,far,t);await q.f()
	# 2: your feet leave the ground, and you fly, head first
	P.rig.play("free_fly",1.2,true);G.audio.play("whoosh");q.obj("Press %s to let go, when the ring turns gold!"%G.input.name("dash"),c);var ring=W.glow(c.position.x,c.position.z,2.4,Color("b48aff"),.05,.6);var a0:=P.position;var end:Vector3=land+dir*.6;var T:=2.3;var f:=0.;var let:=false;var was:=true;var roar:=0.
	while f<T and not let:
		var dt=q.dt();f+=dt;t+=dt;roar+=dt;var u:=f/T;var s:=u*u*(1.6-.6*u);P.position=a0.lerp(end,s);P.position.y=.25*smoothstep(0.,.12,u)+1.5*sin(PI*clampf(u*.86,0.,1.));P.rig.rotation.x=lerpf(.12,1.32,smoothstep(0.,.28,u));P.rig.rotation.z=sin(f*2.6)*.10;_pull(c,P.position,2);_stones(St,dir,far,t)
		if roar>.9:roar=0.;strikes(c,"roar")
		var gold:bool=u>.66
		ring.material_override.set_shader_parameter("col",Color("ffd84a") if gold else Color("b48aff"))
		if gold and was:was=false;G.audio.play("tick",0.,1.6)
		var press:bool=G.input.hit("dash") or (G.in_test and u>.84)
		if press and gold:let=true
		elif press and u>.12:G.ui.pop(P,"Too soon!")
		await q.f()
	ring.queue_free();for x in St:if is_instance_valid(x[0]):x[0].queue_free()
	var p0:=P.position;t=0.
	if let:   # a roll through the air, then feet and one hand on the ground
		P.rig.play("free_land",.9);var x0:float=P.rig.rotation.x;G.audio.play("whoosh",-4.,1.2);var L:Vector3=land
		while t<.5:t+=q.dt();var u:=minf(1.,t/.5);P.position=p0.lerp(L,1.-pow(1.-u,1.6));P.position.y=p0.y*(1.-u)+1.1*sin(u*PI);P.rig.rotation.x=lerpf(x0,TAU,u);P.rig.rotation.z*=.8;await q.f()
		P.position=L;P.rig.rotation.x=0.;P.rig.rotation.z=0.;P.rig.want_kneel=true;G.fx.puff(L,16,Color("c0a8f0"));G.audio.play("thud");G.stage.shake=.12;strikes(c);await q.wait(.45);G.audio.play("boom");G.stage.shake=.16;P.rig.want_kneel=false;await q.wait(.3)
	else:   # slammed down
		strikes(c);while t<.16:t+=q.dt();P.position=p0.lerp(land,t/.16);P.position.y=p0.y*maxf(0.,1.-t/.16);await q.f()
		P.position=land;P.position.y=0.;P.rig.rotation=Vector3(0,P.rig.rotation.y,0);P.rig.want_down=true;G.audio.play("boom");G.stage.shake=.3;G.fx.puff(land,26,Color("c0a8f0"));P.hp=maxf(1.,P.hp-P.maxhp*.3);G.ui.num(P,"-%d"%int(P.maxhp*.3),Color("ff8070"));G.ui.toast("You let go too late, and it slammed you down.");await q.wait(1.);P.rig.want_down=false;await q.wait(.5)
func _stones(St:Array,dir:Vector3,far:float,t:float)->void:
	for x in St:
		if not is_instance_valid(x[0]):continue
		var u:=clampf((t-x[2])/2.,0.,1.);x[0].position=x[1]+dir*far*u*u+Vector3(0,sin(minf(1.,u*1.2)*PI)*x[4],0);x[0].rotation.x=t*x[3]*(1. if u>0. else 0.);x[0].visible=u<1.
# ---------------------------------------------------------------- Names on the Wall
func names()->void:
	var W=G.world;var P:=G.player;var L:=[["MAUD TOLLIVER","She drew a little cat next to her name."],["IDRIS OF THE NINE LOCKS","\"I held it for six winters. Please tell my sister that I didn't run away.\""],["BESS AT THE FERRY","\"If you can read this, you've come a long way. Sit down and eat something first.\""],["OLD JON HOLLOW","He scratched a line for every day. The lines go on all the way around the corner."],["ALDEN","The letters are small and neat. He held it for forty years, and he scratched one line for every year."]];await q.near("start",9.);await q.say(["|The whole wall is covered in names. So many hands have touched it that the stone is smooth.","|Alden copied this list onto the wall behind his chair. These are the people who held the star before him. Read what they wrote."]);var A:=[];var n:=[0]
	for i in 5:var s:="n%d"%(i+1);var at:=walkable(s);A.append([at,"Read the name",func():n[0]+=1;G.audio.play("quest",-10.);q.set_meta("nm",i)])
	q.every(func(_d):
		if q.has_meta("nm") and not G.busy:var i:int=q.get_meta("nm");q.remove_meta("nm");G.ui.say([["",L[i][0]+"."],["",L[i][1]]]))
	var stars:=[true];_rain(stars);q.obj("Read the five names on the wall. Watch out for whatever falls from the sky.");await q.each(A,"Names",2.2);stars[0]=false;await q.wait(.4);while G.busy:await q.f()
	await q.say(["|For hundreds of years, they took turns. Each of them held the star alone, until they died. Then somebody else took over. And every time, people said that this person had stolen the light.","|Something else is carved under Alden's name, in large letters. It's the end of the sentence that the Queen burned."]);await q.cards(["IT TAKES ONE PERSON, FOR LIFE."]);await q.say(["|So that's what the cage is made of. All the magic in the world, and one person who holds it for the rest of their life.","|You're carrying all the magic in the world. You look at the empty space under Alden's name."])
func _rain(on:Array)->void:
	var r=q.run
	while on[0]:
		await q.wait(3.4)
		if r!=q.run or not on[0]:return
		if G.busy:continue
		for i in 3:var p:Vector3=G.player.position+G.player.vel*.6+(Vector3.ZERO if i==0 else Vector3(randf_range(-4.5,4.5),0,randf_range(-4,4)));if G.world.raw(p.x,p.z)<0.:Haz.new({"k":"circ","w":1.2+i*.2,"rad":1.6,"pos":Vector3(p.x,0,p.z),"fall":"fallstar","spark":"c8b0ff","sound":"boom","shake":.06,"info":{"d":DB.at(DB.ND,maxi(1,G.lv())),"c":"ranged","m":1.,"src":null}})
func letter()->void:
	var W=G.world;var P:=G.player;var at:=walkable("n5");q.obj("The stone behind Alden's name is loose.",at);await q.use(at,"Pull out the stone",2.4);q.scene_on();P.rig.play("free_reach",1.6);G.audio.play("find");await q.wait(1.);await q.say(["|There's a folded letter behind it. On the outside, it says: \"To the one who comes after me.\""])
	await q.say(["letter|I hope that you're reading this a long time from now. I hope that I got old, and that you only came down here to look at the wall.","letter|But maybe you're young and angry, and you had to fight me. Then please don't blame yourself. You couldn't have known.","letter|I was the same. I stole a star from the Crown, and I didn't know that it was part of the cage. After that, the thing down here began to wake up.","letter|A woman called Bess was holding it then. I came to rob her, too. But she made me sit down and eat something first, and she told me everything.","letter|When she couldn't hold it anymore, I took over. I always wanted to give all the magic back. But I was alone, and I never found out how.","letter|I never asked anyone for help, because I didn't want to frighten them. I think now that this was my biggest mistake.","letter|So I have only one wish. Please do it better than I did.","letter|Alden."]);await q.wait(1.);await q.say(["|You fold the letter and put it back into the wall. Then you change your mind, and you put it in your pocket."]);q.scene_off();G.S.flags["letter"]=true
# ---------------------------------------------------------------- The Hunger, and The One Who Went Alone
func hunger()->void:
	var W=G.world;var P:=G.player;await q.boss("star-eater","boss",{"r":9.,"say":["|There's no light at all on this island. The Star Eater sits in the middle of it, like a hole in the world.","|The star at the bottom of the pit is called Himothy. This monster is Himothy's hunger. It climbs out at night and swallows the stars.","|And you can see them. They're still shining inside it."],"at_half":"The Black Star is getting faster! Keep walking away from it!"});q.won("m6a");q.scene_on();for i in 40:G.fx.rise(P.position+Vector3(randf_range(-6,6),0,randf_range(-5,5)),2,Color("fff0c0"),.4,5.);await q.wait(.05)
	await q.say(["|The Star Eater falls apart, and the stars that it swallowed last come floating out.","|There are three of them. They rise past the islands and the town, all the way up to where they belong.","|So the stars that were eaten aren't gone. They can come back. All of them.","|Something else has fallen out of the Star Eater. It's half of a black key."]);await q.key_drop(6,"l",q.fell,"Pick up the half of the black key.");await q.wait(1.8)
func titan()->void:
	var W=G.world;var P:=G.player;await q.boss("fallen-titan","boss",{"stay":"titan_","r":9.,"say":["|You know this man from the songs. He was the strongest fighter who ever lived, and in the songs, he wins every fight.","|He came down here alone to beat the star. He didn't tell anyone, because he didn't want his friends to get hurt.","|He lost. Now he wears the star's shield and guards its door, and he doesn't even know it."],"at_half":"The shield closes sooner now. Break it before it bursts!"});q.won("m6b");q.scene_on();await q.say(["|The shield breaks, and the Titan wakes up as if from a long dream. He looks at his own hands for a long time.","|Then he sits down next to the last door. He was strong enough for almost anything. He only should have brought somebody with him.","|Half of a key hangs around his neck, on a string with colored beads. A child must have made it for him. He takes it off and lays it down in front of you."]);await q.key_drop(6,"r",q.fell,"Pick up the half of the black key.");await q.wait(1.8)
# ---------------------------------------------------------------- Keep It or Give It Back
func choose()->void:
	var W=G.world;var P:=G.player
	if not q.passed("chosen"):
		q.obj("Remy has climbed all the way down here to find you.","mid");var r=q.npc("remy","remy",walkable("mid"),0.);await q.near(r,3.6);q.scene_on();await q.you_to(walkable(r.position+Vector3(-1.4,0,1.2)),r);q.cam(r)
		await q.say(["remy|There you are! That was one thousand, one hundred and four steps. I counted them, because I was scared.","remy|You found out what it takes to lock up the star again, didn't you? I can see it in your face. Tell me.","you|It takes all the magic in the world, and one person who holds it. Alone, for the rest of their life.","remy|Oh. And that person would be you.","remy|Is there any other way?","you|I could give all the magic back to the people. But then nothing holds the star down anymore. It'll wake up, and we'll have to fight it.","remy|You said \"we\". I like that.","|To the north, there's an old beacon. If you light it, the whole land will see it. To the south, a Starscale Wyrm lies on the last of the stolen light."]);var k:=0
		while true:
			k=await q.ask([["","This decides how the story ends."]],["Keep the magic, and hold the star down alone.","Give the magic back, light the beacon, and fight together.","I need more time."])
			if k==2:await q.say(["remy|Take all the time you need. I'll be right here, and I brought sandwiches."]);continue
			var sure=await q.ask([["","You'll keep all the magic and hold the star down alone, for the rest of your life. Are you sure?" if k==0 else "You'll give all the magic back and call everyone to help you fight the star. Are you sure?"]],["Yes.","No. Let me think about it."])
			if sure==0:break
		G.S.flags["ending"]="keep" if k==0 else "give"
		await q.say(["|Remy looks at you for a long time.","remy|I knew that you would say that. You always want to carry everything yourself. I wish you didn't have to."] if k==0 else ["|Remy is already holding the matches.","remy|I hoped you would say that! They'll all come, you'll see. You helped every one of them."]);q.scene_off();q.mark_here("chosen","mid")
	if G.S.flags.get("ending","give")=="keep":
		q.obj("Beat the Starscale Wyrm and take the last of the stolen light.","wyrm");await q.near("wyrm",9.);var E=q.fight([["starscale-wyrm",walkable("wyrm",1.)]]);E[0].maxhp*=1.8;E[0].hp=E[0].maxhp;await q.beat(E);await q.wait(.5);q.scene_on();P.rig.play("free_reach",2.);for i in 40:G.fx.rise(P.position,4,Color("ffe9a0"),1.4,3.);await q.wait(.04)
		await q.say(["|That was the last of it. Now all the light in the world is in your two hands.","|It's not that heavy. You get used to it. You remember where you've read that before."]);q.scene_off()
	else:
		q.obj("Carry the light up to the beacon. The Supernova Hawks will try to stop you.","fire");var f0=W.spot("fire");var E=q.fight([["supernova-hawk",walkable(W.spot("mid")+Vector3(10,0,-8))],["supernova-hawk",walkable(f0+Vector3(-6,0,4))]]);P.mods.run-=.12;var ev=q.every(func(_d):if q.luck(.5):G.fx.rise(P.position,1,Color("ffe9a0"),.4,2.));var be=W.find("beacon",f0.x,f0.z,9.);var bp:Vector3=be.position if be else f0
		while true:
			await q.use(bp+Vector3(0,0,1.),"Light the beacon",3.2)
			E=E.filter(func(e):return is_instance_valid(e) and e.alive() and e.position.distance_to(bp)<16.)
			if E.is_empty():break
			G.ui.toast("The hawks would put it out again. Drive them off first.");await q.beat(E);q.mk=bp
		q.evs.erase(ev);P.refresh();q.scene_on();q.cam(bp);if be:W.drop_prop(be);q.prop("beaconl",bp,0.,1.,true)
		G.audio.play("element");W.glow(bp.x,bp.z,9.,Color("ffd070"),.03,.6);for i in 50:G.fx.rise(bp,6,Color("ffd070"),1.2,5.);G.stage.shake=.04;await q.wait(.04)
		await q.say(["|The beacon catches fire, and the flames shoot up into the sky.","|Then you let go of the magic. All of it flows past the islands and over the edge, and out across the whole land.","|In Dimwick, a candle lights itself. In Threadwell, people stop whispering and start to cheer. In Bellridge, somebody rings the big bell.","|And in Starbrook, a lamp comes on in the healing house. Then another one. Then all of them.","|You feel light, and a little cold. You had almost forgotten what it's like without any magic.","|Remy counts the lights on her fingers.","remy|That's Starbrook! And Bellridge! They've all seen it! They're coming!"]);q.scene_off()
# ---------------------------------------------------------------- The Last Quiet Night
func night()->void:
	var W=G.world;var P:=G.player;var f0:=walkable(W.spot("fire")+Vector3(-3.5,0,4.5));var S:=G.S
	if S.flags.get("ending","give")=="keep":
		var r=q.npc("remy","remy",walkable(f0+Vector3(1.2,0,0)),0.);q.obj("Remy is sitting at the edge. Sit down with her.",r);await q.near(r,3.);q.scene_on();await q.you_to(walkable(f0+Vector3(-.1,0,.3)),r);r.sit=true;P.face(Vector3(0,0,1));P.rig.want_kneel=true;q.cam(f0);G.audio.scene("quiet");await q.wait(1.)
		await q.say(["remy|Do you want to count the stars, or should I?","you|You do it.","remy|One. Two. No, that one is a hawk. Three. Four...","|There are fourteen. It doesn't take long. Then she counts them again, more slowly.","remy|People will say terrible things about you. They'll say that you took all the magic for yourself. I'll tell them the truth, but they won't believe me.","remy|I'll keep telling them anyway. Every day.","remy|And I'll put a small lamp in my window. When you see it, you'll know that somebody is thinking of you."]);var k=await q.ask([],["Please keep a bed free for me, too.","Don't wait up for me."])
		await q.say(["remy|I always do. You know that." if k==0 else "remy|You've told me that a hundred times, and I've never gone to bed before you were home."]);await q.wait(.5);await q.fade_out(1.2);P.rig.want_kneel=false;G.audio.scene("");q.scene_off();await q.fade_in(.6);return
	var ids:=[["captain","captain-nullblade",-5.5,-1.5],["nodd","nodd",-3.6,1.6],["button","button",4.6,-1.],["corvin","corvin",2.4,-2.4],["wren","wren",3.4,-2.8],["claire","miner",-2.2,-3.],["polly","weaver",5.6,1.4],["phil","glassmaker",-6.4,1.2],["wick","chandler",-1.,3.6],["seymour","lookout",1.4,3.8],["carol","singer",3.6,3.2],["remy","remy",.4,-1.8]]
	if S.flags.get("shared",false):ids.append(["maren","maren",-4.2,-3.4])
	var say:={"captain":["captain|I've served one thief all my life. Now I serve another one. My knights are ready.","captain|He would have liked to see this. So many people, and nobody has to do it alone."],"nodd":["nodd|I'm awake! When you gave the magic back, some of it was mine. I haven't been this awake in years!","nodd|I brought soup for everyone. It's leek and potato, in case it's a long night."],"button":["button|KEEP IT DOWN.","|Button is pointing down into the pit. So that's what he meant, all this time. He wants us to keep IT down."],"corvin":["corvin|I'd prepared a speech for this. But there are only two things in it. I'm sorry, and thank you.","corvin|I hunted you across the whole land, thief. I'm very glad that I never caught you."],"wren":["wren|I sat in a tower for nine years, because I could do magic. Tonight, I'm going to use it."],"claire":["claire|I brought the big bell from Bellridge! I'll ring it all through the fight, so that you can always hear where we are."],"polly":["polly|I made something for you, dear. It's a scarf, like Button's. I wove everybody's name into it."],"phil":["phil|I've made lamps for everyone. This time, I asked what they were for."],"wick":["wick|I lit the big candle for the Regent before I left. I want him to know that we're finishing what he started."],"seymour":["seymour|All my life, I've looked down into that pit and hoped that somebody would do something. And now look at all these people!"],"carol":["carol|I've finished the song about you! It only needs an ending. So please come back up and tell me how it went."],"maren":["maren|I asked my city who would come with me. I thought that nobody would. Four hundred people are standing back there with lamps.","maren|I'd like to stand in the front row, if you'll let me. I've been hiding behind walls long enough."],"remy":[]}
	var N:=[];var talked:=[0]
	for a in ids:
		var n=q.npc(a[1],a[0],walkable(f0+Vector3(a[2],0,a[3])),0.);n.face_you=true;N.append(n)
		if a[0]!="remy":
			var t:={"node":n,"label":"Talk to "+G.ui.who(a[0])[0],"r":1.9,"h":2.3};t.cb=func():
				if G.busy:return
				talked[0]+=1;G.things.erase(t);G.quest.say(say[a[0]])
			G.things.append(t);q.things_.append(t)
	q.prop("fire",f0+Vector3(0,0,.4),0.,1.,true);W.glow(f0.x,f0.z+.4,5.,Color("ffb060"),.03,.6);q.scene_on();G.audio.scene("feast");q.cam(f0);await q.wait(.6);await q.say(["|There are fires all around the edge of the pit. There's one for Starbrook, one for Bellridge, and one for every town that you helped.","|They all came down here in the dark. They brought ladders, soup, and anything that you can hit a star with.","remy|Everybody's here! Go and talk to them, if you like. Then come back to me. I have to ask you something important."]);q.scene_off();var rem:Npc=N[11];q.obj("Talk to your friends, if you want. Remy is waiting for you.",rem);q.mk=rem;await q.use(rem,"Talk to Remy",2.);q.scene_on()
	await q.say(["remy|They want to go down there with you, all of them. But they know that it's your fight, so they asked me to ask you.","remy|It's dangerous, and they know that. But the Regent never let anyone help him, and you saw how that ended. So, what do you say?"]);var k=await q.ask([],["Fight beside me, all of you.","Stay up here, where it's safe."]);S.flags["allies"]=k==0
	if k==0:await q.say(["|Remy turns around to the others and puts her hands to her mouth.","remy|YOU CAN ALL COME!","|You can hear the cheering all the way down to the bottom of the pit. Something down there stops breathing and listens."])
	else:await q.say(["remy|All right, I'll tell them. They won't like it. Button is going to be so sad.","remy|But I'll stand right here at the edge and call your name as loud as I can. You can't stop me from doing that."])
	await q.fade_out(.9);G.audio.scene("");for n in N:q.bye(n)
	q.scene_off();await q.fade_in(.6)
# ---------------------------------------------------------------- Himothy
func himothy()->void:
	var W=G.world;var P:=G.player;var S:=G.S;var keep:bool=S.flags.get("ending","give")=="keep";var allies:bool=not keep and S.flags.get("allies",false)
	if not q.passed("F"):q.obj("Go down to the bottom. You can rest at the last fire.","F");await q.near("F",4.);q.mark_here("F","F")
	q.obj("Himothy, the Last Star.","Z");var L:=[];var c0=W.spot("Z");var ids:=["captain","button","corvin","claire","seymour","wren","remy"] if allies else []
	if allies:
		if S.flags.get("shared",false):ids.append("maren")
		elif S.side=="voidguard":ids.append("vk1")
		else:ids.append("phil")
	var lines:=["|There's a bright light at the bottom of the pit. It's a star, the most beautiful one you've ever seen. And it's looking at you.","himothy|You're the one who opened my locks. Thank you, little spark. I'm Himothy.","himothy|I was the very first star. It was so quiet back then. Then all the others came, thousands of them, and they never stopped shining at me.","himothy|So I eat them, one by one. When I'm the last star, it'll be quiet again. Then I can finally sleep."]
	lines.append_array(["|You open your hands. All the magic in the world is shining in them.","himothy|I know what that is. You want to lock me up again. So did all the others before you."] if keep else ["himothy|You have no magic left? You gave it all away, and you came down here with nothing?","you|Not with nothing. Look behind me."] if allies else ["himothy|You have no magic left? You gave it all away, and you came down here all alone?","|High above you, somebody is calling your name."])
	var bs:=[null];var run_=q.run;var join:=func()->void:
		while run_==q.run and (G.boss==null or G.boss.slug!="himothy"):await q.f()
		if run_!=q.run:return
		var b:Boss=G.boss;bs[0]=b
		if allies:
			b.maxhp*=1.75;b.hp=b.maxhp;for i in ids.size():var a:=PI*.15+i*PI*.7/maxf(1.,ids.size()-1);L.append(Ally.make(q,ids[i],walkable(P.position+Vector3(cos(a)*3.4,0,sin(a)*2.6)),P.maxhp*1.4))
			G.ui.toast("Your friends came down behind you.");q.every(func(d):
				if is_instance_valid(bs[0]) and bs[0].alive():
					for x in L:x.tick(d,bs[0],L)
					# with enough of them on their feet, the pull is only half as strong
					P.set_meta("held",L.filter(func(x):return not x.down).size()>=3))
	join.call();await q.boss("himothy","Z",{"r":10.,"say":lines,"at_half":"Himothy closes both eyes and pulls everything in!"});P.remove_meta("held") if P.has_meta("held") else null;S.beaten["b6"]=true;q.scene_on();G.audio.scene("quiet");var bp:=walkable("Z");for e in G.enemies.duplicate():if is_instance_valid(e) and e.slug=="himothy":bp=e.position;G.enemies.erase(e);e.queue_free()
	for x in L:if is_instance_valid(x.n):x.n.sit=false;x.n.path.clear()
	# everyone finds a place around the star, so that nobody stands inside anybody else
	await q.fade_out(.35);P.warp(walkable(bp+Vector3(-3.2,0,2.6)));P.face(bp-P.position)
	for i in L.size():
		if is_instance_valid(L[i].n):
			var a:=PI*(.97+1.06*(i+(.5 if i*2>=L.size() else -.5)+.5)/maxf(1.,L.size()));L[i].n.position=walkable(bp+Vector3(cos(a)*4.6,0,sin(a)*3.5));L[i].n.face_you=false;var v:Vector3=bp-L[i].n.position;L[i].n.yaw=atan2(v.x,v.z)
	var hi=q.npc("himothy","him",bp,0.);hi.sit=true;hi.face_you=false;q.cam(bp);await q.fade_in(.5);await q.wait(.6)
	if keep:await _keep(hi,bp)
	else:await _give(hi,bp,L)
	G.audio.scene("last");S.starless=true;var w:Dictionary=DB.boss_weapon(S.cls,1000);S.inv.append(w);S.flags["bw_"+S.cls]=true;G.save();await _credits();G.audio.scene("");q.scene_off();S.night=false;G.busy=false;_after.call_deferred()
func _after()->void:
	G.go("in_home","in");await G.get_tree().create_timer(1.4).timeout;G.ui.banner("The story goes on","Himothy's weapon is in your bag. Rest in your bed or by a fire to choose between day and the starless night.")
var _view:=1.
func _vig(L:Array,c:Color)->Array:   ## a small picture in the dark, far out in the pit
	var W=G.world;var at:=Vector3(-13,0,-7);var N:=[W.glow(at.x,at.z,6.5,c,.03,.5)]
	for x in L:var m=W.prop(x[0],at.x+x[1],at.z+x[2],x[3],x[4] if x.size()>4 else 1.,false);m.position.y=x[5] if x.size()>5 else m.position.y;N.append(m)
	_view=G.game.opt.get("view",Stage.VIEW);G.stage.view_to=.6;G.player.visible=false;G.cam_soft=99.;G.cam_to=at+Vector3(0,0,.6);await q.wait(.3);return N
func _vig_end(N:Array)->void:
	await q.fade_out(.7);G.stage.view_to=_view
	for n in N:
		if not is_instance_valid(n):continue
		if n is Npc:q.bye(n)
		else:n.queue_free()
func _sign(n:String,p:Vector3,c:Color,sz:=46)->Label3D:   ## a name, cut into the stone
	var l:=Label3D.new();l.text=n.to_upper();l.font_size=sz;l.pixel_size=.01;l.modulate=c;l.outline_size=0;l.position=p;l.shaded=false;G.stage.vp.add_child(l);return l
func _keep(hi:Npc,bp:Vector3)->void:
	var P:=G.player;var W=G.world;var at:=bp+Vector3(-5.2,0,2.6);await q.say(["himothy|Let me go, little spark. It would only get dark. And the dark isn't so bad, is it? It's quiet."]);await q.you_to(walkable(at),hi);q.cam(bp);await q.say(["|You open your hands and let out all the magic in the world. It winds itself around the star, one band of light after another, like a blanket."]);P.rig.play("free_hold",7.,true);G.audio.play("cast");var gl=W.glow(bp.x,bp.z,4.8,Color("ffe0a0"),.03,.05)
	var t:=0.
	while t<4.2:   # bands of light that close from below
		t+=q.dt();G.stage.shake=maxf(G.stage.shake,.03);Fx.setp(gl,"k",.05+.1*t)
		for i in 4:
			var a:=t*3.4+i*TAU/4.;var h:=.3+3.4*fposmod(t*.36+i*.25,1.);var r:=2.6*sqrt(maxf(.05,1.-pow((h-1.8)/2.6,2.)));var p:=bp+Vector3(cos(a)*r,h,sin(a)*r);G.fx.sp.append([p,Vector3(-sin(a),0,cos(a))*1.4,0.,1.1,[Color("ffe9a0"),Color("b48aff"),Color("9ad8ff"),Color("ffb0c8")][i],2.4,0.])
			var o:=P.position+Vector3(0,1.5,0);if q.luck(.5):G.fx.sp.append([o,(p-o)*1.6,0.,.6,Color("fff0c0"),1.8,0.])
		await q.f()
	await q.say(["himothy|Oh. It's quiet now."]);var ca=W.prop("starcage",bp.x,bp.z,12.,1.,false);var ch=W.prop("chainb",bp.x,bp.z,0.,1.6,false);G.audio.play("pull",0.,.6);t=0.
	while t<2.4:t+=q.dt();var u:=minf(1.,t/2.4);var y:=lerpf(15.,2.75,u*u*(3.-2.*u));ca.position.y=y;ch.position.y=y+4.2;ca.rotation.y=(1.-u)*1.6+.2;await q.f()
	G.audio.play("boom",2.,.55);G.audio.play("gong",-2.,.6);G.stage.shake=.35;G.fx.puff(bp,40,Color("a898d8"));G.fx.wave_ring(bp+Vector3(0,.1,0),Color("ffe0a0"),4.6);P.rig.stop()
	var br:=q.every(func(_d):   # the light goes slowly up and down, as if it breathed
		if is_instance_valid(gl):Fx.setp(gl,"k",.34+.16*sin(Time.get_ticks_msec()*.0013)))
	await q.wait(1.2);await q.say(["|The cage closes around him. Inside, Himothy is asleep.","|You're still holding it with both hands. Now you know how heavy it really is."]);await q.wait(.8);await q.fade_out(1.2);q.evs.erase(br)
	var N:=await _vig([["namewall4",0,-1.2,0],["candles",-3.2,.6,0],["candles",3.3,.5,0]],Color("b48aff"));N.append(_sign(G.S.name,Vector3(-13,.55,-7.55),Color("ffe08a")));await q.fade_in(.8);await q.say(["|You climbed back up to the wall and wrote your name on it, right under Alden's.","|The stars didn't come back. But no more of them went out, and the world went on.","|People called you the new Regent. They said that you had stolen the light."]);await _vig_end(N)
	N=await _vig([["healing",0,-2.6,0],["lantern",2.55,1.7,0],["bench1",-2.9,1.6,0],["planter1",0.2,1.9,0]],Color("ffb45a"));await q.fade_in(.8);await q.say(["|Only Remy kept a lamp in her window, and she told the truth to everyone who would listen.","|Many years later, in a small village far away, somebody found a dying wisp and held out a hand to it.","|Now people say that somebody is on the way to stop you. Somebody young, and very angry."]);await _vig_end(N)
	N=await _vig([["hearthk",0,-1.6,0],["armchair",-2.3,.7,60],["armchairb",2.3,.7,-60],["rugr",0,.8,0]],Color("ff9a50"));await q.fade_in(.8);await q.say(["|You put the kettle on. This time, you'll ask your guest to sit down, and you'll tell the whole truth first."]);await _vig_end(N);P.visible=true;G.S.flags["ended"]="keep"
func _give(hi:Npc,bp:Vector3,L:Array)->void:
	var P:=G.player;var W=G.world
	if L.is_empty():   # they waited up there, but not for long
		await q.say(["|You hear boots on the stairs. A lot of boots.","remy|We heard it stop! Is it over? Are you all right?"]);var ids:=["remy","captain-nullblade","button","corvin","miner","weaver","lookout"];for i in 7:var a:=PI*.12+i*PI*.76/6.;q.npc(ids[i],["remy","captain","button","corvin","claire","polly","seymour"][i],walkable(bp+Vector3(cos(a)*4.6,0,sin(a)*3.4)),0.)
		await q.wait(.8)
	await q.say(["himothy|There are so many of you. And you're so loud. How can you stand it?","|A crack runs across the star, and light shines out of it. It's the light of all the other stars."]);G.audio.play("break");G.stage.shake=.3
	for i in 90:G.fx.rise(bp+Vector3(randf_range(-2,2),0,randf_range(-2,2)),4,[Color("fff0c0"),Color("c8d8ff"),Color("ffd0a0")][i%3],.8,7.);G.stage.shake=.05;await q.wait(.05)
	await q.fade_npc(hi);await q.say(["|Every star that Himothy ever ate rises back into the sky. It takes a long time, because there are thousands of them.","remy|One. Two. Three. Four... Oh, I can't keep up! There are too many! I can't count them anymore!","|Only a small gray stone is left of Himothy, and it's still warm. The Captain picks it up carefully.","|Somebody has to look after it. But this time, everybody will take turns.","|Then somebody brings a hammer and a chisel, and you all walk up to the wall of names."]);await q.fade_out(1.2)
	var V:=await _vig([["namewall4",0,-1.2,0],["candles",-3.2,.6,0],["candles",3.3,.5,0],["lanternl",5.7,1.,0]],Color("ffc870"));V.append(_sign(G.S.name,Vector3(-13,.62,-7.55),Color("ffe08a")));var A:=[["remy","remy",-3.9,1.9,.6],["captain-nullblade","captain",4.4,1.6,-.6],["button","button",-5.2,1.1,.8]]
	for x in A:var n=q.npc(x[0],x[1],Vector3(-13+x[2],0,-7+x[3]),PI+x[4]);n.position=Vector3(-13+x[2],0,-7+x[3]);n.face_you=false;V.append(n)
	await q.fade_in(.8);await q.say(["|They carved your name into the wall, under all the others."]);G.audio.play("clang",-6.);var O:=["REMY","THE CAPTAIN","BUTTON","CORVIN","CLAIRE","WREN"];for i in 6:V.append(_sign(O[i],Vector3(-13+[-2.9,2.8,-1.5,1.4,-2.7,2.9][i],[.5,.5,.3,.3,.2,.2][i],-7.5),Color("cfd6ff"),24));G.audio.play("tick",-2.);await q.wait(.3)
	await q.say(["|Next to it, they carved their own names. It took all night.","|Nobody ever had to hold the star alone again.","|And when the last name was done, everyone shouted the old words together."]);await _vig_end(V);P.visible=true;G.audio.play("level");G.stage.shake=.1;await q.cards(["LONG LIVE THE THIEF"]);G.S.flags["ended"]="give"
func _credits()->void:
	G.ui.fade_=1.;G.S.credits=int(G.S.credits)+1;G.ui.open("credits");while G.ui.screen=="credits":await G.get_tree().process_frame
	G.ui.fade_=1.
