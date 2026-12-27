class_name Ui extends CanvasLayer
## Everything drawn over the world: health, talk, menus. Drawn by hand each frame, so mouse and controller work the same everywhere.
var C:Control;var F:Font;var F2:Font;var sz:=Vector2(960,540);var z:=2.
var crossing:={}   ## the name of the next place while the screen is dark, see _cross in g.gd
var pops:=[];var nums:=[];var toasts:=[];var gains:=[];var ban:=["","",0.];var mapn:=["",0.]
var fog:=0.;var sight:=0.;var fog_r:ColorRect;var hurt_:=0.;var fade_:=0.;var fade_c:=Color(.03,.03,.06)
var lag:=1.;var bossb:Boss;var blag:=1.
var hot:=[]           ## buttons of this frame: rect, callback, options
var focus:=-1;var fkey:="";var away:=false;   ## away: the mouse points at nothing
var click:=false;var mouse:=Vector2.ZERO;var tip_:=[]
var screen:=""        ## open menu
var sc                ## Screens
var hud               ## what stays on the screen while you play
var talk:={}          ## running talk
var t:=0.
var face_vp:SubViewport;var face_cam:Camera3D;var face_rig:Node3D;var face_id:="";var face_sun:DirectionalLight3D
var scene_bars:=0.;var scene_text:=""
var hide_hud:=false
var tb:={}
signal picked(i)
const INK:=Color("fff4dc");const DIM:=Color("c8b89c");const GOLD:=Color("ffd76a");const RED:=Color("ff8070")
## what stands still on the screen while you play (health, moves, quests, small map): drawn half as often as the rest, which saves a lot of work
class Under extends Control:
	var u
	func _draw()->void:u.draw_under(self)
var low:Under;var low_t:=0.
func draw_under(c:Control)->void:
	if G.player==null or G.world==null:return
	var k:=C;C=c;over=true;hud.bottom();hud.keys();hud.quest_list();hud.meter();hud.minimap();over=false;C=k
class Board extends Control:
	var u
	func _draw()->void:u.draw(self)
func _init()->void:layer=5;process_mode=Node.PROCESS_MODE_ALWAYS
func _ready()->void:
	F=face_("res://art/text.ttf");F2=face_("res://art/title.ttf")
	fog_r=ColorRect.new();fog_r.set_anchors_preset(Control.PRESET_FULL_RECT);fog_r.mouse_filter=Control.MOUSE_FILTER_IGNORE;var m:=ShaderMaterial.new();m.shader=load("res://shaders/fog.gdshader");m.set_shader_parameter("noise",World.tex("res://art/ground.png"));fog_r.material=m;fog_r.visible=false;var L:=CanvasLayer.new();L.layer=2;add_child(L);L.add_child(fog_r)
	low=Under.new();low.u=self;low.texture_filter=CanvasItem.TEXTURE_FILTER_NEAREST;low.mouse_filter=Control.MOUSE_FILTER_IGNORE;add_child(low)
	C=Board.new();C.u=self;C.texture_filter=CanvasItem.TEXTURE_FILTER_NEAREST;C.mouse_filter=Control.MOUSE_FILTER_IGNORE;add_child(C)
	face_vp=SubViewport.new();face_vp.size=Vector2i(128,128);face_vp.own_world_3d=true;face_vp.transparent_bg=true;face_vp.render_target_update_mode=SubViewport.UPDATE_DISABLED;add_child(face_vp);face_cam=Camera3D.new();face_cam.projection=Camera3D.PROJECTION_ORTHOGONAL;face_cam.size=1.;face_cam.near=.1;face_cam.far=40.;face_vp.add_child(face_cam);face_sun=DirectionalLight3D.new();face_sun.look_at_from_position(Vector3(-.40,.80,.75),Vector3.ZERO);face_vp.add_child(face_sun)
	sc=load("res://scripts/screens.gd").new();sc.u=self;sc.more.sc=sc;sc.more.u=self;hud=load("res://scripts/hud.gd").new();hud.u=self
static func tex(p:String)->Texture2D:   ## pictures of the screen: in the smooth look a copy with four times the points, that counts as the same size
	if G.stage and not G.stage.pixels and (p.begins_with("res://art/ui/")):
		var h:=p.replace("art/ui/","art/ui4/")
		if big_c.has(h):return big_c[h]
		if FileAccess.file_exists(h):
			var im:=Image.new();im.load_png_from_buffer(FileAccess.get_file_as_bytes(h));im.generate_mipmaps();var t:=ImageTexture.create_from_image(im);t.set_size_override(Vector2i(World.tex(p).get_size()));big_c[h]=t;return t
	return World.tex(p)
static var big_c:={}
static var map_c:=[]   ## the last painted maps, so that going in and out of a house does not load them again
static func map_tex(id:String)->Texture2D:
	for q in map_c:if q[0]==id:return q[1]
	var im:=Image.new();if im.load_webp_from_buffer(FileAccess.get_file_as_bytes("res://art/maps/%s.webp"%id))!=OK:return null
	im.generate_mipmaps();var t:=ImageTexture.create_from_image(im);map_c.append([id,t]);if map_c.size()>3:map_c.pop_front()
	return t
var wheel:=0.   ## of the mouse, for the map
# ---- drawing helpers
static func face_(p:String)->Font:
	var f:FontFile=load(p);f.allow_system_fallback=false;f.antialiasing=TextServer.FONT_ANTIALIASING_GRAY;f.hinting=TextServer.HINTING_LIGHT;f.subpixel_positioning=TextServer.SUBPIXEL_POSITIONING_AUTO
	var v:=FontVariation.new();v.base_font=f;v.opentype_features={TextServerManager.get_primary_interface().name_to_tag("lnum"):1};return v
var over:=false      ## text that lies over the world gets a dark edge
const TK:=.95        ## how large the letters are for their named size
func _px(size:int)->int:return maxi(8,int(round(size*z*TK)))
func _f(size:int)->Font:return F2 if size>=19 else F
## text is drawn in the screen's own pixels, so letters stay smooth at every window size
func txt(p:Vector2,s:String,size:=15,c:=INK,al:=0,w:=-1.,sh:=true)->void:
	if s=="":return
	var f:=_f(size);var q:=_px(size)
	if al!=0 and w<0.:var tw:=f.get_string_size(s,HORIZONTAL_ALIGNMENT_LEFT,-1,q).x/z;p.x-=tw*.5 if al==1 else tw;al=0
	p=((p+Vector2(0,size*.765))*z).round()/z;var k:=Vector2.ONE/z;var ww:=w*z if w>0. else -1.
	if sh and (over or size>=24):C.draw_set_transform(p+Vector2(0,.4),0.,k);C.draw_string_outline(f,Vector2.ZERO,s,al as HorizontalAlignment,ww,q,int(round(z*(1.6 if size<24 else 2.4))),Color(.05,.03,.08,c.a*.8))
	elif sh:C.draw_set_transform(p+Vector2(.25,.75),0.,k);C.draw_string(f,Vector2.ZERO,s,al as HorizontalAlignment,ww,q,Color(.04,.02,.06,c.a*.85))
	C.draw_set_transform(p,0.,k);C.draw_string(f,Vector2.ZERO,s,al as HorizontalAlignment,ww,q,c);C.draw_set_transform(Vector2.ZERO,0.,Vector2.ONE)
func width(s:String,size:=15)->float:return _f(size).get_string_size(s,HORIZONTAL_ALIGNMENT_LEFT,-1,_px(size)).x/z
func para(p:Vector2,s:String,w:float,size:=15,c:=INK,vis:=-1,al:=0)->float:
	var y:=p.y;var n:=0
	for par in s.split("\n"):
		var line:="";
		var words:Array=par.split(" ");words.append("\n")
		for q in words:
			if q=="\n" or width(line+q,size)>w:
				var o:=line.strip_edges();if vis>=0:o=o.substr(0,maxi(0,vis-n))
				n+=line.length();txt(Vector2(p.x+(w*.5 if al==1 else 0.),y),o,size,c,al);y+=size+1;line=""
				if q=="\n":break
			line+=q+" "
	return y-p.y
func pheight(s:String,w:float,size:=15)->float:
	var y:=0.
	for par in s.split("\n"):
		var line:=""
		for q in par.split(" "):
			if width(line+q,size)>w:y+=size+1;line=""
			line+=q+" "
		y+=size+1
	return y
func fit(p:String,r:Rect2,mod:=Color.WHITE,most:=1.)->void:   ## picture centered in a box
	var x:=tex(p);var s:=x.get_size();var k:=minf(minf(r.size.x/s.x,r.size.y/s.y),most);s*=k;C.draw_texture_rect(x,Rect2((r.position+(r.size-s)*.5).round(),s.round()),false,mod)
func panel(r:Rect2,a:=1.)->void:
	r=Rect2(r.position.round(),r.size.round());C.draw_rect(r.grow(-6),Color({"melee":Color("2a1812"),"ranged":Color("1a2418"),"magic":Color("1d1438")}[G.S.get("cls","melee")],.98*a));nine("res://art/ui/frames/frame-%s.png"%G.S.get("cls","melee"),r,minf(21.,r.size.y*.5),Color(1,1,1,a))
func nine(p:String,r:Rect2,m:float,mod:=Color.WHITE)->void:
	var x:=tex(p);var s:=x.get_size();var X:=[0.,m,s.x-m,s.x];var Y:=[0.,m,s.y-m,s.y];var A:=[r.position.x,r.position.x+m,r.end.x-m,r.end.x];var B:=[r.position.y,r.position.y+m,r.end.y-m,r.end.y]
	for i in 3:for j in 3:if i!=1 or j!=1:C.draw_texture_rect_region(x,Rect2(A[i],B[j],A[i+1]-A[i],B[j+1]-B[j]),Rect2(X[i],Y[j],X[i+1]-X[i],Y[j+1]-Y[j]),mod)
func inset(r:Rect2,c:=Color(.07,.05,.07,.85),e:=Color("6a4a30"))->void:C.draw_rect(r,c);C.draw_rect(r,e,false,1.)
## a button. returns true while it is pointed at
func btn(r:Rect2,s:String,cb:Callable,o:={})->bool:
	var i:=hot.size();var off:bool=o.get("off",false);hot.append([r,cb,o]);var on:=focus==i and not o.has("nofocus")
	if o.get("bare",false):
		on=on and not (away and talk.is_empty())   # an item shows what it is only while the mouse is on it
		if on:C.draw_rect(r.grow(1),GOLD,false,2.)
		return on
	var c:=Color("5a3a24") if not on else Color("8a5a30")
	if o.get("sel",false):c=Color("7a4a1c")
	if off:c=Color("3a3034")
	C.draw_rect(r,Color(.05,.03,.06));C.draw_rect(r.grow(-1),c);C.draw_rect(Rect2(r.position+Vector2(1,1),Vector2(r.size.x-2,1)),c.lightened(.25));C.draw_rect(Rect2(r.position.x+1,r.end.y-3,r.size.x-2,2),c.darkened(.35))
	if on or o.get("sel",false):C.draw_rect(r,GOLD if on else Color("c89040"),false,1.)
	if G.input.pad and not off and (o.has("main") or o.has("pad")):hud.cap(Vector2(r.end.x-11,r.get_center().y),"use" if o.has("main") else o.pad)
	var x:=r.position.x+r.size.x*.5;if o.has("icon"):fit(o.icon,Rect2(r.position+Vector2(3,2),Vector2(r.size.y-4,r.size.y-4)),Color.WHITE if not off else Color(.6,.6,.6));x+=r.size.y*.4
	var fs:int=o.get("size",15)
	if o.has("left"):txt(Vector2(r.position.x+7+(r.size.y if o.has("icon") else 0.),r.position.y+(r.size.y-fs*.9)*.5),s,fs,INK if not off else Color(.6,.56,.55))
	else:txt(Vector2(x,r.position.y+(r.size.y-fs*.9)*.5),s,fs,INK if not off else Color(.6,.56,.55),1)
	return on
func tip(L:Array)->void:tip_=L
func key(p:Vector2,a:String,s:String)->float:
	var n:=G.input.name(a);var w:=width(n)+10;C.draw_rect(Rect2(p,Vector2(w,17)),Color("2a1c1a"));C.draw_rect(Rect2(p,Vector2(w,17)),Color("c8a060"),false,1.);txt(p+Vector2(5,3),n,15,GOLD);txt(p+Vector2(w+6,3),s);return w+12+width(s)
# ---- messages
## over the cart of a town: what waits in it, and the first time what it is for
func _cart()->void:
	var W=G.world;var a:=str(int(W.j.area))
	if W.j.kind!="town" or not W.spots.has("cart") or not G.S.towns.has(a):return
	var c=W.spot("cart");var n:=G.cart_most(a);var d=c.distance_to(G.player.position)
	if d<4.5 and not G.S.flags.has("cart1") and talk.is_empty() and G.quest.can():
		G.S.flags["cart1"]=true;banner("The town cart","People load materials into it for you, even while you are away");G.audio.play("find")
	if n<20 or d>18.:return
	var full_:=n>=G.CART;var q:=at_screen(c+Vector3(0,2.15,-1.8))-Vector2(0,sin(t*2.6)*2.5);if q.y>sz.y-118. and absf(q.x-sz.x*.5)<270.:return   # not across the health bar
	var s:="Full" if full_ else str(n);var w:=width(s,16)+42.
	hud.box(Rect2(q-Vector2(w*.5,24),Vector2(w,24)),Color(.09,.06,.09,.88),GOLD if full_ else Color("c8a060"),1.,8.);C.draw_colored_polygon(PackedVector2Array([q+Vector2(-5,0),q+Vector2(5,0),q+Vector2(0,6)]),GOLD if full_ else Color("c8a060"))
	fit(DB.micon("w"+a),Rect2(q+Vector2(-w*.5+4,-22),Vector2(26,20)));txt(q+Vector2(-w*.5+34,-20),s,16,GOLD if full_ else INK)
var cross_pic:Texture2D;var cross_n:=0
func _crossing()->void:   ## between two places: where you are going. A new land gets its picture
	var X:=crossing;X.t+=minf(get_process_delta_time(),.05);var a:=clampf(minf(X.t*6.,maxf(0.,(float(X.of)-X.t)*6.+.35)),0.,1.);var m:=sz*.5
	if int(X.pic)>0:
		if cross_n!=int(X.pic):
			cross_n=int(X.pic);var im:=Image.new();cross_pic=null
			if im.load_webp_from_buffer(FileAccess.get_file_as_bytes("res://art/maps/land%d.webp"%cross_n))==OK:cross_pic=ImageTexture.create_from_image(im)
		if cross_pic:var s:=cross_pic.get_size();var k=maxf(sz.x/s.x,sz.y/s.y)*(1.03+X.t*.012);C.draw_texture_rect(cross_pic,Rect2(m-s*k*.5,s*k),false,Color(.78,.78,.78,a))
		C.draw_rect(Rect2(0,m.y-52,sz.x,104),Color(.04,.02,.05,.66*a));over=true
		txt(Vector2(m.x,m.y-40),X.name,46,Color(GOLD,a),1);txt(Vector2(m.x,m.y+16),X.sub,20,Color(INK,a),1);over=false;return
	var w:=width(X.name,30)*.5+26.;txt(Vector2(m.x,m.y-20),X.name,30,Color(INK if X.sub=="" else GOLD,a),1);if X.sub!="":txt(Vector2(m.x,m.y+18),X.sub,18,Color(INK,a),1)
	for d in[-1.,1.]:C.draw_line(Vector2(m.x+d*w,m.y-3),Vector2(m.x+d*(w+70.*minf(1.,X.t*4.)),m.y-3),Color(GOLD,.7*a),1.5,true)
func pop(n,s:String)->void:if s!="":pops.append([n,s,0.])
var sp_t:=-9.
func special(n,s:String)->void:sp_t=t;pops=pops.filter(func(p):return p.size()<4);pops.append([n,s,0.,true])   ## the name of the move, large, over your head
func num(n:Node3D,s:String,c:=Color.WHITE,small:=false,strong:=false)->void:
	if not G.S.opt.get("numbers",true):return
	nums.append([n.position+Vector3(randf_range(-.35,.35),(n.d.h if "d" in n else 1.8)*.85,0),s,c,0.,1 if small else 3 if strong else 2,randf_range(-14,14)])
func toast(s:String)->void:
	for q in toasts:
		if q[0]==s:q[1]=minf(q[1],.3);return
	toasts.append([s,0.])
	if toasts.size()>3:   # make room: first what has been read, a long line only when there is no other way
		var i:=0;for k in 3:if toast_t(toasts[k][0])-toasts[k][1]<toast_t(toasts[i][0])-toasts[i][1]:i=k
		if toasts[i][1]>1.5 or toasts.size()>4:toasts.remove_at(i)
static func toast_t(s:String)->float:return clampf(2.2+s.length()*.062,4.,9.5)   ## how long a message stays: as long as it takes to read it calmly
func gain(k:String,n:int)->void:
	for g in gains:if g[0]==k and g[2]<2.5:g[1]+=n;g[2]=minf(g[2],.4);return
	gains.append([k,n,0.])
func banner(a:String,b:="")->void:ban=[a,b,0.001]
func map_name(s:String)->void:
	if mapn[0]!=s:mapn=[s,0.001]
func hurt(v:float)->void:hurt_=minf(1.,hurt_+v*2.5+.12)
var fading:=0
func fade(to:float,tm:float)->void:
	var a:=fade_;var s:=0.;fading+=1
	while s<tm:s+=get_process_delta_time();fade_=lerpf(a,to,minf(1.,s/tm));await get_tree().process_frame
	fade_=to;fading-=1
func boss_bar(b)->void:bossb=b;blag=1.
# ---- talk
## lines: [["remy","Text"],...]; the last entry may be {"ask":[...]} which returns the chosen number
var talk_end:=0.   ## the box stays for a moment after the last line, so that nothing blinks when another one follows
func say(lines:Array)->int:
	var was:bool=G.busy;G.busy=true;var r:=-1;talk_end=0.
	for l in lines:
		if l is Dictionary:
			if talk.is_empty():talk=last_talk.duplicate() if not last_talk.is_empty() else {"who":"","text":""};talk.n=9999.;talk.done=true;face(talk.who)
			talk.ask=l.ask;focus=-1;fkey="";r=await picked;talk.erase("ask");talk.said=l.ask[r];continue
		var s:String=l[1].replace("{name}",G.S.name);talk={"who":l[0],"text":s,"n":0.,"done":false};face(l[0]);last_talk=talk;await advance
	talk_end=.12;G.busy=was;fkey="";await get_tree().process_frame;return r
signal advance
var last_talk:={}
const GHOSTS:=["carver1","carver2","carver3","abel","nan","tobb","jory","regent_"]   # memories, you see through them
const WHO:={"abel":["Old Abel","folk"],"nan":["A sleeping woman","folk"],"tobb":["Tobb","folk"],"jory":["Jory","folk"],"regent_":["The Void Regent, long ago","void-regent"],"tilda":["Tilda, a Lamplighter","folk"],"witch":["The Witch", "ghostwood-witch"],"pale":["The Pale Hunter", "pale-hunter"],"captain":["Captain Nullblade", "captain-nullblade"],"golem":["The golem", "tungsten-golem"],"weaver5":["The Emberweaver", "emberweaver"],"maren":["Queen Maren", "maren"],"young":["A laughing young man", "young"],"thistle":["The Thistle Queen", "thistle-queen"],"ca":["Collector", "collector"],"cb":["Collector", "collector"],"col0":["Collector", "collector"],"col1":["Collector", "collector"],"va":["Voidguard", "voidsteel-knight"],"vb":["Voidguard", "voidsteel-knight"],"carver1":["The First Guardian", "folk"],"carver2":["The Second Guardian", "folk"],"carver3":["The Third Guardian", "folk"],"uncle":["Pip's uncle", "folk"],"letter":["Alden's letter", "young"],"captain2":["Captain Nullblade", "captain-nullblade"],"remy":["Remy Dee","remy"],"carol":["Carol Brooks","singer"],"collector":["Collector","collector"],"collector2":["Collector","collector"],"claire":["Doug Bellows","miner"],"nodd":["Nodd","nodd"],"button":["Button","button"],"polly":["Polly Esther","weaver"],"corvin":["Corvin Vale","corvin"],"wick":["Wick Waxman","chandler"],"phil":["Phil Ament","glassmaker"],"seymour":["Seymour Skye","lookout"],"queen":["Queen Maren","maren"],"wren":["Wren Vale","wren"],"alden":["Alden, the Void Regent","void-regent"],"ghost":["A memory","young"],"nullblade":["Captain Nullblade","captain-nullblade"],"widow":["The Mist Widow","mist-widow"],"loom":["The Loom Mother","loom-mother"],"himothy":["Himothy, the Last Star","himothy"],"voidguard":["Voidguard","voidsteel-knight"],"solmarch":["Solmarch","solmarch"],"queen2":["Queen Maren","maren"],"tam":["Tam","folk"],"bram":["Bram","folk"],"nell":["Nell","folk"],"odo":["Odo","folk"],"odo2":["Odo","folk"],"finn":["Finn","folk"],"marta":["Marta","folk"],"poster":["The Crown's poster",""],"":["",""],"note":["",""]}
var who_more:={}
func who(id:String)->Array:
	if id=="you":return [G.S.name,"you"]
	if WHO.has(id):return WHO[id]
	for n in G.npcs:if n.id==id:return [who_more.get(id,id.capitalize()),n.slug]
	return [who_more.get(id,id.capitalize()),"folk" if Npc.LOOKS.has(id.trim_suffix("2")) else "young"]
func face(id:String)->void:
	var w:Array=who(id);if face_id==id:return
	face_off();face_id=id
	if w[1]=="":return
	if w[1]=="you":
		var h:=HeroRig.new();face_rig=h;face_vp.add_child(h);h.dress(G.player.rig.look);h.trail.visible=false
	elif w[1]=="folk":
		var h:=HeroRig.new();face_rig=h;face_vp.add_child(h);h.dress(Npc.folk(id));h.trail.visible=false
	else:var m:=MobRig.new();m.setup(w[1]);m.hide=FACE_HIDE.get(w[1],[]);face_rig=m;face_vp.add_child(m);m.process_mode=Node.PROCESS_MODE_ALWAYS;m.restyled.connect(func():face_id="";face(id))
	face_rig.yaw=.35;face_rig.shown_yaw=.35;face_rig.param("glow_line",0.);face_rig.param("ghost",1. if id in GHOSTS else 0.)
	for m in face_rig.mats:if m.next_pass:m.next_pass.set_shader_parameter("thick",.42);m.next_pass.set_shader_parameter("back",.07)
	for i in 3:face_rig.tick(.05)
	face_vp.render_target_update_mode=SubViewport.UPDATE_ALWAYS
	face_size();var top:=1.62;var s:=.95
	var fk:String=w[1]+(DB.spider_tail() if w[1] in DB.WEAVERS else "")
	if w[1]!="you" and w[1]!="folk":
		var r:MobRig=face_rig;var hd:int=r.ix.get("head",r.ix.get("body",0));top=(r.P[hd].y+ (r.hi.y-r.P[hd].y)*.36)*Bank.U;s=clampf((r.hi.y-r.P[hd].y)*1.75*Bank.U,.85,3.6)
		if FACE.has(fk):s=FACE[fk][0];top=r.P[hd].y*Bank.U+FACE[fk][1]   # people: the face fills the frame, whatever they wear on their head
	else:
		var st:String=str(face_rig.look.get("style","short")) if face_rig.look.get("gear",{}).get("helm",[]).is_empty() or face_rig.look.get("hide_helm",false) else "hat"
		s={"mohawk":1.16,"bun":1.16,"messy":1.10,"afro":1.10,"short":1.08,"swept":1.08,"hat":1.24}.get(st,1.02);top=1.42+(s-1.)*.42
	var fc:Array=FACE.get(fk,[]);if fc.size()>3:face_rig.yaw=fc[3];face_rig.shown_yaw=fc[3]
	face_cam.size=s;face_cam.rotation=Vector3(-.10,0,0);face_cam.position=Vector3(fc[2] if fc.size()>2 else 0.,top+.9,9.);face_sun.visible=true
const FACE_HIDE:={"voidsteel-knight":["foreL","foreR"],"captain-nullblade":["armB"]}   # a shield or a sword would cut across the face
const FACE:={"voidsteel-knight":[1.12,.17,.0,.3],"ghostwood-witch":[1.40,.26],"pale-hunter":[1.12,.27],"emberweaver":[1.30,.44],"solmarch":[2.3,.40],"void-regent":[1.45,.42],"captain-nullblade":[1.3,.42],"mist-widow":[1.75,.45],"loom-mother":[1.75,.42],"himothy":[2.3,.42],"loom-mother-cat":[1.78,.42,.14],"loom-mother-blob":[1.9,-.1],"remy":[.98,.17],"singer":[.98,.17],"miner":[.98,.17,.06],"weaver":[1.10,.225],"chandler":[.98,.17],"glassmaker":[.98,.17],"lookout":[1.02,.18],"corvin":[.98,.17],"wren":[.98,.17],"maren":[1.02,.19,.07],"nodd":[1.02,.17,.03,.62],"young":[1.02,.17],"collector":[.98,.17]}
var face_n:=0        ## set by the tests
func face_size()->void:   ## as many points as the frame has on this screen, so that nothing is stretched
	var n:=face_n if face_n>0 else maxi(106,int(round(106.*z)));if face_vp.size.x!=n:face_vp.size=Vector2i(n,n)
	face_vp.msaa_3d=Viewport.MSAA_DISABLED if G.stage.pixels else Viewport.MSAA_4X
func face_off()->void:
	face_id="";face_vp.render_target_update_mode=SubViewport.UPDATE_DISABLED
	if face_rig:face_rig.queue_free();face_rig=null
# ---- every frame
func tick(dt:float)->void:
	C.texture_filter=CanvasItem.TEXTURE_FILTER_NEAREST if G.stage.pixels else CanvasItem.TEXTURE_FILTER_LINEAR_WITH_MIPMAPS;low.texture_filter=C.texture_filter
	if not card.is_empty():_card_tick(dt)
	t+=dt;var w:Vector2=get_window().size;z=maxf(1.,minf(w.x/960.,w.y/540.));if G.stage.pixels:z=minf(z,float(G.stage.zoom_f))
	C.scale=Vector2(z,z);low.scale=C.scale;sz=w/z;C.size=sz;mouse=get_window().get_mouse_position()/z
	for a in[pops,nums]:for i in range(a.size()-1,-1,-1):a[i][3 if a==nums else 2]+=dt;if a[i][3 if a==nums else 2]>(.85 if a==nums else 1.2) or (a==pops and not is_instance_valid(a[i][0])):a.remove_at(i)
	for i in range(toasts.size()-1,-1,-1):toasts[i][1]+=dt if talk.is_empty() and fade_<.5 or toasts[i][1]<.3 else 0.;if toasts[i][1]>toast_t(toasts[i][0]):toasts.remove_at(i)
	for i in range(gains.size()-1,-1,-1):gains[i][2]+=dt;if gains[i][2]>3.2:gains.remove_at(i)
	if ban[2]>0.:ban[2]+=dt;if ban[2]>3.2:ban[2]=0.
	if mapn[1]>0.:mapn[1]+=dt;if mapn[1]>3.:mapn[1]=0.
	hurt_=maxf(0.,hurt_-dt*1.6)
	if G.player:var h:=G.player.hp/G.player.maxhp;lag=maxf(h,lag-dt*.35) if lag>h else h
	if bossb and is_instance_valid(bossb):var h:=bossb.hp/bossb.maxhp;blag=maxf(h,blag-dt*.2)
	if face_rig:face_size();face_rig.position.z=G.stage.focus.z;face_cam.position.z=G.stage.focus.z+9.;face_rig.talk=1. if not talk.is_empty() and not talk.done else 0.;face_rig.tick(dt)
	fog_r.visible=fog>.02
	if fog_r.visible:
		var m:ShaderMaterial=fog_r.material;m.set_shader_parameter("k",minf(1.,fog*1.4) if fog>.6 else fog*1.1);m.set_shader_parameter("px",z);m.set_shader_parameter("t",t);m.set_shader_parameter("at",G.stage.screen(G.player.position+Vector3(0,.7,0))/z);m.set_shader_parameter("hole",lerpf(260.,150.,fog))
	if talk_end>0.:
		talk_end-=dt
		if talk_end<=0.:talk={};face_off()
	if not talk.is_empty():
		if not talk.done:
			var n0:=int(talk.n);talk.n+=dt*52.;if int(talk.n)/3!=n0/3 and talk.text.substr(n0,1)!=" ":G.audio.voice(talk.who)
			if talk.n>=talk.text.length():talk.done=true
		if not talk.has("ask") and (G.input.hit("ok") or G.input.hit("attack")) and talk_end<=0.:
			if not talk.done:talk.done=true;talk.n=9999.
			else:advance.emit()
	if not G.in_test:
		var mm:=Input.MOUSE_MODE_HIDDEN if G.input.pad or aiming() else Input.MOUSE_MODE_VISIBLE
		if Input.mouse_mode!=mm:Input.mouse_mode=mm
	_menu_input();C.queue_redraw();low_t+=dt
	var show_:bool=G.in_game and not hide_hud and screen=="" and talk.is_empty() and not G.busy and scene_bars<=.3 and G.player!=null and G.world!=null
	if show_!=low.visible or low_t>=.032 and show_:low.visible=show_;low_t=0.;low.queue_redraw()
# ---- moving through the menus with keys or a controller
const DIRS:=[["up",Vector2(0,-1)],["down",Vector2(0,1)],["left",Vector2(-1,0)],["right",Vector2(1,0)]]
var nav:=Vector2.ZERO;var nav_t:=0.
var tab_cb:=Callable();var sub_cb:=Callable();var sub_n:="";var tab_n:="Tabs";var mapping:=false;var turning:=false   ## of this frame: LB RB, LT RT, right stick
var at_:=Rect2();var hot_n:=0;var ring:=Rect2()
func _dir()->Vector2:   ## the way that is held down
	var I:=G.input
	for d in DIRS:if I.held(d[0]):return d[1]
	if I.pad and not I.test:
		var s:=Vector2(Input.get_joy_axis(0,JOY_AXIS_LEFT_X),Input.get_joy_axis(0,JOY_AXIS_LEFT_Y));var near:=.35 if nav!=Vector2.ZERO else .55
		if s.length()>near:
			if nav!=Vector2.ZERO and s.dot(nav)>s.length()*.6:return nav   # a thumb is never quite straight
			return Vector2(signf(s.x),0) if absf(s.x)>absf(s.y) else Vector2(0,signf(s.y))
	return Vector2.ZERO
func _navigate(dt:float)->void:
	if screen=="new" and sc.naming and not G.input.pad:nav=Vector2.ZERO;return
	for d in DIRS:
		if G.input.hit(d[0]):nav=d[1];nav_t=.32;_step(nav);return
	var d:=_dir()
	if d==Vector2.ZERO:nav=d;return
	if d!=nav:nav=d;nav_t=.32;_step(d);return
	nav_t-=dt
	if nav_t<=0.:nav_t=.09;_step(d)
func _step(d:Vector2)->void:
	away=false
	if focus>=0 and focus<hot.size() and d.x!=0. and hot[focus][2].has("adj"):hot[focus][2].adj.call(int(d.x));G.audio.play("tick",-12.);return
	_move(d)
func _menu_input()->void:
	if hot.is_empty():click=false;nav=Vector2.ZERO;nav_t=.2;return
	var I:=G.input
	if not I.pad and not I.test and I.mouse_moved>0.:
		away=true
		for i in hot.size():if hot[i][0].has_point(mouse):focus=i;at_=hot[i][0];away=false
	elif I.pad:away=false
	I.mouse_moved=0.;_navigate(get_process_delta_time())
	if I.pad and not I.test and screen!="":
		for q in[["flask",tab_cb,-1],["special",tab_cb,1],["block",sub_cb,-1],["attack",sub_cb,1]]:
			if I.hit(q[0]) and q[1].is_valid():q[1].call(q[2]);focus=-1;G.audio.play("tick",-10.);return
		if I.hit("use"):
			for i in hot.size():if hot[i][2].has("main"):_press(i);return
	var hitm:bool=I.hit("attack") and not I.pad and not I.test
	if hitm:
		for i in range(hot.size()-1,-1,-1):if hot[i][0].has_point(mouse):focus=i;at_=hot[i][0];_press(i);return
	elif (I.hit("ok") and not (screen=="new" and sc.naming and not I.pad)) and focus>=0 and focus<hot.size():
		if away and talk.is_empty() and hot[focus][2].get("bare",false):away=false
		else:_press(focus)
func _press(i:int)->void:
	if hot[i][2].get("off",false):G.audio.play("no",-6.);return
	G.audio.play("tick",-8.);var cb:Callable=hot[i][1];cb.call()
func _can(i:int)->bool:return not (hot[i][2].has("nofocus") or hot[i][2].has("skip"))
func _first()->int:   ## where a menu begins
	for i in hot.size():if _can(i) and hot[i][2].has("start"):return i
	for i in hot.size():if _can(i) and not hot[i][2].get("off",false):return i
	return 0
func _beside(a:Rect2,d:Vector2)->bool:   ## is there anything at all to that side
	for i in hot.size():
		if i!=focus and _can(i) and not hot[i][2].get("off",false):
			var q:Rect2=hot[i][0];if (q.position.x-a.end.x if d.x>0. else a.position.x-q.end.x)>=-5.:return true
	return false
func _move(d:Vector2)->void:
	if focus<0 or focus>=hot.size():focus=_first();return
	var a:Rect2=hot[focus][0];var side:=d.x!=0.;var k:=0 if side else 1;var o:=1-k;var b:=-1
	for wrap in (1 if side and _beside(a,d) else 2):   # first what lies that way, then around to the other end of the same row or column
		var best:=1e9
		for i in hot.size():
			if i==focus or not _can(i):continue
			var q:Rect2=hot[i][0];var f:float=(q.position[k]-a.end[k]) if d[k]>0. else (a.position[k]-q.end[k]);if wrap==1:f+=sz[k]*2.
			if f<-5.:continue
			var g:=maxf(0.,maxf(q.position[o]-a.end[o],a.position[o]-q.end[o]));if g>(26. if side else 1e6) or (wrap==1 and g>0.):continue
			var v:=f+g*(6. if side else 1.6)+absf(q.get_center()[o]-a.get_center()[o])*.3;if v<best:best=v;b=i
		if b>=0:break
	if b<0 and side:   # nothing beside it: the closest one that way, however much higher or lower
		var best:=1e9
		for i in hot.size():
			if i==focus or not _can(i) or hot[i][2].get("off",false):continue
			var q:Rect2=hot[i][0];var f:float=(q.position.x-a.end.x) if d.x>0. else (a.position.x-q.end.x)
			if f<-5.:continue
			var v:=maxf(0.,f)*.6+absf(q.get_center().y-a.get_center().y)-(400. if hot[i][2].get("sel",false) and hot[i][2].has("start") else 0.);if v<best:best=v;b=i
	if b>=0:focus=b;at_=hot[b][0];G.audio.play("tick",-14.)
## what the buttons of the controller do here
func _hints()->void:
	var L:=[];var o:Dictionary=hot[focus][2] if focus>=0 and focus<hot.size() else {}
	if o.has("adj"):L.append(["Left, right","Change"])
	else:L.append(["A","Choose"])
	for h in hot:if h[2].has("main") and not h[2].get("off",false) and not (o.has("main")):L.append(["X",h[2].main])
	if tab_cb.is_valid():L.append(["LB  RB",tab_n])
	if sub_cb.is_valid():L.append(["LT  RT",sub_n])
	if turning:L.append(["Right stick","Turn"])
	if mapping:L.append(["Right stick","Move, press to zoom"])
	if not screen in["title","class"]:L.append(["B","Back"])
	if screen in sc.PAGES:L.append(["Select","Close"])
	var w:=0.;for l in L:w+=width(l[0],14)+width(l[1],14)+30
	var x:=(sz.x-w)*.5+6;var y:=sz.y-21.;C.draw_rect(Rect2(x-12,y-2,w+12,21),Color(.05,.03,.07,.9))
	for l in L:var kw:=width(l[0],14)+10;C.draw_rect(Rect2(x,y,kw,17),Color("2a1c1a"));C.draw_rect(Rect2(x,y,kw,17),Color("c8a060"),false,1.);txt(Vector2(x+5,y+3),l[0],14,GOLD);txt(Vector2(x+kw+5,y+3),l[1],14);x+=kw+width(l[1],14)+20
func draw(_c:Control)->void:
	hot=[];tip_=[];tab_cb=Callable();sub_cb=Callable();tab_n="Tabs";turning=false;mapping=false
	over=true
	if G.in_game and not hide_hud and screen!="title":_hud()
	over=false
	Ak.draw(self)
	if hurt_>.01:for i in 4:var a:=hurt_*.16*(4-i);var q:=i*7.;C.draw_rect(Rect2(Vector2(q,q),sz-Vector2(q,q)*2.),Color(.8,.1,.08,a),false,7.)
	if scene_bars>0.:C.draw_rect(Rect2(0,0,sz.x,34*scene_bars),Color(.02,.02,.05));C.draw_rect(Rect2(0,sz.y-34*scene_bars,sz.x,34*scene_bars),Color(.02,.02,.05))
	if fade_>.001:C.draw_rect(Rect2(Vector2.ZERO,sz),Color(fade_c,fade_))
	if not crossing.is_empty() and fade_>.6:_crossing()
	if scene_text!="":
		para(Vector2(sz.x*.5-250,sz.y*.42),scene_text,500,20,Color("3a2114") if fade_c.v>.6 and fade_>.4 else INK,-1,1);hud.cap(Vector2(sz.x-34,sz.y-24),"ok",false);txt(Vector2(sz.x-50,sz.y-30),"Continue",13,DIM,2)
	if not card.is_empty():_card()
	elif not talk.is_empty():_talk()
	elif screen!="":
		if screen!="title":C.draw_rect(Rect2(Vector2.ZERO,sz),Color(.03,.02,.05,.62))
		sc.call("s_"+screen)
	if ban[2]>0.:
		var a:=clampf(minf(ban[2]*4.,(3.2-ban[2])*2.),0.,1.);var y:=sz.y*.27;C.draw_rect(Rect2(0,y-10,sz.x,62),Color(.04,.02,.06,.62*a));txt(Vector2(sz.x*.5,y-4),ban[0],30,Color(GOLD,a),1);txt(Vector2(sz.x*.5,y+30),ban[1],15,Color(INK,a),1)
	var fk:=screen+str(talk.has("ask"))
	if fkey!=fk:fkey=fk;focus=-1
	elif focus>=0 and hot.size()!=hot_n and hot_n>0 and hot.size()>0:   # the buttons changed: stay at the same place
		var b:=-1;var best:=1e9;for i in hot.size():if _can(i):var v:float=hot[i][0].get_center().distance_to(at_.get_center());if v<best:best=v;b=i
		focus=b
	hot_n=hot.size()
	if hot.size()>0:
		if focus<0 or focus>=hot.size():focus=_first();ring=hot[focus][0]
		at_=hot[focus][0]
		if G.input.pad and not at_.size==Vector2.ZERO:
			var rk:=1.-exp(-36.*get_process_delta_time());ring=Rect2(ring.position.lerp(at_.position,rk),ring.size.lerp(at_.size,rk));C.draw_rect(ring.grow(2.+.6*sin(t*6.)),Color(GOLD,.9),false,2.)
	if G.input.pad and screen!="" and screen!="credits" and talk.is_empty():_hints()
	if tip_.size()>0:_tip()
func _tip()->void:
	var w:=60.;for l in tip_:w=maxf(w,minf(250.,width(l[0],l[2] if l.size()>2 else 15)))
	var h:=0.;for l in tip_:h+=pheight(l[0],w+2,l[2] if l.size()>2 else 15)+2
	var p=(mouse if not G.input.pad and not G.input.test else hot[focus][0].end if focus>=0 and focus<hot.size() else mouse)+Vector2(12,8);p.x=minf(p.x,sz.x-w-24);p.y=minf(p.y,sz.y-h-18);var r:=Rect2(p,Vector2(w+18,h+12));C.draw_rect(r,Color(.06,.04,.08,.97));C.draw_rect(r,Color("c8a060"),false,1.);var y=p.y+7
	for l in tip_:y+=para(Vector2(p.x+9,y),l[0],w+2,l[2] if l.size()>2 else 15,l[1])+2
func _talk()->void:
	var w:=minf(640.,sz.x-40);var big:bool=G.S.opt.get("bigtext",false);var h:=130. if big else 118.;var r:=Rect2((sz.x-w)*.5,sz.y-h-14,w,h);var W:Array=who(talk.who);var fx_:bool=W[1]!="";panel(r)
	var x:=r.position.x+18.
	if fx_:
		var q:=Rect2(r.position+Vector2(12,h-126.),Vector2(112,112));C.draw_rect(q,Color("241a26"));var tint:=Color("3a4a5c") if G.world==null else Color.html(G.world.look.p[1]).darkened(.35);C.draw_rect(q.grow(-3),tint);C.draw_texture_rect(face_vp.get_texture(),Rect2((q.position*z).round()/z+Vector2(3,3),Vector2(face_vp.size)/z),false);C.draw_rect(q,Color("c8a060"),false,2.);x=q.end.x+14
	if W[0]!="":txt(Vector2(x,r.position.y+12),W[0],24 if big else 21,GOLD)
	para(Vector2(x,r.position.y+((39 if big else 37) if W[0]!="" else 20)),talk.text,r.end.x-x-18,21 if big else 18,INK,int(talk.n))
	if talk.has("ask"):
		var n:int=talk.ask.size();var bw:=0.;for s in talk.ask:bw=maxf(bw,width(s,20 if big else 18)+34)
		for i in n:btn(Rect2(r.end.x-bw-10,r.position.y-8-(n-i)*30,bw,27),talk.ask[i],func():picked.emit(i),{"size":20 if big else 18})
	if talk.has("ask") and G.input.pad:hud.cap(Vector2(r.end.x-24,r.end.y-20),"ok");txt(Vector2(r.end.x-38,r.end.y-26),"Choose",13,DIM,2)
	elif not talk.has("ask"):   # which button goes on
		var b:=sin(t*5.)*1.5 if talk.done else 0.;hud.cap(Vector2(r.end.x-24,r.end.y-20+b),"ok",talk.done);txt(Vector2(r.end.x-38,r.end.y-26),"Continue" if talk.done else "Skip",13,INK if talk.done else Color(DIM,.6),2)
## a card that stays until you have read it: something new you can do. o: title, text, icon, dots [had, have], key
var jingle:=-9.   ## when the last loud jingle began
var card:={};signal carded
func show_card(o:Dictionary)->void:
	var was:bool=G.busy;G.busy=true;card=o.duplicate();card.t=0.;G.audio.play("level");await carded;card={};G.busy=was;await get_tree().process_frame
func _card_tick(dt:float)->void:
	card.t+=dt
	if card.t>.7 and (G.input.hit("ok") or G.input.hit("attack") or G.input.hit("use")):carded.emit()
func _card()->void:
	var a:=clampf(card.t*4.,0.,1.);var w:=430.;var th:=pheight(card.text,w-56.,17);var h:=(150. if not card.has("piece") else 152.)+th+(26. if card.has("dots") else 0.);var r:=Rect2((sz.x-w)*.5,(sz.y-h)*.5-10.+(1.-a)*20.,w,h);C.draw_rect(Rect2(Vector2.ZERO,sz),Color(.02,.01,.04,.45*a));panel(r,a)
	txt(Vector2(sz.x*.5,r.position.y+16),"Something new",14,Color(DIM,a),1);txt(Vector2(sz.x*.5,r.position.y+34),card.title,28,Color(GOLD,a),1);var y:=r.position.y+72.
	if card.has("piece"):sc.more.piece(int(card.piece),Vector2(sz.x*.5,y+24.),1.5,true,a);y+=52.
	if card.has("icon"):
		var q:=Vector2(sz.x*.5,y+22.);for i in 10:var d:=Vector2.from_angle(t*.4+TAU*i/10.);var n:=Vector2(-d.y,d.x);C.draw_colored_polygon(PackedVector2Array([q+n*3.,q+d*(30. if i%2 else 24.),q-n*3.]),Color(1.,.84,.4,.25*a))
		fit(card.icon,Rect2(q-Vector2(22,22),Vector2(44,44)),Color(1,1,1,a),2.);y+=50.
	if card.has("dots"):
		var n:int=card.dots[1];for i in n:
			var p:=Vector2(sz.x*.5+(i-(n-1)*.5)*22.,y+10.);var new_:bool=i>=int(card.dots[0]);C.draw_circle(p,8.,Color(.05,.03,.06,a));C.draw_circle(p,6.+(1.6*sin(t*6.) if new_ else 0.),Color(Color("fff0a0") if new_ else Color("9fe0ff"),a))
		y+=26.
	para(Vector2(r.position.x+28,y+4),card.text,w-56.,17,Color(INK,a),-1,1)
	if card.t>.7:hud.cap(Vector2(r.end.x-30,r.end.y-20),"ok");txt(Vector2(r.end.x-46,r.end.y-26),"Continue",13,INK,2)
func at_screen(p:Vector3)->Vector2:return G.stage.screen(p)/z
func _hud()->void:
	var P:=G.player;if P==null or G.world==null:return
	# marks over people and enemies
	for e in G.enemies:
		if not is_instance_valid(e) or e.fake_of if e is Boss else false:continue
		if e.alive() and e.bar>0. and e!=bossb and G.S.opt.get("bars",true):
			var q:=at_screen(e.position+Vector3(0,e.d.h+.35,0));var w:=34. if not e.d.u else 46.;C.draw_rect(Rect2(q.x-w/2-1,q.y-1,w+2,6),Color(.05,.03,.06,.9));C.draw_rect(Rect2(q.x-w/2,q.y,w*clampf(e.hp/e.maxhp,0,1),4),Color("e0503c") if not e.d.u else Color("e8a030"))
			if e.shield>0.:C.draw_rect(Rect2(q.x-w/2,q.y-3,w*e.shield/maxf(e.shield0,1.),2),Color("bfe8ff"))
	for n in nums:
		var q:=at_screen(n[0]);var u:float=n[3]/.85;var s:int=[0,13,18,24][n[4]];q+=Vector2(n[5]*u,-24*sin(minf(1.,u*1.4)*PI*.5));txt(q,n[1],s,Color(n[2],clampf((1.-u)*3.,0.,1.)),1)
	for n in pops:
		if is_instance_valid(n[0]):var q:=at_screen(n[0].position+Vector3(0,(n[0].d.h if "d" in n[0] else 1.9)+.5,0));var w_:=1.+.5*maxf(0.,1.-n[2]*7.) if n.size()>3 else 1.;txt(q-Vector2(0,n[2]*16+(16. if n.size()>3 else 0.)),n[1],int((26 if n.size()>3 else 18)*w_),Color(G.player.sp_col().lerp(Color.WHITE,.45) if n.size()>3 else GOLD,clampf((1.2-n[2])*3.,0.,1.)),1)
	if G.busy or scene_bars>.3 or screen!="" or not talk.is_empty():_messages();return   # a menu has the screen for itself
	_cart()
	var mk:Vector3=G.quest.marker()
	if mk!=Vector3.INF:
		var q:=at_screen(mk+Vector3(0,2.6,0));var m:=30.;var on=Rect2(m,m+30,sz.x-m*2,sz.y-m*2-30).has_point(q) and hud.clear_of(q)==q;var bob:=sin(t*4.)*3.
		if on:_arrow(q+Vector2(0,bob),PI*.5)
		elif G.S.opt.get("arrow",true):
			var c0:=sz*.5;var d:=(q-c0);var k:=minf((sz.x*.5-m)/maxf(absf(d.x),.01),(sz.y*.5-m-12)/maxf(absf(d.y),.01));_arrow(hud.clear_of(c0+d*minf(k,1.))+d.normalized()*bob,d.angle())
	hud.grave_mark();hud.exits();_cross()
	if bossb and is_instance_valid(bossb):
		var w:=minf(420.,sz.x-540.);w=maxf(w,260.);var x0:=(sz.x-w)*.5;var yb:=34.;txt(Vector2(sz.x*.5,yb-20),bossb.d.n,20,INK,1);C.draw_rect(Rect2(x0-2,yb-2,w+4,13),Color(.05,.03,.06,.95));C.draw_rect(Rect2(x0,yb,w*clampf(blag,0,1),9),Color("8a3020"));C.draw_rect(Rect2(x0,yb,w*clampf(bossb.hp/bossb.maxhp,0,1),9),Color("e0503c"));C.draw_rect(Rect2(x0,yb,w*clampf(bossb.hp/bossb.maxhp,0,1),2),Color("ff9a78"));C.draw_rect(Rect2(x0-2,yb-2,w+4,13),Color("c8a060"),false,1.);C.draw_rect(Rect2(x0+w*.5,yb,1,9),Color(0,0,0,.6))
		if bossb.shield>0.:C.draw_rect(Rect2(x0,yb-4,w*bossb.shield/maxf(bossb.shield0,1.),2),Color("fff0a0"))
	if sight>.01:txt(Vector2(sz.x*.5,sz.y*.3),"Find her!",18,Color(RED,.6+.4*sin(t*9.)),1);C.draw_rect(Rect2(sz.x*.5-60,sz.y*.3+22,120,5),Color(.05,.03,.06));C.draw_rect(Rect2(sz.x*.5-59,sz.y*.3+23,118*sight,3),RED)
	if not G.near.is_empty() and not P.ko:
		var p:Vector3=G.near.node.position if G.near.has("node") and is_instance_valid(G.near.node) else G.near.pos;var q:=at_screen(p+Vector3(0,float(G.near.get("h",2.1)),0));var n:=G.input.name("use");var w:=width(n)+16+width(G.near.label);if absf(q.x-sz.x*.5)<220.+w*.5:q.y=minf(q.y,hud.top-26.);C.draw_rect(Rect2(q.x-w*.5-4,q.y-3,w+8,22),Color(.05,.03,.07,.8));key(Vector2(q.x-w*.5,q.y),"use",G.near.label)
	_messages()
## while you play, the mouse is a small crosshair. With a controller it stands where you aim, as far as your weapon reaches
func aiming()->bool:return G.in_game and G.player!=null and G.world!=null and screen=="" and talk.is_empty() and card.is_empty() and not G.busy and not G.changing and scene_bars<=.3 and not hide_hud and not G.player.ko and fade_<.5
func _cross()->void:
	if not aiming():return
	var P:=G.player;var p:=mouse
	if G.input.pad or G.input.test:
		if not P.aims:return
		p=at_screen(P.position+P.aim*P.reach_to()+Vector3(0,.6,0))
	elif not Rect2(Vector2.ZERO,sz).has_point(p):return
	var foe:=false
	for e in G.enemies:if is_instance_valid(e) and e.alive():if at_screen(e.position+Vector3(0,.7,0)).distance_to(p)<20.+e.rad*14.:foe=true
	var c:=Color("ff8a70") if foe else Color("fff4dc");var gap:=4. if P.atk=="" else 6.
	for k in 2:
		for i in 4:var d:=Vector2.from_angle(i*PI*.5);C.draw_line(p+d*gap,p+d*(gap+6.),Color(.04,.02,.05,.85) if k==0 else c,4. if k==0 else 1.8,true)
		C.draw_circle(p,2.4 if k==0 else 1.2,Color(.04,.02,.05,.85) if k==0 else c)
func _arrow(p:Vector2,a:float,k:=1.,c:=GOLD)->void:
	var d:=Vector2(cos(a),sin(a))*k;var s:=Vector2(-d.y,d.x);C.draw_colored_polygon(PackedVector2Array([p+d*11,p-d*7+s*9,p-d*3,p-d*7-s*9]),Color(.1,.05,.05));C.draw_colored_polygon(PackedVector2Array([p+d*8,p-d*5+s*6,p-d*2,p-d*5-s*6]),c)
func _messages()->void:
	if G.in_game:G.feats.draw(get_process_delta_time())
	var y=hud.top-28. if not G.busy and scene_bars<.3 and screen=="" and talk.is_empty() and hud.top>0. else sz.y-34.
	for i in range(toasts.size()-1,-1,-1):
		var a:=clampf(minf(toasts[i][1]*5.,(toast_t(toasts[i][0])-toasts[i][1])*2.),0.,1.);var w:=width(toasts[i][0],16);C.draw_rect(Rect2(sz.x*.5-w*.5-10,y-3,w+20,22),Color(.05,.03,.07,.75*a));txt(Vector2(sz.x*.5,y+1),toasts[i][0],16,Color(INK,a),1);y-=26
	var gy:=sz.y*.5
	for g in gains:var a:=clampf(minf(g[2]*6.,(3.2-g[2])*2.),0.,1.);fit(DB.micon(g[0]),Rect2(14,gy,26,20),Color(1,1,1,a));txt(Vector2(46,gy+4),"+%d %s"%[g[1],DB.mname(g[0])],16,Color(INK,a));gy+=24
	if mapn[1]>0. and ban[2]<=0.:var a:=clampf(minf(mapn[1]*3.,(3.-mapn[1])*2.),0.,1.);txt(Vector2(sz.x*.5,sz.y*.2),mapn[0],30,Color(INK,a),1)
func reset()->void:talk_end=0.;card={};pops.clear();nums.clear();toasts.clear();gains.clear();ban=["","",0.];mapn=["",0.];fog=0.;sight=0.;bossb=null;talk={};face_off();scene_bars=0.;scene_text="";screen=""
func open(s:String)->void:
	if screen=="":G.audio.play("open",-8.)
	screen=s;focus=-1;fkey=s+"false";away=not G.input.pad and not G.input.test
func shut()->void:screen="";G.audio.play("shut",-10.);if G.player and G.in_game:G.player.refresh()
