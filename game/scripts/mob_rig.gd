class_name MobRig extends Rig
## Every creature and townsperson. Bones are moved by code: feet stay on the ground, bodies lean, tails and cloth lag behind.
const PARENT:={"neck":"body","jaw":"head","tail":"body","tail2":"tail","tail1":"body","tail3":"tail2","tail4":"tail3","armR":"body","armL":"body","armB":"body","foreR":"armR","foreL":"armL","robe":"body","skirt":"body","cape":"body","flame":"body","scarf":"body","horn":"body","ring":"body","crown":"head","rock":"foreR","chain":"body","shield":"foreL","smallR":"body","smallL":"body","wingR":"body","wingL":"body","wingR2":"wingR","wingL2":"wingL","neck2":"body","head2":"neck2","hips":"root","body":"root"}
const CLOTHY:={"tail":.7,"tail1":.6,"tail2":.9,"tail3":1.,"tail4":1.1,"robe":.55,"skirt":.5,"cape":1.,"flame":.8,"scarf":1.2,"horn":.35,"ring":.25,"chain":1.2,"crown":.1}
var slug:="";var kind:="biped"
var par:PackedInt32Array
var E:PackedVector3Array            ## end of each bone at rest
var R:Array[Vector3]=[]             ## turn of each bone: x nod, y turn, z tilt
var S:Array[Vector3]=[]
var vel:=Vector3.ZERO
var legs:=[]                        ## [upper, lower, phase, side]
var leg_len:=20.
var phase:=0.;var move_w:=0.;var run_w:=0.
var act:="";var at:=0.;var tw:=.6;var ts:=.2;var tr:=.5
var w:=0.;               ## -1 wind-up ... +1 strike
var hold:=false                    ## stay at the end of the wind-up
var down:=0.;var want_down:=false
var lag:=Vector3.ZERO;var lag_v:=Vector3.ZERO;var last_v:=Vector3.ZERO;var last_yaw:=0.
var fl:=Vector3.ZERO;var fl_v:=Vector3.ZERO
var talk:=0.;var look_at_y:=0.;var head_y:=0.
var off:=Vector3.ZERO;var rot:=Vector3.ZERO;var sq:=1.
var lift:=0.                       ## height off the ground from hops and leaps
var foot_hit:=0
var seed_:=0.
var lo:Vector3;var hi:Vector3
var spin_n:=1
var turn_w:=0.
var rock_w:=1.                       ## the stone in the hand: gone once it is thrown, and then it picks up the next one
var hide:=[]                       ## parts that are not shown, such as arms under a blanket
var seat:=0.                       ## how high the bench is (in model units); 0 = standing
var seat_w:=0.;var belly:=0.;var bend:=0.;var low_v:={}
var friend:=false                  ## a wisp that needs help burns blue, the others red
func setup(name:String,pal:Dictionary={})->MobRig:
	if name=="weaver":pal={"xhair":Bank.info.hair.silver}   # Polly Esther, as in her picture
	if name=="candle-wisp":pal=Wisp.PAL[friend]
	slug=name;shown_as=DB.spiders() if name in DB.WEAVERS else 0;set_process(name in DB.WEAVERS);var mdl:=name+(DB.spider_tail() if name in DB.WEAVERS else "");var h:=Bank.model("mob/"+mdl);kind=h.kind;make(h.bones.names,h.pos);lo=Vector3(h.lo[0],h.lo[1],h.lo[2]);hi=Vector3(h.hi[0],h.hi[1],h.hi[2]);seed_=randf()*10.
	for i in P.size():
		var e=h.bones.end[i] if h.bones.has("end") and h.bones.end[i]!=null else null
		E.append(Vector3(e[0],e[1],e[2]) if e!=null else P[i]);R.append(Vector3.ZERO);S.append(Vector3.ONE)
	for i in P.size():
		var n:=str(h.bones.names[i]);var p:=""
		if n=="root":p=""
		elif n=="head":p="neck" if ix.has("neck") else ("body" if ix.has("body") else "root")
		elif n=="body":p="hips" if ix.has("hips") else "root"
		elif kind=="snake":p={"s1":"root","s2":"root","s3":"root","s4":"root"}.get(n,"root")
		elif n in["shinR","shinL"] or (n.length()==3 and n[2]=="2") or (n[0]=="S" and n.ends_with("b")):p="root"
		else:p=PARENT.get(n,"body" if ix.has("body") else "root")
		if not ix.has(p):p="body" if ix.has("body") and n!="body" else "root"
		par.append(ix[p] if n!="root" else -1)
	if kind=="quadarm":legs=[["armR","foreR",0.,-1],["armL","foreL",.5,1],["legR","shinR",.55,-1],["legL","shinL",.05,1]]
	elif ix.has("legR") and ix.has("shinR"):legs=[["legR","shinR",0.,-1],["legL","shinL",.5,1]]
	elif ix.has("FR"):legs=[["FR","FR2",0.,-1],["FL","FL2",.5,1],["BR","BR2",.55,-1],["BL","BL2",.05,1]]
	elif kind=="spider":
		for i in 10:
			if ix.has("S%d"%i):legs.append(["S%d"%i,"S%db"%i,.5 if i%2==0 else 0.,sign(P[ix["S%d"%i]].x)])
	var m:=0.
	for q in legs:m+=P[ix[q[0]]].distance_to(P[ix[q[1]]])+P[ix[q[1]]].distance_to(E[ix[q[1]]])
	leg_len=m/maxi(legs.size(),1) if legs.size()>0 else 20.
	var list:=[]
	for p in h.parts:list.append(["mob/"+mdl,p])
	var mt:=Bank.material(Bank.palette(pal) if not pal.is_empty() else null);mats.append(mt);body.mesh=Bank.mesh(list);body.material_override=mt
	if name=="candle-wisp":Wisp.light(self,friend)
	return self
## the spiders of the Loomdeep change into cats or blobs as soon as the setting changes, also while the game waits behind a menu
var shown_as:=0
signal restyled
func _process(_dt:float)->void:
	if slug in DB.WEAVERS and shown_as!=DB.spiders():_restyle()
func _restyle()->void:
	var size_:=scale;var m:=mats.duplicate();var s:=seed_;sk.queue_free();ix={};g.clear();par.clear();E.clear();R.clear();S.clear();legs=[];mats.clear();_fz=-999.;lift=0.
	setup(slug);scale=size_;seed_=s;mats.assign(m);body.material_override=mats[0];tick(0.);restyled.emit()
func _soft(A:float,B:float,tm:float)->void:   ## small habits of the cats and the blobs
	if shown_as==1:
		add("tail",Vector3(0,sin(tm*1.6)*.14,sin(tm*1.6)*.10));add("tail2",Vector3(sin(tm*2.1)*.10,sin(tm*1.6-.8)*.20,0));add("head",Vector3(0,0,sin(tm*.55)*.07*(1.-move_w)*(1.-A)));off.y-=leg_len*.10*A
	else:   # the arms go up before a throw and forward with it, and the whole body breathes
		var up:=.10*sin(tm*2.6)+1.05*A+.25*absf(sin(phase*TAU))*move_w;add("armL",Vector3(-.9*B,-.5*B,up));add("armR",Vector3(-.9*B,.5*B,-up));sq*=1.+sin(tm*2.4)*.022-.08*A+.07*B;rot.z+=sin(tm*1.2)*.03*(1.-move_w)
func has(n:String)->bool:return ix.has(n)
## wind-up, strike and recovery in seconds
func strike(a:String,wind:float,hit:float,rec:float)->void:act=a;at=0.;tw=maxf(wind,.05);ts=maxf(hit,.04);tr=maxf(rec,.05);hold=false
func calm()->void:
	if act!="" and at<tw+ts:at=tw+ts;
func hurt(dir:Vector3,f:=1.)->void:fl_v+=dir.rotated(Vector3.UP,-shown_yaw)*7.*f
func add(n:String,v:Vector3)->void:
	if ix.has(n):R[ix[n]]+=v
func tick(dt:float)->void:
	t+=dt;turn(dt,10.)
	var lv:=vel.rotated(Vector3.UP,-shown_yaw)/Bank.U;var sp:=lv.length()
	move_w=damp(move_w,clampf(sp/40.,0.,1.),10.,dt);run_w=damp(run_w,clampf((sp-90.)/80.,0.,1.),8.,dt);down=damp(down,1. if want_down else 0.,5.,dt);seat_w=damp(seat_w,1. if seat>0. else 0.,6.,dt)
	# springs for everything that hangs loose
	var acc:=(lv-last_v)/maxf(dt,.001);last_v=lv;var dyaw:=wrapf(shown_yaw-last_yaw,-PI,PI)/maxf(dt,.001);last_yaw=shown_yaw
	var goal:=Vector3(clampf(lv.z*.0035,-.3,.5),clampf(-dyaw*.10,-.5,.5),clampf(lv.x*.003,-.3,.3));lag_v+=((goal-lag)*90.-lag_v*11.)*dt;lag+=lag_v*dt
	fl_v+=(-fl*180.-fl_v*17.)*dt;fl+=fl_v*dt
	# wind-up, strike, recovery
	if act!="":
		at+=dt
		if hold and at>tw*.98:at=tw*.98
		if at<tw:w=-ease3(at/(tw*.72))
		elif at<tw+ts:var u:=(at-tw)/ts;w=-1.+2.*(1.-(1.-u)*(1.-u))
		elif at<tw+ts+tr:w=1.-ease3((at-tw-ts)/tr)
		else:act="";w=0.
	else:w=damp(w,0.,12.,dt)
	for i in R.size():R[i]=Vector3.ZERO;S[i]=Vector3.ONE
	off=Vector3.ZERO;rot=Vector3.ZERO;sq=1.
	var A:=maxf(-w,0.);var B:=maxf(w,0.);var tm:=t+seed_
	# loose parts
	for n in CLOTHY:
		if ix.has(n):
			var k:float=CLOTHY[n];var ph:=float(str(n).hash()%7);var up:=-1. if P[ix[n]].y<E[ix[n]].y else 1.
			R[ix[n]]+=Vector3(up*lag.x*k*.75+sin(tm*2.3+ph)*.045*k,lag.y*k,-lag.z*k*.6+cos(tm*1.9+ph)*.04*k)
	var cyc:=leg_len*lerpf(2.6,4.2,run_w);var duty:=lerpf(.60,.38,run_w)
	match kind:
		"hop":cyc=60.
		"float","fly":cyc=90.
		"robe":cyc=34.
		"serp","snake","worm":cyc=55.
	turn_w=damp(turn_w,clampf((absf(dyaw)-.25)*1.6,0.,1.) if kind=="biped" and down<.1 else 0.,8.,dt)   # who turns on the spot takes small steps
	phase=fposmod(phase+maxf(sp,turn_w*leg_len*2.2)*dt/cyc,1.);var ps:=phase*TAU
	var br:=sin(tm*2.)
	head_y=damp(head_y,look_at_y,6.,dt)
	add("head",Vector3(-.06+br*.02+sin(tm*7.)*.035*talk,head_y,sin(tm*.8)*.025+sin(tm*4.1)*.03*talk));add("head2",Vector3(sin(tm*1.6)*.05,sin(tm*1.1)*.12,0));add("jaw",Vector3(.05+sin(tm*2.)*.04+(A*.35+B*.05),0,0))
	call("_"+("biped" if kind in["robe","wyvern","quadarm"] else kind),A,B,ps,tm)
	if shown_as>0:_soft(A,B,tm)
	# hurt and knocked down
	rot+=Vector3(fl.z*.030,0,-fl.x*.030);off+=Vector3(fl.x,0,fl.z)*.8
	var dn:=ease3(down)
	if seat_w>.001:   # on a bench: the hips go down to it, the legs point forward
		var hp:float=P[ix[legs[0][0]]].y if not legs.is_empty() else leg_len
		off.y-=seat_w*maxf(0.,hp-(seat if seat>0. else 11.)-2.);add("armR",Vector3(-.28*seat_w,0,0));add("armL",Vector3(-.28*seat_w,0,0));add("foreR",Vector3(-.5*seat_w,0,0));add("foreL",Vector3(-.5*seat_w,0,0));rot.x+=.03*seat_w
	if dn>.001 and kind=="quad":   # an animal lies on its belly, with its head on the ground
		if low_v.is_empty():_lows()
		belly=lerpf(belly,belly+(_low("body")-.6),.35);bend=clampf(bend+(_low("head")-.8)*.012,-.6,1.5);if down<.02:belly=0.;bend=0.
		off.y-=dn*belly;rot.x*=1.-dn;add("neck",Vector3(bend*dn,0,0));add("head",Vector3(-bend*.62*dn if ix.has("neck") else bend*.5*dn,.10*dn,.06*dn));add("body",Vector3(sin(tm*1.7)*.012*dn,0,0))
	elif dn>.001:
		add("body",Vector3(.30*dn,0,.05*dn));add("head",Vector3(.45*dn,0,0));add("neck",Vector3(.25*dn,0,0));add("armR",Vector3(.15*dn,0,.1*dn));add("armL",Vector3(.15*dn,0,-.1*dn));off.y-=dn*(leg_len*.42 if not legs.is_empty() else maxf(lo.y-1.,0.)*.9+2.)
	_solve(dt,sp,lv,duty,cyc,dn)
	if ix.has("rock"):
		if act in["shoot","throw","roar"] and at>tw+ts*.35:rock_w=0.
		elif act=="":rock_w=minf(1.,rock_w+dt*1.6)
		if rock_w<1.:var r_:Transform3D=g[ix.rock];g[ix.rock]=Transform3D(r_.basis.scaled(Vector3.ONE*maxf(.001,ease3(rock_w))),r_.origin)
	for n in hide:
		if ix.has(n):g[ix[n]]=Transform3D(g[ix[n]].basis.scaled(Vector3.ONE*.001),g[ix[n]].origin)
	push()
# --- people, golems, anything on two legs, and robes
func _biped(A:float,B:float,ps:float,tm:float)->void:
	var m:=move_w;var sw:=sin(ps)
	if kind=="robe":off.y+=absf(sw)*.9*m;rot.z+=sw*.03*m;add("robe",Vector3(0,sw*.10*m,sw*.05*m))
	elif kind=="quadarm":off.y+=cos(ps*2.)*.9*m;add("body",Vector3(0,sw*.05*m,0));add("tail1",Vector3(0,sin(tm*1.7)*.12,0));add("tail2",Vector3(0,sin(tm*1.7-.9)*.2,0))
	else:off.y+=(cos(ps*2.)*.05-.03)*leg_len*m;rot.z+=sw*.03*m
	rot.x+=.10*run_w+.04*m;rot.z-=lag.z*.15
	var l_:=sin(ps-.30)*m;add("body",Vector3(sin(tm*2.)*.012+cos(ps*2.-1.)*.03*m,-l_*.16,cos(ps-.4)*.035*m));add("head",Vector3(cos(ps*2.-2.2)*.035*m,l_*.10,-cos(ps-.8)*.03*m));add("neck",Vector3(sin(tm*1.4)*.03,sin(tm*.9)*.05,0))
	if kind=="wyvern":
		var f:=sin(tm*2.2)*.06;add("wingR",Vector3(0,0,f));add("wingL",Vector3(0,0,-f));add("wingR2",Vector3(0,0,f*1.4));add("wingL2",Vector3(0,0,-f*1.4))
	if kind!="quadarm":
		add("armR",Vector3(l_*.42+sin(tm*2.)*.02,0,-.03));add("armL",Vector3(-l_*.42-sin(tm*2.)*.02,0,.03));add("foreR",Vector3(-.12*m+minf(l_,0.)*.22,0,0));add("foreL",Vector3(-.12*m-maxf(l_,0.)*.22,0,0));add("armB",Vector3(sin(tm*2.)*.015+cos(ps*2.)*.03*m,-sw*.03*m,0))
	if talk>.01:add("armR",Vector3(sin(tm*3.1)*.12-.12,0,0)*talk);add("armL",Vector3(sin(tm*2.7+1.)*.10-.10,0,0)*talk)
	var tb:=sin(tm*34.)*.02*A
	if slug=="thorn-slinger":_slinger(A,B,ps,tm);_extra(A,B);return
	match act if act!="" else _last:
		"melee":
			add("body",Vector3(-.14*A+.26*B,-.42*A+.42*B+tb,0));add("armR",Vector3(-1.15*A-.35*B,0,-.35*A+.25*B));add("foreR",Vector3(-.45*A+.10*B,0,0));add("armB",Vector3(-.50*A+.22*B,-.25*A+.30*B,0));add("armL",Vector3(.30*A+.35*B,0,0));off.z+=-2.*A+5.5*B;off.y-=1.5*B
		"melee2":
			add("body",Vector3(-.10*A+.24*B,.42*A-.42*B+tb,0));add("armL",Vector3(-1.0*A-.35*B,0,.30*A-.25*B));add("foreL",Vector3(-.40*A,0,0));add("armR",Vector3(.25*A+.25*B,0,0));add("armB",Vector3(-.40*A+.20*B,.30*A-.35*B,0));off.z+=-2.*A+5.5*B;off.y-=1.5*B
		"slam","stomp":
			add("body",Vector3(-.26*A+.46*B+tb,0,0));add("armR",Vector3(-1.9*A-.55*B,0,.12*A));add("armL",Vector3(-1.9*A-.55*B,0,-.12*A));add("armB",Vector3(-.62*A+.30*B,0,0));off.y+=1.6*A-4.5*B;off.z+=-1.5*A+4.*B
		"cast":
			add("body",Vector3(-.16*A+.16*B,tb,0));add("armR",Vector3(-1.0*A-.75*B,0,-.35*A));add("armL",Vector3(-1.0*A-.75*B,0,.35*A));add("armB",Vector3(-.40*A+.05*B,0,0));add("head",Vector3(-.16*A+.05*B,0,0));off.y+=1.2*A;off.z+=1.5*B
		"shoot","throw","roar" when ix.has("rock"):   # the whole body goes back, and then the stone flies
			add("body",Vector3(-.30*A+.42*B,-.50*A+.42*B+tb,0));add("armR",Vector3(-.55*A+1.25*B,0,-.10*A));add("foreR",Vector3(-.35*A+.85*B,0,0));add("armL",Vector3(-.7*A+.35*B,0,.25*A));add("head",Vector3(-.10*A-.12*B,.35*A-.25*B,0));add("jaw",Vector3(.10*A+.35*B,0,0));off.z+=-3.5*A+6.*B;off.y-=1.5*A+2.5*B
		"shoot","throw":
			add("body",Vector3(-.13*A+.10*B,-.24*A+.14*B+tb,0));add("head",Vector3(.05*A-.04*B,.18*A-.08*B,0));add("armR",Vector3(-.30*A+.20*B,0,-.12*A));add("armB",Vector3(-.14*A-.14*B,0,0));add("armL",Vector3(.10*A,0,0));off.z+=-2.6*A-1.2*B;off.y-=2.2*A
		"roar":
			add("body",Vector3(-.30*A+.14*B+tb,0,0));add("head",Vector3(-.35*A+.10*B,0,0));add("armR",Vector3(-.3*A,0,-.55*A-.2*B));add("armL",Vector3(-.3*A,0,.55*A+.2*B));off.y-=1.5*A
		"spin":
			add("body",Vector3(.10*(A+B),0,0));add("armR",Vector3(0,0,-.9*(A+B)));add("armL",Vector3(0,0,.7*(A+B)));off.y-=2.*(A+B)
		"charge":
			add("body",Vector3(-.10*A+.38*B,0,0));add("armR",Vector3(.4*B,0,0));off.y-=2.*A+1.*B
		"swipeR","swipeL":   # it stands up tall, reaches far out with one paw and tears it across
			var s_:=1. if act_()=="swipeR" else -1.;var a1:="armR" if s_>0. else "armL";var a2:="armL" if s_>0. else "armR";var f1:="foreR" if s_>0. else "foreL"
			off.y+=2.6*A-2.4*B;off.z+=-2.5*A+6.*B;add("body",Vector3(-.24*A+.30*B,(-.55*A+.62*B)*s_+tb,-.10*A*s_+.10*B*s_));add("head",Vector3(-.12*A+.10*B,(.40*A-.38*B)*s_,0));add("jaw",Vector3(.25*A+.35*B,0,0))
			add(a1,Vector3(-.55*A-.25*B,(-.35*A+.95*B)*s_,(-.75*A+.55*B)*s_));add(f1,Vector3(-.30*A+.25*B,.4*B*s_,-.25*A*s_));add(a2,Vector3(.25*A+.30*B,0,.20*A*s_))
		"leap":
			add("body",Vector3(.25*A+.10*B,0,0));add("armR",Vector3(.5*A-1.4*B,0,0));add("armL",Vector3(.5*A-1.4*B,0,0));off.y-=4.*A
		"guard":
			add("body",Vector3(.10*A,.22*A,0));add("armL",Vector3(-.45*A,0,-.45*A));add("armB",Vector3(-.15*A,0,0));off.y-=2.*A
	if kind=="wyvern" and act!="":
		var u:=A*.35-B*.25;add("wingR",Vector3(0,0,-u));add("wingL",Vector3(0,0,u));add("neck",Vector3(-.35*A+.30*B,0,0));add("head",Vector3(.10*A-.25*B,0,0))
	if kind=="quadarm" and act!="":add("neck",Vector3(-.40*A+.35*B,0,0));add("body",Vector3(-.10*A+.02*B,0,0));add("smallR",Vector3(-.6*A,0,0));add("smallL",Vector3(-.6*A,0,0))
	_extra(A,B)
func _slinger(A:float,B:float,ps:float,tm:float)->void:
	var m:=move_w;var idle:=(1.-m)*(1.-minf(1.,A+B))
	# waiting: it shifts from foot to foot, looks about and tosses the thorn in its hand. Walking: it creeps, bent low, with quick steps
	add("body",Vector3(.10*m+sin(tm*2.3)*.025*idle,sin(tm*.9)*.10*idle,sin(tm*1.25)*.05*idle));off.x+=sin(tm*1.25)*.9*idle;off.y+=-1.2*m-absf(sin(ps))*.5*m
	add("head",Vector3(-.06*m,sin(tm*.65)*.30*idle,sin(tm*1.25+.6)*-.06*idle));var toss:=maxf(0.,sin(tm*2.3));add("foreR",Vector3(-.22*toss*idle,0,.10*toss*idle));add("armL",Vector3(.10*sin(tm*1.7)*idle-.35*m,0,.12*m))
	var tb:=sin(tm*30.)*.02*A
	add("body",Vector3(-.26*A+.40*B,-.62*A+.58*B+tb,-.08*A));add("head",Vector3(.16*A-.22*B,.52*A-.46*B,0))
	add("armR",Vector3(-.85*A+.95*B,-.20*A+.30*B,-.45*A+.35*B));add("foreR",Vector3(-.70*A+.75*B,0,-.15*A));add("armL",Vector3(-.95*A+.70*B,0,.20*A));off.z+=-3.6*A+5.2*B;off.y-=1.4*A+2.2*B
# --- four legs
func _quad(A:float,B:float,ps:float,tm:float)->void:
	var m:=move_w;var g_:=run_w
	off.y+=cos(ps*2.)*.03*leg_len*m*(1.-g_)+sin(ps)*.10*leg_len*g_;rot.x+=cos(ps)*.11*g_;add("body",Vector3(0,sin(ps)*.03*m,sin(ps)*.03*m*(1.-g_)));add("neck",Vector3(sin(ps*2.+.6)*.05*m+sin(tm*1.3)*.03+.12*g_,sin(tm*.7)*.07*(1.-m),0));add("head",Vector3(sin(ps*2.+1.)*.04*m,sin(tm*.7+.5)*.10*(1.-m),0))
	add("tail",Vector3(0,sin(tm*3.)*.16,0));add("tail2",Vector3(0,sin(tm*3.-.9)*.22,0))
	var z_:=leg_len/22.;var tb:=sin(tm*34.)*.015*A
	match act if act!="" else _last:
		"cast","shoot","roar","throw":
			rot.x+=-.16*A+.08*B;add("neck",Vector3(-.35*A+.25*B,tb,0));add("head",Vector3(-.25*A+.22*B,tb,0));off.z+=(-2.5*A+1.5*B)*z_
		"slam","stomp":
			rot.x+=-.42*A+.10*B;add("head",Vector3(-.10*A+.25*B,0,0));off.y+=(3.*A-2.*B)*z_;off.z+=(-3.*A+4.*B)*z_
		"leap":
			rot.x+=.10*A-.12*B;off.y-=5.*A*z_;off.z-=4.*A*z_;add("head",Vector3(-.15*A+.10*B,0,0))
		"charge":
			rot.x+=.10*A;off.y-=2.5*A*z_;off.z-=5.*A*z_;add("neck",Vector3(.30*A+.30*B,0,0));add("head",Vector3(.42*A+.30*B,tb,0))
		"spin":rot.x+=.12*B;off.y-=3.*(A+B)*z_;add("head",Vector3(.6*(A+B),0,0));add("tail",Vector3(-.4*(A+B),0,0));add("tail2",Vector3(-.5*(A+B),0,0))
		"guard":off.y-=3.*A
		_:
			rot.x+=.05*A-.06*B;off.z+=(-4.5*A+7.*B)*z_;off.y-=2.*A*z_;add("neck",Vector3(.30*A-.10*B,0,0));add("head",Vector3(.40*A-.32*B,.18*A-.12*B+tb,.10*B))
	_extra(A,B)
# --- toads and the like
func _hop(A:float,B:float,ps:float,tm:float)->void:
	var h:=absf(sin(ps*.5*2.));var m:=move_w;lift=maxf(sin(ps),0.)*9.*m;var land:=maxf(-sin(ps),0.)*m
	rot.x+=-cos(ps)*.18*m*(1. if sin(ps)>0. else .2);sq=1.-.10*land+.07*maxf(sin(ps),0.)*m+sin(tm*2.4)*.012
	for n in["legFR","legFL"]:add(n,Vector3(-.5*(lift/9.),0,0))
	for n in["legBR","legBL"]:add(n,Vector3(.7*(lift/9.),0,0))
	add("armR",Vector3(sin(ps)*.25*m+sin(tm*2.)*.03,0,0));add("armL",Vector3(-sin(ps)*.25*m,0,0));add("legR",Vector3(-.3*(lift/9.),0,0));add("legL",Vector3(-.3*(lift/9.),0,0))
	match act if act!="" else _last:
		"slam","leap","stomp":sq*=1.-.16*A+.05*B;rot.x+=-.10*A+.16*B;add("armR",Vector3(-.9*A+.55*B,0,0));add("armL",Vector3(-1.2*A+.3*B,0,0));add("body",Vector3(-.12*A+.12*B,0,0))
		"cast","shoot","throw","roar":sq*=1.-.09*A+.06*B;rot.x+=-.16*A+.10*B;add("head",Vector3(-.20*A+.10*B,0,0));add("armR",Vector3(-.5*A+.6*B,0,0));add("jaw",Vector3(.25*A+.35*B,0,0))
		_:sq*=1.-.10*A+.04*B;rot.x+=-.10*A+.14*B;off.z+=-3.*A+8.*B;add("armR",Vector3(-.7*A+.65*B,0,0));add("armL",Vector3(.2*A,0,0))
	_extra(A,B)
func _spider(A:float,B:float,ps:float,tm:float)->void:
	off.y+=sin(tm*2.)*.6+cos(ps*4.)*.4*move_w;rot.z+=sin(ps*2.)*.02*move_w;add("body",Vector3(sin(tm*2.)*.015,0,0))
	if has("foreR"):   # both hands hold the same thread, so they move together: up over the head and forward
		var q_:=sin(tm*2.2)*.05;add("armR",Vector3(q_-.55*A+.30*B,.10*A,-.12*A));add("armL",Vector3(q_-.55*A+.30*B,-.10*A,.12*A));add("foreR",Vector3(q_*.6-.45*A+.25*B,0,0));add("foreL",Vector3(q_*.6-.45*A+.25*B,0,0))
	else:add("armR",Vector3(sin(tm*3.)*.08-.8*A+.4*B,0,0));add("armL",Vector3(-sin(tm*3.)*.08-.8*A+.4*B,0,0))
	match act if act!="" else _last:
		"cast","shoot","throw","roar":rot.x+=-.24*A+.10*B;off.y+=2.*A;add("head",Vector3(-.15*A+.15*B,0,0))
		"slam","leap","stomp":rot.x+=-.16*A+.10*B;off.y+=-5.*A+0.*B
		_:rot.x+=-.16*A+.12*B;off.z+=-4.*A+7.*B;add("head",Vector3(-.1*A+.25*B,0,0))
	_extra(A,B)
func _float(A:float,B:float,ps:float,tm:float)->void:
	off.y+=sin(tm*1.9)*1.8+1.;rot.x+=.16*move_w+.12*run_w;rot.z+=sin(tm*1.3)*.025-lag.z*.3;add("armR",Vector3(sin(tm*1.9)*.08,0,cos(tm*1.5)*.05));add("armL",Vector3(sin(tm*1.9+1.)*.08,0,cos(tm*1.5+1.)*.05));add("armB",Vector3(sin(tm*1.9)*.03,0,0))
	add("flame",Vector3(sin(tm*6.)*.07,0,cos(tm*7.3)*.07));add("ring",Vector3(0,0,tm*.0+sin(tm)*.06));add("tail1",Vector3(0,sin(tm*1.4)*.15,0));add("tail3",Vector3(0,sin(tm*1.4-1.)*.2,0))
	match act if act!="" else _last:
		"cast","roar":add("body",Vector3(-.14*A+.18*B,0,0));add("armR",Vector3(-1.*A-.7*B,0,-.35*A));add("armL",Vector3(-1.*A-.7*B,0,.35*A));add("armB",Vector3(-.40*A+.10*B,0,0));off.y+=4.*A
		"slam","stomp":add("body",Vector3(-.2*A+.3*B,0,0));add("armR",Vector3(-1.8*A-.4*B,0,0));add("armL",Vector3(-1.8*A-.4*B,0,0));add("armB",Vector3(-.5*A+.25*B,0,0));off.y+=7.*A-2.*B
		"shoot","throw":add("body",Vector3(-.05*A+.05*B,-.12*A+.12*B,0));add("armR",Vector3(-.35*A+.25*B,0,-.1*A));add("armB",Vector3(-.12*A+.1*B,0,0));off.z+=-2.*A
		_:add("body",Vector3(-.14*A+.25*B,-.35*A+.35*B,0));add("armR",Vector3(-1.*A-.4*B,0,-.3*A));add("armB",Vector3(-.35*A+.2*B,0,0));add("armL",Vector3(-.3*A-.5*B,0,0));off.z+=-3.*A+8.*B;off.y+=2.*A-1.5*B
	_extra(A,B)
func _fly(A:float,B:float,ps:float,tm:float)->void:
	var fs:=lerpf(6.2,9.5,maxf(move_w*.6,A));_wing=fposmod(_wing+fs*get_process_delta_time() if is_inside_tree() else _wing+fs/60.,TAU);var f:=sin(_wing);var f2:=sin(_wing-.9);var gl:=1.-.75*B
	add("wingR",Vector3(0,0,f*.40*gl-.10));add("wingL",Vector3(0,0,-f*.40*gl+.10));add("wingR2",Vector3(0,0,f2*.42*gl));add("wingL2",Vector3(0,0,-f2*.42*gl))
	off.y+=-f*2.2*gl+sin(tm*1.3)*1.2+3.;rot.x+=.14*move_w+.22*run_w;rot.z-=lag.z*.5;add("tail",Vector3(f2*.10,0,0));add("tail2",Vector3(sin(_wing-1.6)*.14,0,0));add("legR",Vector3(.2*move_w+f2*.06,0,0));add("legL",Vector3(.2*move_w-f2*.06,0,0))
	match act if act!="" else _last:
		"leap","melee","charge":rot.x+=-.30*A+.38*B;off.y+=9.*A-9.*B;off.z+=-4.*A+8.*B;add("legR",Vector3(-.6*A-.7*B,0,0));add("legL",Vector3(-.6*A-.7*B,0,0));add("head",Vector3(.1*A-.25*B,0,0))
		_:rot.x+=-.22*A+.10*B;off.y+=4.*A;add("head",Vector3(-.2*A+.22*B,0,0))
	_extra(A,B)
var _wing:=0.
func _worm(A:float,B:float,ps:float,tm:float)->void:
	off.y+=sin(tm*1.9)*1.6;add("body",Vector3(sin(tm*2.)*.05,sin(tm*1.5)*.08+sin(ps)*.10*move_w,0));add("tail",Vector3(0,sin(tm*1.5-1.)*.22+sin(ps-1.2)*.2*move_w,0));add("head",Vector3(sin(tm*2.-.6)*.06,-sin(tm*1.5-.5)*.08,0));rot.x+=.10*move_w
	add("body",Vector3(-.18*A+.18*B,0,0));add("head",Vector3(-.30*A+.35*B,0,0));off.z+=-3.*A+7.*B;_extra(A,B)
func _serp(A:float,B:float,ps:float,tm:float)->void:
	var m:=move_w;rot.y+=sin(ps)*.10*m;off.x+=sin(ps)*1.5*m;sq=1.+sin(tm*2.)*.01
	add("neck",Vector3(sin(tm*1.5)*.05,sin(tm*1.1)*.10-sin(ps)*.12*m,0));add("head",Vector3(-sin(tm*1.5)*.05,-sin(tm*1.1-.4)*.08,0));add("neck2",Vector3(sin(tm*1.3+2.)*.06,sin(tm*.9+1.)*.12-sin(ps+.5)*.12*m,0))
	if act in["shoot","cast","throw"]:add("neck",Vector3(-.30*A+.22*B,0,0));add("head",Vector3(-.12*A+.10*B,0,0));add("neck2",Vector3(-.1*A,0,0))
	else:add("neck",Vector3(-.32*A+.42*B,0,0));add("head",Vector3(.18*A-.30*B,0,0));add("neck2",Vector3(-.35*A+.40*B,0,0));add("head2",Vector3(.25*A-.32*B,0,0));off.z+=-2.*A+7.*B
	_extra(A,B)
func _snake(A:float,B:float,ps:float,tm:float)->void:
	pass
# --- spins, leaps and rolls that turn the whole body
func _extra(A:float,B:float)->void:
	if act!="":_last=act
	if act=="spin" and at>=tw and at<tw+ts+.0:
		if kind=="quad":rot.x+=TAU*spin_n*ease_(clampf((at-tw)/ts,0.,1.));
		else:rot.y+=TAU*spin_n*ease_(clampf((at-tw)/ts,0.,1.))
	if act=="leap" and at>=tw and at<tw+ts:
		var u:=(at-tw)/ts;lift=4.*u*(1.-u)*leap_h;rot.x+=(u-.5)*.55*(1. if kind!="hop" else .5)
	elif kind!="hop":lift=0.
var _last:="melee"
func act_()->String:return act if act!="" else _last
var leap_h:=34.
func ease_(u:float)->float:return u
func _solve(dt:float,sp:float,lv:Vector3,duty:float,cyc:float,dn:float)->void:
	var rb:=Basis(Vector3.UP,rot.y)*Basis(Vector3.RIGHT,rot.x)*Basis(Vector3.BACK,rot.z);var piv:=Vector3.ZERO
	if ix.has("body"):piv=P[ix.body] if kind!="quad" else (P[ix.body]+E[ix.body])*.5
	elif kind=="snake":piv=Vector3(0,30,0)
	if kind=="hop":piv=Vector3(0,4,0)
	var rs:=Vector3(1./sqrt(sq),sq,1./sqrt(sq))
	var ro:=off+Vector3(0,lift,0);g[0]=Transform3D(rb.scaled_local(rs),ro+piv-rb*(piv*rs)) if kind=="hop" or kind=="serp" else Transform3D(rb,ro+piv-rb*piv)
	if kind=="snake":_snake_solve();return
	var skip:={}
	for q in legs:skip[ix[q[0]]]=1;skip[ix[q[1]]]=1
	for i in range(1,g.size()):
		if skip.has(i):continue
		var p:=par[i];var r:=R[i];var b:=Basis(Vector3.UP,r.y)*Basis(Vector3.RIGHT,r.x)*Basis(Vector3.BACK,r.z);var G:=g[p]
		g[i]=Transform3D(G.basis*b,G.origin+G.basis*(P[i]-P[p]))
	if legs.is_empty():return
	var mdir:=lv/sp if sp>3. else Vector3(0,0,1);var A:=minf(cyc*duty*.5,leg_len*.46);var B:Transform3D=g[ix.body if not ix.has("hips") else ix.hips];var bi:int=ix.body if not ix.has("hips") else ix.hips
	var tuck:=clampf(lift/20.,0.,1.) if kind!="fly" else 0.
	for q in legs:
		var a:int=ix[q[0]];var b:int=ix[q[1]];var l1:=P[a].distance_to(P[b]);var l2:=P[b].distance_to(E[b]);var h:=B.origin+B.basis*(P[a]-P[bi]);var gal:float=float(q[2])
		if legs.size()==4 and run_w>.01:gal=lerpf(gal,{0:.0,1:.12,2:.55,3:.45}[legs.find(q)],run_w)
		var ph:=fposmod(phase+gal,1.);var o:=0.;var up:=0.
		if ph<duty:o=A*(1.-2.*ph/duty)
		else:var u:=(ph-duty)/(1.-duty);o=A*(-1.+2.*ease3(u));up=sin(u*PI)*leg_len*lerpf(.16,.26,run_w)
		var st:=ph<duty and move_w>.4
		if st and not q[-1] is bool:q.append(true);foot_hit+=1
		elif not st and q[-1] is bool:q.pop_back()
		var e:=E[b];var f:=e+mdir*o*move_w+Vector3(0,up*maxf(move_w,turn_w*.75),0)
		f+=Vector3(off.x,0,off.z)*(.55 if kind!="spider" else .3)*(1.-move_w)
		if tuck>0.:f=f.lerp(g[0]*(e+Vector3(0,leg_len*.18,(4. if q[0] in["FR","FL"] else -4.))),tuck)
		if act=="spin" and kind=="quad":f=f.lerp(g[0]*(P[a]+(e-P[a])*.45),clampf(absf(w)*1.4,0.,1.))
		elif act=="spin":f=f.rotated(Vector3.UP,rot.y)
		if kind=="quadarm" and act in["slam","melee","stomp"] and q[0].begins_with("arm"):f+=Vector3(0,maxf(-w,0.)*14.,maxf(-w,0.)*4.+maxf(w,0.)*6.)
		if kind=="quad" and act in["slam","stomp"] and q[0] in["FR","FL"]:f+=Vector3(0,maxf(-w,0.)*leg_len*.5,maxf(-w,0.)*3.)
		if shown_as==1 and q[0]=="FR" and act in["cast","shoot","throw"]:f+=Vector3(0,maxf(-w,0.)*leg_len*.55+maxf(w,0.)*leg_len*.25,maxf(-w,0.)*3.+maxf(w,0.)*leg_len*.45)   # a cat throws with one paw
		if kind=="spider" and absf(P[a].z-_front())<3. and act!="":f+=Vector3(0,maxf(-w,0.)*12.,maxf(-w,0.)*2.+maxf(w,0.)*5.)
		if dn>0. and legs.size()==2:f=f.lerp(e+Vector3(0,0,-leg_len*.35),dn)
		if dn>0. and kind=="quad":f=f.lerp(Vector3(P[a].x+signf(P[a].x)*leg_len*.20,e.y,P[a].z+(leg_len*.42 if q[0].begins_with("F") else leg_len*.30)),dn)   # legs folded beside the body
		if seat_w>0. and legs.size()==2:f=f.lerp(Vector3(e.x,maxf(e.y,h.y-l2),h.z+l1*.92),seat_w)
		var d:=f-h;var Lm:=l1+l2-.05
		if d.length()>Lm:f=h+d.normalized()*Lm
		var ab:=(E[b]-P[a]).normalized();var kn:=P[b]-P[a];var pole:=kn-ab*kn.dot(ab)
		if pole.length()<.6:pole=Vector3(0,0,1.) if legs.size()==2 or q[0].begins_with("B") else Vector3(0,0,-1.)
		if dn>0. and legs.size()==2:pole=pole.normalized().lerp(Vector3(0,0,1),dn)
		if dn>0. and kind=="quad":pole=pole.normalized().lerp(Vector3(signf(P[a].x)*.9,.6,-.4 if q[0].begins_with("F") else .5),dn)
		if seat_w>0. and legs.size()==2:pole=pole.normalized().lerp(Vector3(0,.7,.7),seat_w)
		var mid:=ik(h,f,l1,l2,B.basis*pole);limb(a,b,h,mid,f,Basis(Vector3.UP,rot.y) if act=="spin" and kind!="quad" else Basis(),E[b])
## the points of a part, to know how low it hangs
func _lows()->void:
	var m:=body.mesh
	for s in m.get_surface_count():
		var ar:=m.surface_get_arrays(s);var V:PackedVector3Array=ar[Mesh.ARRAY_VERTEX];var B=ar[Mesh.ARRAY_BONES];var Wt=ar[Mesh.ARRAY_WEIGHTS]
		if B==null or B.is_empty():continue
		var n:int=B.size()/V.size()
		for i in range(0,V.size(),3):
			var bi:=0;var bw:=-1.
			for k in n:if Wt[i*n+k]>bw:bw=Wt[i*n+k];bi=B[i*n+k]
			if not low_v.has(bi):low_v[bi]=PackedVector3Array()
			low_v[bi].append(V[i])
func _low(n:String)->float:
	if not ix.has(n) or not low_v.has(ix[n]):return .6
	var i:int=ix[n];var G_:=g[i];var y:=1e9;var by:=G_.basis.x.y;var cy:=G_.basis.y.y;var dy:=G_.basis.z.y;var o:=G_.origin.y;var p0:=P[i]
	for v in low_v[i]:y=minf(y,o+(v.x-p0.x)*by+(v.y-p0.y)*cy+(v.z-p0.z)*dy)
	return y
var _fz:=-999.
func _front()->float:
	if _fz<-998.:
		for q in legs:_fz=maxf(_fz,P[ix[q[0]]].z)
	return _fz
## the star wyrm: a long body that waves
func _snake_solve()->void:
	var tm:=t+seed_;var A:=maxf(-w,0.);var B:=maxf(w,0.);var bob:=Vector3(0,sin(tm*1.6)*2.,0)
	var pts:=[E[ix.s4],P[ix.s4],P[ix.s3],P[ix.s2],P[ix.s1],P[ix.head],E[ix.head]];var q:PackedVector3Array=[]
	for i in pts.size():
		var k:=float(i)/(pts.size()-1);var p:Vector3=pts[i];p+=bob*(.3+k)+Vector3(sin(tm*1.5-i*.9)*3.6*(1.-k*.5),cos(tm*1.5-i*.8)*1.4,0)
		p+=Vector3(0,(8.*A-9.*B)*k*k,(-12.*A+16.*B)*k*k);q.append(g[0]*p)
	var nm:=["s4","s3","s2","s1","head"];var a0:=[P[ix.s4],P[ix.s3],P[ix.s2],P[ix.s1],P[ix.head]]
	for i in 5:
		var j:int=ix[nm[i]]
		if nm[i]=="head":
			var rd:=(E[j]-P[j]).normalized();var nd:=(q[6]-q[5]).normalized();g[j]=Transform3D(arc(rd,nd)*g[0].basis,q[5]);continue
		# s-bones run from their joint to the next lower one
		var top:=q[i+1];var low:=q[i];var rd:=(E[j]-P[j]).normalized();g[j]=Transform3D(arc(rd,(low-top).normalized()),top)
