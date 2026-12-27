class_name Npc extends Node3D
var rig:Rig;var slug:String;var id:String;var yaw:=0.;var home:=Vector3.ZERO;var path:=[];var spd:=2.6;var rad:=.4;var talk:=0.
var fgap:=1.45                 ## how much room a follower keeps to the next one
var pace_:=randf_range(.93,1.07);var own_:=randf_range(-.18,.18)
var vel:=Vector3.ZERO;var face_you:=true;var sit:=false;var seat:=0.;var follow:Node3D
var lie:=false;var asleep:=false;var cover:MeshInstance3D;var z_t:=0.;var book:MeshInstance3D
var shift:=Vector3.ZERO   ## a step for this frame that does not turn them, for fights
signal there
var roam:=false;var wait_t:=randf_range(2.,7.);var gaze:=0.;var gaze_to:=0.;var near_:=false
## townspeople with a name always look like themselves, in the street and in the chat box:
## body, skin, hair color, hair, beard, clothes, eyes, and what they wear on top [slot, class, tier]
const LOOKS:={
"carver1":["man","light","silver","long","full","blue","gray",[["chest","magic",3],["legs","magic",3],["boots","magic",3]]],"carver2":["man","tan","brown","swept","full","blue","brown",[["chest","magic",2],["legs","magic",2],["boots","magic",2]]],"carver3":["man","fair","silver","bald","long","blue","gray",[["chest","magic",3],["legs","magic",3],["boots","magic",3]]],
"abel":["man","fair","silver","bald","long","orange","gray",[]],"nan":["woman","tan","silver","braids","none","blue","brown",[]],"tobb":["man","olive","silver","short","tache","green","brown",[]],"jory":["man","olive","silver","swept","full","wine","brown",[]],
"nell":["woman","fair","silver","bun","none","wine","green",[["chest","magic",2]]],"bram":["man","tan","brown","short","full","orange","brown",[]],"tam":["man","fair","red","messy","none","teal","green",[]],
"odo":["man","olive","black","bald","tache","green","brown",[]],"finn":["man","brown","black","dreads","none","blue","amber",[["helm","ranged",1]]],"marta":["woman","light","brown","braids","none","purple","blue",[]],
"wat":["man","fair","silver","bald","long","wine","gray",[]],"hettie":["woman","deep","black","afro","none","orange","brown",[]],"hale":["man","olive","brown","swept","goatee","blue","brown",[]],"oona":["woman","tan","blond","long","none","green","blue",[]],
"pike":["man","light","blond","short","stubble","green","blue",[]],"greta":["woman","fair","silver","bob","none","purple","blue",[["chest","magic",2]]],"hob":["man","tan","silver","short","viking","wine","brown",[]],"stone":["man","deep","black","buzz","full","black","brown",[]],"dell":["man","fair","red","viking","tache","blue","green",[]],"joss":["neither","brown","brown","mohawk","none","teal","amber",[]],
"orin":["man","brown","black","dreads","goatee","red","brown",[]],"silas":["man","fair","blond","swept","none","purple","gray",[]],"thea":["woman","olive","black","long","none","teal","green",[]],"moss":["neither","light","green","messy","none","green","green",[["helm","magic",1]]],"hem":["man","tan","brown","messy","tache","orange","brown",[]],"lace":["woman","deep","silver","braids","none","blue","purple",[]],
"grim":["man","fair","black","swept","none","black","gray",[]],"hazel":["woman","light","silver","bun","none","orange","brown",[]],"ida":["woman","brown","black","bob","none","red","brown",[]],"lark":["woman","fair","pink","tail","none","purple","blue",[]],"pip":["man","tan","blond","messy","none","blue","blue",[]],"sage":["neither","olive","silver","dreads","none","green","amber",[]],"uncle":["man","tan","blond","bald","full","teal","blue",[]],
"dawn":["woman","tan","red","bun","none","orange","green",[]],"cole":["man","deep","black","short","goatee","wine","brown",[]],"ray":["man","light","blond","tail","stubble","red","blue",[]],"ember":["woman","brown","brown","afro","none","wine","amber",[]],"vesper":["neither","fair","blue","bob","none","black","purple",[]],"aria":["woman","deep","black","tail","none","teal","brown",[]],
"comet":["man","brown","brown","messy","none","orange","amber",[]],"nova":["woman","fair","blond","bob","none","blue","blue",[]],"dot":["woman","tan","black","braids","none","red","brown",[]],"gale":["woman","light","red","mohawk","none","green","green",[]],"luna":["woman","deep","silver","long","none","black","gray",[]],"rook":["man","olive","black","buzz","full","purple","brown",[]],
"tilda":["woman","light","brown","bun","none","green","green",[["chest","ranged",1]]],"fa":["woman","brown","brown","tail","none","orange","brown",[]],"fb":["man","tan","black","short","stubble","blue","brown",[]],"fc":["neither","tan","brown","messy","none","red","brown",[]],"fd":["woman","brown","brown","braids","none","purple","amber",[]]}
const KID:={"tam":.74,"pip":.74,"dot":.76}
func setup(s:String,i:String,p:Vector3,y:=0.)->Npc:
	if LOOKS.has(i.trim_suffix("2")):s="folk"
	slug=s;id=i
	if s=="folk":var h:=HeroRig.new();rig=h;add_child(h);h.dress(folk(i));h.trail.visible=false;h.scale*=float(KID.get(i,1.))
	else:var m:=MobRig.new();rig=m;m.friend=true;m.setup(s);add_child(m);rad=clampf(float(DB.foe[s].r)*.9,.4,1.1) if DB.foe.has(s) else .9 if s=="button" else .4
	position=p;home=p;yaw=y;rig.yaw=y;rig.shown_yaw=y;return self
static func folk(i:String)->Dictionary:   ## a look of their own for everyone in town, always the same one for the same name
	var r:=RandomNumberGenerator.new();r.seed=hash("folk "+i);var I:Dictionary=Bank.info;var pick:=func(L:Array):return L[r.randi()%L.size()]
	if i=="you_":return G.S.look.duplicate()
	var n:=i.trim_suffix("2")
	if LOOKS.has(n):
		var L:Array=LOOKS[n];var g:={}
		for q in L[7]:g[q[0]]=[q[1],q[2]]
		return {"body":L[0],"skin":L[1],"hair":L[2],"style":L[3],"beard":L[4],"cloth":L[5],"eyes":L[6],"gear":g}
	var bd:String=pick.call(["man","woman","neither"])
	return {"body":bd,"skin":pick.call(I.skin.keys()),"hair":pick.call(I.hair.keys()),"style":pick.call(I.styles),"eyes":pick.call(["blue","green","brown","gray"]),"beard":pick.call(I.beards) if r.randf()<(.55 if bd=="man" else .0 if bd=="woman" else .15) else "none","cloth":pick.call(I.cloth.keys())}
## puts them to bed: on the back, head on the pillow, under a blanket. b is the middle of the bed
func lay(b:Vector3,sleep:=true,color:=1)->Npc:
	lie=true;asleep=sleep;face_you=false;yaw=0.;position=Vector3(b.x,.64,b.z+.74);home=position;rotation.x=-PI*.5+.46;cover=G.world.prop("cover%d"%color,b.x,b.z,0.,1.,false);cover.position.y=.52;z_t=randf()*2.
	if rig is MobRig:(rig as MobRig).hide=["armR","armL","legR","legL","shinR","shinL","robe","skirt"]
	if sleep and rig is HeroRig:   # eyes shut
		var l:Dictionary=rig.look.duplicate();l["shut"]=true;(rig as HeroRig).dress(l)
	return self
func get_up()->void:
	lie=false;asleep=false;rotation.x=0.;position.y=0.;face_you=true;if rig is MobRig:(rig as MobRig).hide=[]
	if cover:G.world.drop_prop(cover);cover=null
	if rig is HeroRig:var l:Dictionary=(rig as HeroRig).look.duplicate();l.erase("shut");(rig as HeroRig).dress(l)
## stands and reads
func read_()->Npc:
	if rig is HeroRig:(rig as HeroRig).play("free_carry",1.,true)
	book=MeshInstance3D.new();book.mesh=Bank.mesh([["prop/bookp","a"]],false);book.material_override=G.world.prop_mat2;rig.add_child(book);book.position=Vector3(0,27.5,11.6);book.rotation.x=-.62;return self
func walk(L:Array,v:=2.6)->void:path=L.duplicate();spd=v
## people of a town are not statues: a few steps, a look around, and back again. They stop when you come close
func _roam(dt:float)->void:
	var d:=G.player.position-position;d.y=0;var close:=d.length()<3.
	if G.quest.running and not G.quest.step().get("open",false):return   # in the middle of a story they stay where it needs them
	if close or not G.ui.talk.is_empty() or G.quest.scene:
		if not path.is_empty():path.clear();_stand()
		if close and not near_:yaw=atan2(d.x,d.z)
		near_=close;wait_t=maxf(wait_t,1.5);gaze_to=0.;return
	near_=false;wait_t-=dt;gaze=lerpf(gaze,gaze_to,minf(1.,dt*2.5))
	if wait_t>0.:return
	wait_t=randf_range(3.,8.)
	if randf()<.45:gaze_to=randf_range(-.9,.9);return
	gaze_to=0.
	for i in 8:
		var a:=randf()*TAU;var r:=randf_range(.7,1.9);var p:=home+Vector3(cos(a)*r,0,sin(a)*r);var ok:=p.distance_to(position)>.6
		for u in[.35,.7,1.]:var q:=position.lerp(p,u);if G.world.raw(q.x,q.z)>-.6 or _blocked(q):ok=false;break
		if ok:
			if has_meta("solid"):G.world.unsolid(get_meta("solid"));remove_meta("solid")
			walk([p],randf_range(.9,1.3));return
func _blocked(p:Vector3)->bool:
	var had=get_meta("solid") if has_meta("solid") else null
	if had:had.on=false
	var b:bool=G.world.near_solid(p.x,p.z,0.)[0]<.5
	if had:had.on=true
	for n in G.npcs:if n!=self and is_instance_valid(n) and n.position.distance_to(p)<.9:return true
	return b
## two by two behind the one in front, on the way that one took
func _place()->Vector3:
	var n:=0;var me:=0
	for o in G.npcs:
		if is_instance_valid(o) and o.follow==follow:
			if o==self:me=n
			n+=1
	var row:=me/2;var side:=(-1. if me%2==0 else 1.) if n>1 else 0.;var T:Array=G.trail(follow);var back:=1.35+rad*.8+row*fgap+(.35 if me%2 else 0.)
	var p:Vector3=follow.position;var d:=Vector3.ZERO;var left:=back
	for i in range(T.size()-1,-1,-1):
		var v:Vector3=T[i]-p;v.y=0.;var l:=v.length()
		if l<.01:continue
		d=v/l
		if l>=left:p+=d*left;left=0.;break
		left-=l;p=T[i]
	if d==Vector3.ZERO:var y:float=follow.yaw;d=Vector3(-sin(y),0,-cos(y))
	if left>0.:p+=d*left
	var s:=Vector3(-d.z,0,d.x)*(side*fgap*.5+own_);var q:=p+s
	return q if G.world.roomy(p,q,.3) and G.world.clear(q.x,q.z)>.3 else G.world.slide(p,Vector2(.001,0),.35)
func _stand()->void:
	if not has_meta("solid"):set_meta("solid",G.world.solid_box(position.x,position.z,.34,-1.))
func tick(dt:float)->void:
	vel=Vector3.ZERO
	if roam:_roam(dt)
	if lie:
		z_t+=dt;var br:=sin(z_t*1.7);if cover and is_instance_valid(cover):cover.scale.y=Bank.U*(1.+.022*br)
		rig.look_at_y=(.34 if int(home.x*10.)%2 else -.34) if asleep else clampf((G.player.position.x-position.x)*.45,-.7,.7)
		if asleep and fmod(z_t,2.6)<dt and G.ui.talk.is_empty():G.ui.nums.append([position+Vector3(.25,.55,-1.4),"z",Color("d8e4ff"),0.,1,9.])
		rig.yaw=0.;rig.vel=Vector3.ZERO;rig.talk=lerpf(rig.talk,talk,minf(1.,dt*10.));rig.tick(dt);return
	if follow and is_instance_valid(follow):
		var q:=follow.position-position;q.y=0
		var to:=_place();q=to-position;q.y=0.;var l:=q.length();var lead:float=follow.vel.length() if "vel" in follow else 0.
		if l>(.28 if lead>.4 or l>1.6 else .7):
			var d:Vector3=G.world.path_dir(position,to,false,self,minf(rad,.8));vel=d*minf(maxf(5.6*(G.walk_x() if follow==G.player else 1.),lead*1.1),l*2.4+.25)*pace_;yaw=atan2(d.x,d.z)
		elif lead<.4:var v:=follow.position-position;yaw=atan2(v.x,v.z)
		for n in G.npcs:   # nobody stands inside somebody else
			if n!=self and is_instance_valid(n) and n.visible:
				var v:Vector3=position-n.position;v.y=0.;var k:=v.length();var m:float=rad+n.rad+.12
				if k<m:vel+=(v/k if k>.02 else Vector3(cos(get_instance_id()),0,sin(get_instance_id())))*(m-k)*5.
		var v2:=position-G.player.position;v2.y=0.;var k2:=v2.length()
		if k2<rad+.75 and k2>.02:vel+=v2/k2*(rad+.75-k2)*6.   # out of your way
	if not path.is_empty():
		var q:Vector3=path[0]-position;q.y=0
		if q.length()<.15:
			path.pop_front();if path.is_empty():
				there.emit();if roam:_stand();yaw+=randf_range(-1.2,1.2)
		else:vel=q.normalized()*spd;yaw=atan2(q.x,q.z)
	elif face_you and not follow:
		var d:=G.player.position-position;rig.look_at_y=clampf(wrapf(atan2(d.x,d.z)-rig.shown_yaw,-PI,PI),-.8,.8) if d.length()<4. else gaze
	if shift!=Vector3.ZERO:vel=shift;shift=Vector3.ZERO
	if vel.length()>.01:position=G.world.slide(position,Vector2(vel.x,vel.z)*dt,minf(rad*.8,.6)) if follow else position+vel*dt
	rig.want_down=sit;rig.set("seat",seat)
	rig.yaw=yaw;rig.vel=vel;rig.talk=lerpf(rig.talk,talk,minf(1.,dt*10.));rig.tick(dt)
