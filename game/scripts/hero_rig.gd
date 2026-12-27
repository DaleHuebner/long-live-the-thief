class_name HeroRig extends Rig
## The player's figure. Everything is worked out from speed and time, so it moves at any frame rate.
const SLOT_PARTS:={"helm":["helm","fringe","mask"],"chest":["chest","under","skinarm"],"legs":["legs"],"gloves":["gloves","grip","rest"],"boots":["boots"],"shield":["shield"]}
## how wide the shoulders, chest, waist, hips, arms and legs are, next to the figure the models were made for
const BUILD:={"man":[1.07,1.06,1.03,.98,1.07,1.04,1.05],"woman":[.89,.92,.88,1.05,.88,.94,.84],"neither":[1.,1.,1.,1.,1.,1.,1.]}
var build:Array=BUILD.neither
const TWO:={"scythe":[-12.5,-5.4,-8.],"staff":[-10.5,-5.,-7.],"crossbow":[5.,9.5,7.5],"ak":[8.6,12.2,10.4],"pickaxe":[-8.5,-5.,-6.6]}      ## where along the shaft the left hand may hold on: from, to, and where it likes it best. 0 is the right hand
var two_w:=0.;var two_s:=0.   ## how much the left hand is on the shaft, and where
const NO_SHIELD:=["pickaxe","hatchet","dagger","knucks","bow","blowgun","scythe","staff","crossbow","ak"]
var look:={}
var wr:MeshInstance3D
var wl:MeshInstance3D
var trail:Trail
var vel:=Vector3.ZERO        ## world speed, meters per second
var move_w:=0.0
var phase:=0.0
var sneak:=0.0
var block:=0.0
var want_sneak:=false
var want_block:=false
var kneel:=0.0
var want_kneel:=false
var seat:=0.          ## height of the bench you sit on, 0 = standing
var seat_w:=0.
var act:=""                  ## running move
var act_t:=0.0
var act_len:=1.0
var act_w:=0.0
var act_loop:=false
var dash_t:=-1.0
var dash_len:=.35
var dash_kind:=""
var roll_y:=-1.;var after:=0.
var flinch:=Vector3.ZERO
var flinch_v:=Vector3.ZERO
var gust:=Vector3.ZERO
var top_y:=46.0
var brim:=false
var l1a:float;var l2a:float;var l1l:float;var l2l:float
var hR:=Vector3(-10,-2,3);var hL:=Vector3(10,-2,3);var dR:=Vector3(0,0,1);var nR:=Vector3(0,1,0);var dL:=Vector3(0,0,1)
var c_yaw:=0.;var c_lean:=0.;var tw:=0.
var robe:PackedFloat32Array;var robe_v:PackedFloat32Array
var cape_on:=false;var cape_init:=false;
var cbind:Array[Basis]=[]
var weapon:=""
var hide_w:=1.0
var tip:=28.0
var lean_v:=Vector2.ZERO
var talk:=0.0
var look_at_y:=0.;var head_y:=0.;var want_down:=false:
	set(v):want_down=v;want_kneel=v
var foot_hit:=0             ## counts steps, for sounds
var _st:=[false,false]
func _init()->void:
	var h:=Bank.model("player/base_0");make(h.bones.names,h.pos)
	l1a=P[ix.armR].distance_to(P[ix.foreR]);l2a=P[ix.foreR].distance_to(P[ix.handR]);l1l=P[ix.thR].distance_to(P[ix.shinR]);l2l=P[ix.shinR].distance_to(P[ix.footR])
	robe.resize(24);robe_v.resize(24)
	for i in 15:cbind.append(_cb(P.slice(ix.cape0,ix.cape0+15),i))
	wr=MeshInstance3D.new();wl=MeshInstance3D.new();add_child(wr);add_child(wl);trail=Trail.new()
func _enter_tree()->void:_hang.call_deferred()
func _hang()->void:   ## the ribbon lives beside the figure, not in it
	if not is_inside_tree() or not is_instance_valid(trail) or trail.get_parent()==get_parent():return
	if trail.get_parent():trail.get_parent().remove_child(trail)
	trail.pts.clear();get_parent().add_child(trail)
func _exit_tree()->void:_unhang.call_deferred()
func _unhang()->void:   ## the same figure may come back later, in another story, so its ribbon is only put away
	if is_inside_tree() or not is_instance_valid(trail):return
	if trail.get_parent():trail.get_parent().remove_child(trail)
func _notification(w:int)->void:
	if w==NOTIFICATION_PREDELETE and is_instance_valid(trail):
		if trail.is_inside_tree():trail.queue_free()
		else:trail.free()
func push()->void:   ## the build only makes parts wider or narrower. Joints stay where they are
	if build[0]!=1.:
		for q in[["chest",Vector3(build[1],1.,build[1])],["hips",Vector3(build[3],1.,build[3])],["loin",Vector3(build[3],1.,1.)]]:g[ix[q[0]]].basis=g[ix[q[0]]].basis*Basis.from_scale(q[1])
		for s in["R","L"]:
			for b in["arm","fore","hand","grip","rest"]:g[ix[b+s]].basis*=build[4]
			for b in["th","shin"]:g[ix[b+s]].basis=g[ix[b+s]].basis*Basis.from_scale(Vector3(build[5],1.,build[5]))
			g[ix["sh"+s]].basis*=.5+build[4]*.5;g[ix["tas"+s]].basis*=Basis.from_scale(Vector3(build[3],1.,build[3]))
	super()
## look: cls, skin, hair, style, eyes, beard, cloth, gear{slot:[cls,tier]}, cape, weapon, wtier, hide_helm
func dress(l:Dictionary)->void:
	look=l;var gear:Dictionary=l.get("gear",{});var parts:=[];var helm:Array=gear.get("helm",[]) if not l.get("hide_helm",false) else []
	var stub:bool=l.get("beard","none")=="stubble";var bd:String=str(l.get("body","neither"));build=BUILD.get(bd,BUILD.neither);parts.append(["player/heads",("face" if bd=="neither" else "face_"+bd)+("_stub" if stub else "")])
	var masked:=false
	for s in SLOT_PARTS:
		var it:Array=gear.get(s,[])
		if s=="helm" and helm.is_empty():continue
		if s=="shield" and (it.is_empty() or str(l.get("weapon","")) in NO_SHIELD):continue
		var m:String="player/base_0" if it.is_empty() else "player/%s_%d"%[it[0],it[1]]
		for p in SLOT_PARTS[s]:
			if p=="fringe" and (it[0]=="magic" or str(l.get("style","messy")) in["bald","buzz"]):continue
			if Bank.model(m).parts.has(p):
				parts.append([m,p])
				if Bank.model(m).parts.has(p+"_0"):parts.append([m,"%s_%d"%[p,DB.spiders()]])   # the little weaver on the Web Designer set
				if p=="mask" and it[0]=="ranged" and int(it[1]) in[2,4]:masked=true   # only these two hoods cover the mouth
	parts.append(["player/heads","neck"]);shielded=parts.any(func(q):return q[1]=="shield")
	if l.get("style","messy")=="lowtail":l.style="tail"      # its name in older saves
	if l.get("style","messy")!="bald":
		if helm.is_empty():parts.append(["player/heads","hair_"+str(l.get("style","messy"))])
		elif helm[0]=="magic":parts.append(["player/heads","hair_"+str(l.get("style","messy")),int(helm[1])]);var st:=str(l.get("style","messy"));if st!="buzz":parts.append(["player/heads","hair_under"+("short" if st in["short","swept","mohawk","viking"] else "full"),int(helm[1])])   # a hat sits on the hair the player chose
	if not masked and not stub and l.get("beard","none")!="none":parts.append(["player/heads","beard_"+str(l.beard)+("" if bd=="neither" else "_"+bd)])
	bearded=not masked and str(l.get("beard","none")) in["viking","long"]
	var cape:=int(l.get("cape",-1));cape_on=cape>=0
	if cape_on:var cm:="player/cape_%d"%(7 if cape==0 else cape);parts.append([cm,"cape" if cape==0 else "collar"]);parts.append([cm,"clasp"])
	if cloak:cloak.visible=cape>0
	if cape>0:_cloak(cape)
	if bearded:_front_of(parts);b_init=false
	top_y=45.;brim=not helm.is_empty() and helm[0]=="magic"
	if not helm.is_empty():
		var a:=Bank.part("player/%s_%d"%[helm[0],helm[1]],"helm")
		if not a.is_empty():
			for v in a[0]:top_y=maxf(top_y,v.y)
	var tex:=Bank.palette(colors(l));mats.clear();var mt:=Bank.material(tex);mats.append(mt);if cape>0:mats.append(cloak.material_override)
	if l.has("stand"):parts=parts.filter(func(p):return p[0]!="player/heads" and p[1]!="fringe")   # an armor stand has a wooden head of its own
	body.mesh=Bank.mesh(parts);body.material_override=mt
	weapon=str(l.get("weapon",""));wr.mesh=null;wl.mesh=null
	if weapon!="":
		var wm:="weapon/%s_%d"%[weapon,int(l.get("wtier",1))];wr.mesh=Bank.mesh([[wm,"main"]],false);wl.mesh=Bank.mesh([[wm,"off"]],false) if Bank.model(wm).parts.has("off") else null;tip=float(Bank.model(wm).hi[1]);_light_mat(tex);wr.material_override=wmat;wl.material_override=wmat
var wmat:ShaderMaterial;var aura:Array[ShaderMaterial]=[];var glow_now:=""
func _light_mat(tex:Texture2D)->void:   ## the weapon has its own material, so that light can sit in it
	wmat=Bank.material(tex);mats.append(wmat);glow_now="";aura.clear()
	for i in 3:
		var m:=ShaderMaterial.new();m.shader=load("res://shaders/aura.gdshader");aura.append(m)
		if i>0:aura[i-1].next_pass=m
## c: color of the element, or null. boss: [color, color] of a boss weapon, or empty. flash: 0 to 1, right after a special move
func shine(c,boss:Array,flash:float)->void:
	if wmat==null:return
	var k:=0. if c==null else .55;var a:=0. if c==null else .42;var wide:=.15
	if not boss.is_empty():a=.24;wide=.14;k=maxf(k,.12)
	k+=flash*1.3;a+=flash*.35;wide+=flash*.14;var key:="%s%s%.2f"%[c,boss,flash]
	if key==glow_now:return
	glow_now=key;var c1:Color=c if c!=null else boss[0] if not boss.is_empty() else Color("fff0c0")
	wmat.set_shader_parameter("glow_c",Color(c1.r,c1.g,c1.b,k));wmat.next_pass.next_pass=aura[0] if a>0. else null
	for i in 3:_aura(aura[i],c,c1,boss,a*[1.,.55,.28][i],wide*(.30+.35*i))
func _aura(aura:ShaderMaterial,c,c1:Color,boss:Array,a:float,wide:float)->void:
	aura.set_shader_parameter("col",boss[0] if not boss.is_empty() else c1);aura.set_shader_parameter("col2",c1 if c!=null and not boss.is_empty() else boss[1] if not boss.is_empty() else c1);aura.set_shader_parameter("k",a);aura.set_shader_parameter("wide",wide);aura.set_shader_parameter("boss",1. if not boss.is_empty() else 0.)
func along(u:float)->Vector3:   ## a point on the weapon, 0 at the hand, 1 at its tip
	var o:=Vector3(0,tip*u,0) if weapon!="scythe" else Vector3(0,tip*.9,0).lerp(Vector3(34,10,0),u);return global_transform*(wr.transform*o)
static func colors(l:Dictionary)->Dictionary:
	var I:Dictionary=Bank.info;var sk_:Array=I.skin[l.get("skin","light")];var hr:Array=I.hair[l.get("hair","blue")];var cl:Array=I.cloth[l.get("cloth","red")];var o:={"skin":sk_[0],"face":sk_[1],"lip":[sk_[2]],"cloth":cl[0],"clothD":cl[1]}
	var mixf:=func(a:float,r:Array)->Array:
		var q:=[];for i in 5:q.append(Color.html(r[i]).lerp(Color.html(sk_[1][i]),a).to_html(false))
		return q
	o["stub"]=mixf.call(.70,[hr[1],hr[1],hr[1],hr[1],hr[1]]);o["fade"]=mixf.call(.42,hr);o["buzzm"]=mixf.call(.22,hr)
	for n in["xhair","brow"]:o[n]=hr
	o["tacheM"]=[hr[1],hr[1],hr[2],hr[3],hr[4]];var dk:bool=l.get("skin","light") in["brown","deep"];o["iris"]=["26110f" if dk and l.get("eyes","blue")=="brown" else I.eyes[l.get("eyes","blue")]]
	if dk:o["lash"]=["2a1618"];o["white"]=["efe0d6"]
	if l.has("stand"):for k in["skin","skinT","skinD","cloth","clothD"]:o[k]=Stands.WOOD
	if l.has("shut"):o["iris"]=[sk_[1][2]];o["white"]=[sk_[1][2]]
	return o
## the cloth of a cape: one sheet for all, hung on the cape's joints, with the picture of its tier
var cloak:MeshInstance3D
static var sheet_:ArrayMesh;static var cape_info:Dictionary
const LINING:={1:"1d3f2a",2:"3c475a",3:"1b4c60",4:"1c0c38",5:"7a1e10",6:"1c1650"}
func _cloak(k:int)->void:
	if cloak==null:cloak=MeshInstance3D.new();sk.add_child(cloak);cloak.skin=body.skin;cloak.skeleton=NodePath("..");cloak.custom_aabb=body.custom_aabb
	if sheet_==null:sheet_=_sheet()
	if cape_info.is_empty():cape_info=JSON.parse_string(FileAccess.get_file_as_string("res://data/capes.json"))
	cloak.mesh=sheet_;cloak.visible=true;var m:=ShaderMaterial.new();m.shader=preload("res://shaders/cape.gdshader");var o:Array=cape_info[str(k)];m.set_shader_parameter("tex",World.tex("res://art/cape/cape-%d.png"%k))
	if k in[4,6]:m.set_shader_parameter("sky",World.tex("res://art/cape/spin-%d.png"%k));m.set_shader_parameter("mask",World.tex("res://art/cape/mask-%d.png"%k))
	m.set_shader_parameter("org",Vector4(o[0],o[1],o[2],o[3]));m.set_shader_parameter("kind",k);m.set_shader_parameter("lining",Color(LINING[k]));cloak.material_override=m
func _sheet()->ArrayMesh:
	var c0:int=ix.cape0;var top:=P[c0+1];var d:=(P[c0+1]-P[c0+13]).normalized();var F:=frame(d,Vector3(0,0,-1));var NX:=22;var NY:=34;var L:=25.;var V:=PackedVector3Array();var UV_:=PackedVector2Array();var B:=PackedInt32Array();var W:=PackedFloat32Array();var I:=PackedInt32Array();var N:=PackedVector3Array()
	var at:=func(x:float,y:float)->Vector3:   # y: how far down the cloth
		var h:=clampf(y/L,0.,1.2);var w:=6.2+5.*pow(minf(h,1.),.8);var q:=clampf(x/w,-1.15,1.15);var z:=.9*h*cos(3.*PI*q)-2.6*q*q*(1.+.5*h)-.96*sin(minf(h,1.)*PI);var o:=maxf(y-26.,0.)
		return top+F*Vector3(x,-(y-o*o*.045),z+o*o*.055)   # what falls off the hem drifts outward
	for j in NY+1:
		for i in NX+1:
			var x:=(float(i)/NX*2.-1.)*12.6;var y:=-1.2+float(j)/NY*37.2;var v:Vector3=at.call(x,y);V.append(v);UV_.append(Vector2(-x,y));var a:Vector3=at.call(x+.3,y)-at.call(x-.3,y);var b:Vector3=at.call(x,y+.3)-at.call(x,y-.3);var n:=a.cross(b).normalized();N.append(n if n.z<0. else -n)
			var u:=clampf((top.y-v.y)/5.,0.,4.);var r:=mini(int(u),3);var f:=u-r;var xx:=v.x/(6.+u*1.1);var xl:=clampf(-xx,0.,1.);var xr:=clampf(xx,0.,1.);var side:=0 if xl>xr else 2;var ws:=maxf(xl,xr)
			for e in[[r*3+1,(1.-ws)*(1.-f)],[r*3+side,ws*(1.-f)],[r*3+4,(1.-ws)*f],[r*3+3+side,ws*f]]:B.append(c0+int(e[0]));W.append(e[1])
	for j in NY:
		for i in NX:var a:=j*(NX+1)+i;var b:=a+NX+1;I.append_array(PackedInt32Array([a,a+1,b,a+1,b+1,b]))
	var A:=[];A.resize(Mesh.ARRAY_MAX);A[Mesh.ARRAY_VERTEX]=V;A[Mesh.ARRAY_NORMAL]=N;A[Mesh.ARRAY_TEX_UV]=UV_;A[Mesh.ARRAY_BONES]=B;A[Mesh.ARRAY_WEIGHTS]=W;A[Mesh.ARRAY_INDEX]=I;var m:=ArrayMesh.new();m.add_surface_from_arrays(Mesh.PRIMITIVE_TRIANGLES,A);return m
func play(a:String,len:float,loop:=false)->void:act=a;act_t=0.;act_len=len;act_loop=loop
func stop()->void:act=""
func hit(dir:Vector3)->void:flinch_v+=dir.rotated(Vector3.UP,-shown_yaw)*9.
var guard_v:=0.   ## a blow against the shield
func guard_hit()->void:guard_v=1.
func dash(kind:String,len:float)->void:dash_kind=kind;dash_t=0.;dash_len=len
func _cb(a:PackedVector3Array,i:int)->Basis:
	var r:=i/3;var c:=i%3;var up:=(a[i-3]-a[i]) if r>0 else (a[i]-a[i+3]);var sd:=a[r*3+mini(c+1,2)]-a[r*3+maxi(c-1,0)];return frame(up,sd.cross(up))
## how loose the walk is: hips and shoulders turn against each other, the chest, the arms and the head follow the step a little late, and starts and stops swing through
static var flow:=1.
var sway:=Vector2.ZERO;var sway_v:=Vector2.ZERO;var last_lv:=Vector2.ZERO
func lz(a_:float,b_:float)->float:return lerpf(a_,b_,flow)
func tick(dt:float)->void:
	t+=dt;turn(dt)
	if act in["sp_spin","sp_scythe"]:rotation.y+=TAU*smoothstep(.16,.70,act_t+dt/act_len)   # one whole turn, blade out
	var lv:=vel.rotated(Vector3.UP,-shown_yaw)/Bank.U    # units per second, in the figure's own directions
	var sp:=lv.length();move_w=damp(move_w,clampf(sp/70.,0.,1.),14.,dt);sneak=damp(sneak,1. if want_sneak else 0.,10.,dt);block=damp(block,1. if want_block else 0.,70. if want_block else 16.,dt);guard_v=damp(guard_v,0.,11.,dt);kneel=damp(kneel,1. if want_kneel else 0.,7.,dt)
	lean_v=lean_v.lerp(Vector2(lv.x,lv.z)/140.,1.-exp(-9.*dt))
	var dlv:=Vector2(lv.x,lv.z)-last_lv;last_lv=Vector2(lv.x,lv.z);sway_v-=dlv.limit_length(90.)*.030*flow;var ns:=clampi(ceili(dt/.02),1,8)
	for _i in ns:sway_v+=(-sway*130.-sway_v*12.)*dt/ns;sway+=sway_v*dt/ns
	sway=sway.limit_length(.30)
	var mdir:=lv/sp if sp>4. else Vector3(0,0,1)
	# the hips turn toward the way it walks, and walks backward when that is shorter
	var ma:=atan2(mdir.x,mdir.z) if sp>4. else 0.
	if absf(ma)>1.95:ma=wrapf(ma+PI,-PI,PI)
	tw=damp(tw,clampf(ma,-1.0,1.0)*move_w,12.,dt)
	var fast:=clampf(sp/140.,0.,1.);var cyc:=lerpf(32.,63.,clampf(sp/140.,0.,1.2));phase=fposmod(phase+sp*dt/cyc,1.)
	var duty:=lerpf(.60,.36,fast);var A:=cyc*duty*.5
	flinch_v+=(-flinch*220.-flinch_v*20.)*dt;flinch+=flinch_v*dt
	# hips
	# walking: tallest over the standing leg. running: sinks a little into each step, tallest between two steps
	var bob:=lerpf(cos((phase*2.-duty)*TAU)*lz(.7,1.05),-cos((phase*2.-.30)*TAU)*lz(1.05,1.75),fast)*move_w;var br:=sin(t*2.1)*.35*(1.-move_w);var crouch:=sneak*3.4+block*2.3+move_w*.25-.9
	var rl:=0.   # how far it is curled up in a roll
	if dash_t>=0. and dash_kind=="roll":var q:=dash_t+dt/dash_len;rl=ease3(q/.30)*(1.-ease3((q-.62)/.38))
	var hip:=Vector3(sin(phase*TAU)*lz(.55,.95)*move_w,P[ix.hips].y+.5-crouch+bob+br*.4,0.)
	hip.x+=flinch.x*.12;hip.z+=flinch.z*.12
	hip.y=lerpf(hip.y,13.,rl);var k:=ease3(kneel);hip.y=lerpf(hip.y,10.4,k);hip.z=lerpf(hip.z,-1.,k);seat_w=damp(seat_w,1. if seat>0. else 0.,7.,dt);var sk_:=ease3(seat_w);hip.y=lerpf(hip.y,(seat if seat>0. else 11.)+2.6,sk_)
	# running move
	var base:=rest_pose();var key:=base
	if act!="":
		act_t+=dt/act_len
		if act_t>=1.:
			if act_loop:act_t=fmod(act_t,1.)
			else:act=""
	act_w=damp(act_w,1. if act!="" else 0.,26. if act!="" else 9.,dt)
	if act!="":key=Moves.sample(act,act_t);_key=key
	elif act_w>.01:key=_key
	else:key=base
	var b:=block*(1.-act_w);var bl:=Moves.block(weapon)
	var tR:Vector3=(base.r as Vector3).lerp(bl.r,b).lerp(key.r,act_w);var tL:Vector3=(base.l as Vector3).lerp(bl.l,b).lerp(key.l,act_w)
	var td:Vector3=((base.d as Vector3).lerp(bl.d,b)).lerp(key.d,act_w);var tn:Vector3=((base.n as Vector3).lerp(bl.n,b)).lerp(key.n,act_w);var te:Vector3=((base.e as Vector3).lerp(bl.e,b)).lerp(key.e,act_w)
	var ty:float=lerpf(lerpf(base.y,bl.y,b),key.y,act_w);var tp:float=lerpf(lerpf(base.p,bl.p,b),key.p,act_w);var tz:float=key.get("z",0.)*act_w;var tc:float=key.get("c",0.)*act_w
	var kk:=1.-exp(-38.*dt);hR=hR.lerp(tR,kk);hL=hL.lerp(tL,kk);dR=dR.lerp(td,kk);nR=nR.lerp(tn,kk);dL=dL.lerp(te,kk);c_yaw=lerpf(c_yaw,ty,kk);c_lean=lerpf(c_lean,tp,kk)
	hip.z+=tz;hip.y-=tc
	var swing:=sin(phase*TAU)*move_w;var late:=sin((phase-.045*flow)*TAU)*move_w;var free_:=1.-act_w*.8
	var pB:=Basis(Vector3.UP,tw*.75+deg_to_rad(c_yaw)*.35+swing*lz(.17,.27))*Basis(Vector3.RIGHT,lean_v.y*lz(.05,.08)+sway.y*.5+sneak*.12+rl*.35)*Basis(Vector3.BACK,-lean_v.x*.07-sway.x*.5+cos(phase*TAU)*lz(.055,.095)*move_w)
	var chestp:=hip+pB*(P[ix.chest]-P[ix.hips])
	var cB:=Basis(Vector3.UP,deg_to_rad(c_yaw)+tw*.15-late*lz(.30,.47)*free_)*Basis(Vector3.RIGHT,deg_to_rad(c_lean)+lean_v.y*lz(.09,.15)*lz(1.,free_)+sway.y+rl*1.05+sneak*.34+k*.28-flinch.z*.035+br*.02+cos((phase*2.-.22)*TAU)*lz(.035,.075)*move_w)*Basis(Vector3.BACK,-lean_v.x*lz(.12,.17)-sway.x+flinch.x*.035-cos((phase-.08)*TAU)*lz(.045,.085)*move_w)
	var headp:=chestp+cB*(P[ix.head]-P[ix.chest])+Vector3(0,cos((phase*2.-.52)*TAU)*.38*flow*move_w,0)
	head_y=lerpf(head_y,look_at_y,1.-exp(-5.7*dt));var hB:=Basis(Vector3.UP,deg_to_rad(c_yaw)*.25-sin((phase-.09)*TAU)*lz(.05,.10)*move_w+head_y)*Basis(Vector3.RIGHT,-(.30 if brim else .19)+deg_to_rad(c_lean)*.2+lean_v.y*.02-sway.y*.6+cos((phase*2.-.42)*TAU)*lz(.03,.065)*move_w+rl*1.5+k*.5-flinch.z*.05+sin(t*2.1+.7)*.012+sin(t*7.)*.03*talk)*Basis(Vector3.BACK,sin(t*.9)*.02+cos((phase-.16)*TAU)*lz(.02,.055)*move_w-lean_v.x*.05+sway.x*.5+sin(t*4.3)*.03*talk)
	g[ix.root]=Transform3D();g[ix.hips]=Transform3D(pB,hip);g[ix.chest]=Transform3D(cB,chestp);g[ix.head]=Transform3D(hB,headp)
	# legs
	var feet:=[Vector3.ZERO,Vector3.ZERO]
	for q in 2:
		var s:="R" if q==0 else "L";var sg:=-1. if q==0 else 1.;var ph:=fposmod(phase+(.5 if q==1 else 0.),1.)
		var th:Vector3=hip+pB*(P[ix["th"+s]]-P[ix.hips]);var off:=0.;var lift:=0.;var pit:=0.
		var hl:=2.9*lerpf(.45,1.,fast)   # the heel comes up before the toes leave the ground
		if ph<duty:var u:=ph/duty;off=A*(1.-2.*u)-1.3*fast;var e:=ease3((u-.5)*2.);lift=hl*e;pit=lerpf(-.26*(1.-ease3(u*5.)),.72,e)
		else:
			var u:=(ph-duty)/(1.-duty);var e:=u*u*(3.-2.*u);off=A*(-1.+2.*e)-1.3*fast;lift=hl*(1.-u)*(1.-u)+sin(pow(u,.8)*PI)*lerpf(2.4,5.2,fast);pit=lerpf(.72,-.26,ease3(u*1.15))+sin(u*PI)*.25*fast
		var st:=ph<duty and move_w>.4
		if st and not _st[q]:foot_hit+=1
		_st[q]=st
		var stand:=Vector3(sg*(3.3*build[6]+block*1.2+sneak*.5+tc*.25),2.6,(1.6 if q==1 else -1.5)*(1.+block*1.4)+tz*(.9 if q==1 else -.2));stand=stand.rotated(Vector3.UP,deg_to_rad(c_yaw)*.12)
		var run:=Vector3(sg*2.9*build[6],2.6+lift,0).rotated(Vector3.UP,tw*.7)+mdir*off
		var f:=stand.lerp(run,move_w);f=f.lerp(Vector3(sg*4.2,2.2,-7.6),k);pit=lerpf(pit*move_w,1.25,k);f=f.lerp(Vector3(sg*3.1,2.6,hip.z+l1l*.95+1.),sk_);pit*=1.-sk_
		var dd:=f-th
		if dd.length()>l1l+l2l-.1:f=th+dd.normalized()*(l1l+l2l-.1)
		var kn:=ik(th,f,l1l,l2l,pB*Vector3(sg*(.25+block*.3),0.,1.)+Vector3(0,.05,0))
		limb(ix["th"+s],ix["shin"+s],th,kn,f,pB,P[ix["foot"+s]]);g[ix["foot"+s]]=Transform3D(Basis(Vector3.UP,tw*.8+sg*.10+deg_to_rad(c_yaw)*.15)*Basis(Vector3.RIGHT,pit),f);feet[q]=f
		# plates on the hips follow the leg, but only outward and part of the way
		var hx:=hip+pB*(P[ix["tas"+s]]-P[ix.hips]);var up:=arc(pB*Vector3(sg*.12,-1,.05),(kn-th).normalized()*.62+pB*Vector3(sg*.16,-1,0.)*.6);g[ix["tas"+s]]=Transform3D(up*pB,hx)
	# front cloth lies over whichever knee is further forward
	var lp:=hip+pB*(P[ix.loin]-P[ix.hips]);var iB:=pB.inverse();var zk:=0.
	for s in["R","L"]:var q:Vector3=iB*(g[ix["shin"+s]].origin-lp);zk=maxf(zk,(q.z+3.3)/maxf(-q.y,2.5)-.22)
	_loin=damp(_loin,clampf(atan(zk),-.05,1.35),30.,dt);g[ix.loin]=Transform3D(pB*Basis(Vector3.RIGHT,-_loin),lp)
	_robe(dt,hip,pB,lv,feet)
	# arms
	var two:=TWO.has(weapon) and wr.mesh!=null
	for q in 2:
		var s:="R" if q==0 else "L";var sg:=-1. if q==0 else 1.
		var S:Vector3=chestp+cB*((P[ix["arm"+s]]-P[ix.chest])*Vector3(build[0],1.,1.));var h:Vector3=hR if q==0 else hL
		h=chestp+cB*h
		var R_:=l1a+l2a-.15
		if q==1:   # the left hand takes the shaft at the nearest place that it can really reach, or lets go of it
			var hold:=0.
			if two:
				var W_:Array=TWO[weapon];var o_:Vector3=g[ix.handR].origin-S;var along:=o_.dot(wB.y);var gap:=(o_-wB.y*along).length();var Rr:=R_-.25
				if gap<Rr:
					var half_:=sqrt(Rr*Rr-gap*gap);var from_:=maxf(W_[0],-along-half_);var to_:=minf(W_[1],-along+half_)
					if from_<=to_:
						hold=1.;var s_:=clampf(W_[2],from_,to_);two_s=s_ if two_w<.02 else damp(two_s,s_,30.,dt)
			two_w=damp(two_w,hold,16. if hold>0. else 12.,dt)
			if two_w>.002 and two:h=h.lerp(g[ix.handR].origin+wB.y*two_s+(wB.z*2.4 if weapon=="ak" else Vector3.ZERO),ease3(two_w))
		var v:=h-S
		if v.length()>R_:h=S+v.normalized()*R_
		var pole:=cB*Vector3(sg*.75,-.75,-.55);var el:=ik(S,h,l1a,l2a,pole);var rest_end:=P[ix["hand"+s]]
		limb(ix["arm"+s],ix["fore"+s],S,el,h,cB,rest_end)
		g[ix["sh"+s]]=Transform3D(cB.slerp(g[ix["arm"+s]].basis.orthonormalized(),.45),S)
		var u:=(h-el).normalized()
		if q==0:wB=frame(cB*dR,cB*nR)
		var hd:Vector3=wB.y if q==0 else (cB*dL).normalized().lerp(wB.y,ease3(two_w) if two else 0.)
		if q==0 and weapon=="ak" and wr.mesh!=null:hd=(wB.z+wB.y*.2).normalized()   # a pistol grip stands upright in the fist
		var u0:Vector3=(rest_end-P[ix["fore"+s]]).normalized();var B0:=frame(Vector3.BACK,u0)
		if absf(hd.normalized().dot(u))>.93:hd=(hd.normalized()+Vector3(0,.0,0)+wB.x*.5).normalized()
		g[ix["hand"+s]]=Transform3D(frame(hd,u)*B0.inverse(),h)
	# shield on the left arm
	var sh_n:=(cB*Vector3(.62,.02,.78)).lerp(Vector3(-.05,.04,1.),b).normalized();g[ix.shield]=Transform3D(frame(Vector3(0,1,0).lerp(cB.y,.5),sh_n),g[ix.handL].origin)
	if bearded:_beard(dt,cB,chestp,hB,headp,clampf(rl*1.4,0.,1.))
	# rolling
	rootT=Transform3D()
	if dash_t>=0.:
		dash_t+=dt/dash_len
		if dash_t>=1.:dash_t=-1.;roll_y=-1.
	var roll:=0.
	if dash_t>=0. and dash_kind=="roll":
		roll=rl
		_tuck(roll,hip,pB,cB,chestp)
		var an:=TAU*ease3((dash_t-.04)/.88);var cen:=(g[ix.hips].origin+g[ix.head].origin)*.5+Vector3(0,1.5,1.);var B:=Basis(Vector3.RIGHT,an);var low:=0.
		for i in[ix.footR,ix.footL,ix.shinR,ix.shinL,ix.hips]:low=minf(low,(B*(g[i].origin-cen)).y-3.4)
		for p in[Vector3(0,15,-7),Vector3(0,14,5),Vector3(0,7,-8)]:low=minf(low,(B*(g[ix.head]*p-cen)).y)
		for p in[Vector3(0,8,-6),Vector3(0,1,-6)]:low=minf(low,(B*(g[ix.chest]*p-cen)).y)
		var hc:=lerpf(cen.y,-low+.4,ease3(roll*1.6));roll_y=hc if roll_y<0. else lerpf(roll_y,hc,1.-exp(-34.*dt));hc=lerpf(cen.y,roll_y,ease3(roll*3.));rootT=Transform3D(B,Vector3(0,hc,0)-B*Vector3(0,cen.y,cen.z)+Vector3(0,0,cen.z));
		for i in g.size():g[i]=rootT*g[i]
	hide_w=damp(hide_w,0. if roll>.05 or kneel>.5 or act.begins_with("free") else 1.,30.,dt)
	_cape(dt,roll,feet)
	_hands()
	push()
	var slide:float=key.get("s",0.)*act_w
	if weapon in["scythe","staff"] and wr.mesh!=null and act_w<.99 and roll<.05 and wB.y.y>.3:   # a long pole slides up through the hands before it sinks into the ground
		var lowy:float=g[ix.handR].origin.y+wB.y.y*(wr.mesh.get_aabb().position.y+slide);if lowy<.5:slide+=(.5-lowy)/wB.y.y*(1.-act_w)
	wr.visible=wr.mesh!=null and hide_w>.03;wr.transform=Transform3D((rootT.basis*wB).scaled_local(Vector3.ONE*maxf(hide_w,.01)),g[ix.handR].origin+rootT.basis*wB.y*slide)
	var wL:=frame(cB*dL,cB*Vector3(-nR.x,nR.y,nR.z));wl.visible=wl.mesh!=null and hide_w>.03;wl.transform=Transform3D((rootT.basis*wL).scaled_local(Vector3.ONE*maxf(hide_w,.01)),g[ix.handL].origin)
	if is_inside_tree() and trail.is_inside_tree():
		var on:bool=act!="" and Moves.live(act,act_t);var w:=global_transform
		if weapon in["dagger","knucks"] and Moves.left(act):trail.add(w*(wl.transform*Vector3(0,tip*.35,0)),w*(wl.transform*Vector3(0,tip*1.04,0)),on,dt)
		elif weapon=="scythe":trail.add(w*(wr.transform*Vector3(16,24,0)),w*(wr.transform*Vector3(34,10,0)),on,dt)
		else:trail.add(w*(wr.transform*Vector3(0,tip*.35,0)),w*(wr.transform*Vector3(0,tip*1.04,0)),on,dt)
## Long beards. They hang from three joints under the chin, lie on whatever is worn on the chest, and swing a little after every step and turn.
## bf: how far the chest stands out, one number for each unit of height, from 14 below the chest joint upward. ba, bs: how far each joint swings to the front and to the side
var bearded:=false;var b_init:=false;var bf:=PackedFloat32Array();var b_thick:=1.3;var b_yaw:=0.
var ba:=PackedFloat32Array([0,0,0]);var bav:=PackedFloat32Array([0,0,0]);var bs:=PackedFloat32Array([0,0,0]);var bsv:=PackedFloat32Array([0,0,0])
static var fronts:={}
func _front_of(parts:Array)->void:
	bf.resize(30);bf.fill(3.);b_thick=1.75 if look.beard=="viking" else 1.35
	for q in parts:
		if not q[1] in["chest","under","legs","clasp","loin"]:continue
		var key:=str(q[0])+":"+str(q[1])
		if not fronts.has(key):
			var f:=PackedFloat32Array();f.resize(30);f.fill(0.);var a:=Bank.part(q[0],q[1]);var c:=P[ix.chest]
			if not a.is_empty():
				for v:Vector3 in a[0]:
					if absf(v.x)<2.4 and v.z>0.:var i:=int(v.y-c.y+14.);if i>=0 and i<30:f[i]=maxf(f[i],v.z)
			fronts[key]=f
		var f_:PackedFloat32Array=fronts[key]
		for i in 30:bf[i]=maxf(bf[i],maxf(f_[i],maxf(f_[maxi(i-1,0)],f_[mini(i+1,29)])))
func _beard(dt:float,cB:Basis,chestp:Vector3,hB:Basis,headp:Vector3,roll:float)->void:
	var iB:=cB.inverse();var free:=func(q:Vector3,r:float)->float:   # how far a point is clear of the chest
		var l:Vector3=iB*(q-chestp);var i:=clampf(l.y+14.,0.,28.99);var k:=int(i);return l.z-lerpf(bf[k],bf[k+1],i-k)*build[1]-r
	var yaw:=atan2(hB.z.x,hB.z.z);var cy:=atan2(cB.z.x,cB.z.z);yaw=lerpf(cy,yaw,.5);var Y:=Basis(Vector3.UP,yaw)   # it lies on the chest, so it turns only half as far as the head
	var face:=shown_yaw+rotation.y+yaw
	if not b_init:
		b_init=true;b_yaw=face
		for i in 3:ba[i]=-.2;bav[i]=0.;bs[i]=0.;bsv[i]=0.
	var spin:=clampf(angle_difference(b_yaw,face)/maxf(dt,.001),-9.,9.);b_yaw=face;var lv:=vel.rotated(Vector3.UP,-shown_yaw-yaw)/Bank.U/140.;var step:=cos((phase*2.-.30)*TAU)*move_w
	var p:=headp+hB*(P[ix.bea0]-P[ix.head]);var n:=clampi(ceili(dt/.017),1,12);var h:=dt/n;var L:=P[ix.bea0].distance_to(P[ix.bea1])
	var low:float=free.call(p,b_thick)
	if low<0.:p+=cB.z*minf(-low,3.)
	for i in 3:
		var to:=-.27-.13*i-lv.z*(.10+.10*i)+step*(.05+.04*i);var si:=-lv.x*(.22+.12*i)-spin*(.035+.02*i)+sin(phase*TAU)*.05*i*move_w+sin(t*1.7-i*.8)*.012
		var k:=15.-2.5*i
		for _j in n:bav[i]+=((to-ba[i])*k*k-bav[i]*k*.62)*h;ba[i]+=bav[i]*h;bsv[i]+=((si-bs[i])*k*k-bsv[i]*k*.62)*h;bs[i]=clampf(bs[i]+bsv[i]*h,-.55,.55)
		var r:=b_thick*(1.-.14*i);var dir:=func(a:float)->Vector3:return Y*Vector3(sin(bs[i]),-cos(a)*cos(bs[i]),sin(a))
		var ok:=func(a:float)->bool:var d:Vector3=dir.call(a);return free.call(p+d*L,r)>=0. and free.call(p+d*L*.5,r)>=-.15
		var a:=clampf(ba[i],-.7,1.2)
		if not ok.call(a):
			var hi:=a
			while hi<1.35 and not ok.call(hi):hi+=.12
			var lo:=hi-.12
			for _j in 4:
				var mid:=(lo+hi)*.5
				if ok.call(mid):hi=mid
				else:lo=mid
			a=hi;ba[i]=a;bav[i]=maxf(bav[i],0.)*.3
		var B:=Y*Basis(Vector3.BACK,bs[i])*Basis(Vector3.RIGHT,-a);B=Basis(B.get_rotation_quaternion().slerp(hB.get_rotation_quaternion(),roll))
		g[ix.bea0+i]=Transform3D(B,p);p+=B*Vector3(0,-L,0)
## each hand has two shapes: closed around something, or open and at rest. The one that is not shown is tucked away inside the wrist
func holds(s:String)->bool:
	if act in["kn1","kn2","kn3","sp_slam"]:return true
	if weapon=="gloves":return false   # magic comes out of open palms
	var held:=hide_w>.5 and wr.mesh!=null
	if act.begins_with("free"):return act=="free_climb" or act=="free_drink" and s=="R"
	if s=="R":return held or block>.5
	if shielded:return true
	return held and (wl.mesh!=null or two_w>.35 or act!="" and weapon in["bow","slingshot","blowgun"]) or block>.5
var shielded:=false
func _hands()->void:
	for s in["R","L"]:
		var b:=holds(s);var h:=g[ix["hand"+s]];var away:=Transform3D(h.basis.scaled_local(Vector3.ONE*.001),h.origin+(g[ix["fore"+s]].origin-h.origin).normalized()*1.6);g[ix["grip"+s]]=h if b else away;g[ix["rest"+s]]=away if b else h
var _key:={}
var _loin:=0.
var wB:=Basis()
var rootT:=Transform3D()
func _tuck(w:float,hip:Vector3,pB:Basis,cB:Basis,ch:Vector3)->void:
	for q in 2:
		var s:="R" if q==0 else "L";var sg:=-1. if q==0 else 1.
		var th:=g[ix["th"+s]].origin;var f:=g[ix["foot"+s]].origin.lerp(hip+Vector3(sg*3.4,-6.4,3.5),w);var kn:=ik(th,f,l1l,l2l,Vector3(sg*.35,.35,1.));limb(ix["th"+s],ix["shin"+s],th,kn,f,pB,P[ix["foot"+s]]);g[ix["foot"+s]].origin=f
		var S:=g[ix["arm"+s]].origin;var h:=g[ix["hand"+s]].origin.lerp(ch+Vector3(sg*7.2,-1.5,8.5),w);var el:=ik(S,h,l1a,l2a,cB*Vector3(sg*.9,-.4,-.3));limb(ix["arm"+s],ix["fore"+s],S,el,h,cB,P[ix["hand"+s]]);g[ix["hand"+s]].origin=h
	g[ix.shield].origin=g[ix.handL].origin;g[ix.shield].basis=frame(Vector3.UP,Vector3(.8,0,.6))
func rest_pose()->Dictionary:
	var s:=sin(phase*TAU);var a:Dictionary=Moves.idle(weapon);var r:Dictionary=Moves.run(weapon);var m:=move_w*(1.-sneak*.6);var o:={}
	for n in["r","l","d","n","e"]:o[n]=(a[n] as Vector3).lerp(r[n],m)
	o.y=lerpf(a.y,r.y,m);o.p=lerpf(a.p,r.p,m)
	var br:=sin(t*2.1);o.r+=Vector3(0,br*.28,0)*(1.-m);o.l+=Vector3(0,sin(t*2.1-.5)*.28,0)*(1.-m)
	var sw:float=r.get("sw",1.)*m*lerpf(1.,.4,sneak);var s2:=sin((phase-.055*flow)*TAU);var up:=lz(.9,2.3);var am:=lz(7.2,8.4)   # the arm in front comes up and in, the one behind stays low
	o.r+=Vector3(maxf(-s2,0.)*1.5*flow,maxf(-s2,0.)*up+maxf(s2,0.)*.8,-s2*am)*sw;o.l+=Vector3(-maxf(s2,0.)*1.5*flow,maxf(s2,0.)*up+maxf(-s2,0.)*.8,s2*am)*sw*minf(1.6,float(r.get("swl",1.)))
	if sw<.3*m:o.r+=Vector3(0,cos((phase*2.-.30)*TAU)*.55,0)*flow*m;o.l+=Vector3(0,cos((phase*2.-.30)*TAU)*.55,0)*flow*m
	var dip:float=float(r.get("dip",0.))*m*s;o.d=(o.d+Vector3(0,-dip+(sneak*.42 if weapon=="sword" else 0.),0)).normalized();o.e=(o.e+Vector3(0,dip,0)).normalized()
	if talk>.01 and weapon=="":o.r+=Vector3(2,3+sin(t*5.)*1.5,4)*talk
	return o
func _robe(dt:float,hip:Vector3,pB:Basis,lv:Vector3,feet:Array)->void:
	var iB:=pB.inverse();var pts:=[]
	for s in["R","L"]:pts.append([iB*(g[ix["shin"+s]].origin-hip),3.1]);pts.append([iB*(g[ix["foot"+s]].origin-hip),2.6])
	var tr:=Vector2(lv.x,lv.z)/140.;var n:=clampi(ceili(dt/.02),1,12);var h:=minf(dt/n,.02)   # small steps, a slow computer must not fling the skirt
	for i in 12:
		var a:=TAU*i/12.;var d:=Vector3(sin(a),0,cos(a));var need:=0.
		for q in pts:
			var p:Vector3=q[0];var dep:=maxf(-p.y,4.);var e:=maxf(p.x*d.x+p.z*d.z,0.)+float(q[1]);need=maxf(need,atan((e-(3.6+5.0*dep/16.))/dep))
		var tg:=maxf(need,-.05)+clampf(-(tr.x*d.x+tr.y*d.z)*.30,-.04,.42)+sin(t*3.+i*1.7)*.015
		tg=clampf(tg,-.06,.95);for _k in n:robe_v[i]+=((tg-robe[i])*240.-robe_v[i]*22.)*h;robe[i]+=robe_v[i]*h
		if robe[i]<need:robe[i]=lerpf(robe[i],need,1.-exp(-40.*dt))
	for i in 12:
		var a:=TAU*i/12.;var v:=(robe[(i+11)%12]+robe[i]*2.+robe[(i+1)%12])*.25;var ax:=Vector3(cos(a),0,-sin(a));var j:int=ix.robe0+i;g[j]=Transform3D(pB*Basis(ax,-maxf(v,robe[i]*.92)),hip+pB*(P[j]-P[ix.hips]))
## The cape. Every row of the cloth swings after the row above it, a little later and a little farther, and waves run down it
## while the hero moves. ca: how far each row stands out to the back, cs: how far it hangs to the side (radians)
var ca:=PackedFloat32Array([0,0,0,0,0]);var cav:=PackedFloat32Array([0,0,0,0,0]);var cs:=PackedFloat32Array([0,0,0,0,0]);var csv:=PackedFloat32Array([0,0,0,0,0])
var c_wind:=Vector2.ZERO;var c_wave:=0.;var c_leg:=0.;var c_yaw0:=0.;var c_turn:=0.;var c_curl:=0.
func _cape(dt:float,roll:float,feet:Array)->void:
	var c0:int=ix.cape0;var ch:=g[ix.chest]
	if not cape_on:
		for i in 15:g[c0+i]=Transform3D(ch.basis,ch*(P[c0+i]-P[ix.chest]))
		return
	var lv:=vel.rotated(Vector3.UP,-shown_yaw)/Bank.U;var yaw:=atan2(ch.basis.z.x,ch.basis.z.z)*.75;var face:=shown_yaw+rotation.y+yaw
	if not cape_init:
		cape_init=true;c_wind=Vector2.ZERO;c_turn=0.;c_yaw0=face;c_leg=0.
		for r in 5:ca[r]=.2;cav[r]=0.;cs[r]=0.;csv[r]=0.
	# the wind of its own way: it builds up when the hero sets off, and is still there for a moment when the hero stops
	c_wind=c_wind.lerp(Vector2(lv.x,lv.z)/140.,1.-exp(-7.*dt))
	c_turn=damp(c_turn,clampf(angle_difference(c_yaw0,face)/maxf(dt,.001),-9.,9.),14.,dt);c_yaw0=face
	var w:=c_wind.rotated(yaw);var run_:=clampf(w.length(),0.,1.15);var ahead:=clampf(w.y,-.6,1.15)
	c_wave=fmod(c_wave+dt*(1.5+run_*9.5),TAU*8.)
	var legs:=0.
	for f in feet:legs=maxf(legs,-(f as Vector3).z)
	c_leg=damp(c_leg,maxf(legs-3.,0.),16.,dt)
	var n:=clampi(ceili(dt/.017),1,16);var h:=dt/n
	for s in n:
		for r in range(1,5):
			var to:=.13+.02*r+ahead*(.20+.07*r)+run_*.04+absf(c_turn)*.012*r;var si:=-w.x*(.30+.10*r)-c_turn*.030*r
			if r>1:to=lerpf(to,ca[r-1]+ahead*.05,.45);si=lerpf(si,cs[r-1]*1.15,.45)
			var k:=17.-2.1*r;var d_:=2.*k*(.62-.05*r)
			cav[r]+=((to-ca[r])*k*k-cav[r]*d_)*h;ca[r]=clampf(ca[r]+cav[r]*h,-.4,1.15);csv[r]+=((si-cs[r])*k*k-csv[r]*d_)*h;cs[r]=clampf(cs[r]+csv[r]*h,-.65,.65)
	# from the shoulders down: each corner of the cloth hangs from the one above it
	var robed:bool=(look.get("gear",{}).get("legs",[]) as Array).size()>0 and look.gear.legs[0]=="magic"
	var mage_top:bool=(look.get("gear",{}).get("chest",[]) as Array).size()>0 and look.gear.chest[0]=="magic"
	var T_:=Basis(Vector3.UP,yaw);var loc:=PackedVector3Array();loc.resize(15);var amp:=.022+.115*run_
	for c in 3:loc[c]=ch*(P[c0+c]-P[ix.chest])
	for r in range(1,5):
		for c in 3:
			var i:=r*3+c;var up:=loc[i-3];var L:=absf(P[c0+i].y-P[c0+i-3].y)*1.02
			var wv:=sin(c_wave-r*1.15+(c-1)*.75)*amp*(.35+.42*r)+sin(c_wave*.53-r*.8-(c-1)*1.3)*amp*.35*r;var a_:=ca[r]+wv+(.05*run_*(5-r)*.5 if c==1 else 0.);var b_:=cs[r]+sin(c_wave*.7-r*.9+c*.6)*amp*.25*r
			var out:=T_*Vector3(0,0,-1);var lim:=4.9+r*.55+c_leg*clampf((r-1.)/3.,0.,1.)*.8   # stay behind the body and the legs
			if robed:lim=maxf(lim,4.6+r*1.55+maxf(robe[6],0.)*4.5*r)
			if r<2 and mage_top:lim=maxf(lim,7.2)   # over the collar of a robe
			if c!=1:lim*=.86
			var least:=asin(clampf((lim-up.dot(out))/L,-.6,.92));var gap:=a_-least;a_=least+(gap+sqrt(gap*gap+.02))*.5   # it leans on them softly, without a jolt
			a_=minf(a_,1.22);var wide:=(P[c0+i].x-P[c0+i-3].x)
			var q:=up+T_*Vector3(wide+sin(b_)*L*cos(a_),-cos(a_)*cos(b_)*L,-sin(a_)*L);q.y=maxf(q.y,1.6);loc[i]=q
	var curl:=ease3(roll*1.5);c_curl=curl if curl>c_curl else damp(c_curl,curl,9.,dt)
	if c_curl>.004:
		var hb:=g[ix.hips]
		for i in 15:   # in a roll the cape lies around the back
			var r:=i/3;var x:float=P[c0+i].x;var q:=ch*(P[c0+i]-P[ix.chest])
			if r>1:q=(ch*Vector3(x*.8,-1.5,-6.2)).lerp(hb*Vector3(x*.75,[0.,0.,3.5,-1.5,-6.][r],[0.,0.,-6.6,-6.8,-3.5][r]),[0.,0.,.5,1.,1.][r])
			loc[i]=loc[i].lerp(q,c_curl)
	for i in 15:g[c0+i]=Transform3D(_cb(loc,i)*cbind[i].inverse(),loc[i])
func settle()->void:cape_init=false;hide_w=1.
func hand_tip()->Vector3:return global_transform*(wr.transform*Vector3(0,tip,0))
