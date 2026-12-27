class_name Game extends Node
## Starts everything and runs one frame after the other.
var opt:={}
var args:={}
var title_t:=0.
func _ready()->void:
	G.game=self;get_window().title="Long Live the Thief";var f:="user://options.json"
	if FileAccess.file_exists(f):var j=JSON.parse_string(FileAccess.get_file_as_string(f));if j is Dictionary:opt=j
	G.stage=Stage.new();add_child(G.stage);G.fx=Fx.new();G.stage.vp.add_child(G.fx);G.audio=load("res://scripts/audio.gd").new();add_child(G.audio);G.quest=Quest.new();add_child(G.quest);G.ui=Ui.new();add_child(G.ui);G.player=Player.new();G.player.name="You";apply()
	if not args.has("test"):to_title()
func apply()->void:
	if G.S is Dictionary and not G.S.is_empty():G.S.opt=opt
	if not args.has("test"):
		var full:bool=opt.get("full",true);var w:=get_window()
		if full!=(w.mode==Window.MODE_FULLSCREEN):w.mode=Window.MODE_FULLSCREEN if full else Window.MODE_WINDOWED
		var o:=FileAccess.open("user://options.json",FileAccess.WRITE)
		if o:o.store_string(JSON.stringify(opt))
	G.stage.pixels=opt.get("pixels",false);opt.erase("curve");opt.erase("grit");Fx.clear=opt.get("clear",false);G.stage.gfx=clampi(int(opt.get("gfx",2)),0,2);G.stage.aa=clampi(int(opt.get("aa",1)),0,2);Engine.max_fps=[0,30,60,120,240][clampi(int(opt.get("fps",0)),0,4)] if not args.has("test") else 0;G.stage.view_to=clampf(float(opt.get("view",Stage.VIEW)),Stage.NEAR,Stage.FAR);G.stage.calm=.25 if opt.get("calm",false) else 1.;G.set_warn=1.4 if opt.get("slowwarn",false) else 1.;G.audio.volumes(opt.get("music",.6),opt.get("sound",.8))
	if args.has("test"):G.stage.gfx=int(args.get("gfx",1));G.stage.aa=int(args.get("aa",0))   # test pictures are drawn without a graphics card
	if G.in_game:G.player.refresh()
func to_title()->void:
	if G.in_game:G.save()
	G.in_game=false;G.clear_map();G.quest.stop();G.ui.reset();G.busy=false;G.changing=false
	if G.player.get_parent():G.player.get_parent().remove_child(G.player)
	G.S={"opt":opt,"cls":"melee"};G.world=World.new();G.world.setup("starbrook",G.stage);G.stage.vp.add_child(G.world);G.stage.show.modulate=Color(.62,.66,.95);G.audio.song("title");G.ui.sc.slots=[];G.ui.open("title")
func begin(slot:int,nm:String,look:Dictionary)->void:
	G.slot=slot;G.S=G.fresh(nm if nm!="" else "Robin","melee",look);G.S.opt=opt;G.start_gear("melee");_enter_game(true)
func start(slot:int,S:Dictionary)->void:
	G.slot=slot;G.S=S;G.S.opt=opt;_enter_game(false)
func _enter_game(new_:bool)->void:
	G.ui.screen="";G.busy=true;G.changing=true;await G.ui.fade(1.,.4);G.map_id="";G.in_game=true;G.player.revive();G.player.refresh(true);G.player.flask=G.flask_max()
	if new_:G.enter("in_heal","in")
	else:
		var m:String=G.S.map
		if m.begins_with("d") and m.length()==2 or not FileAccess.file_exists("res://data/maps/%s.json"%m):var r:Dictionary=G.S.safe if not G.S.safe.is_empty() else {"map":"in_heal","spot":"in"};G.enter(r.map,r.spot)
		elif m=="in_home" and not G.home_open():G.enter("starbrook","plaza")
		else:G.enter(m,"",Vector3(G.S.pos[0],0,G.S.pos[1]) if G.S.pos.size()==2 else Vector3.INF)
	await get_tree().process_frame;G.busy=false;G.changing=false;G.quest.arrived();await G.open_eyes(.5)
	if not new_ and G.max_dash()>int(G.S.flags.get("dash_seen",2)):G.dash_won()
func switch_class(c:String)->void:
	var S:=G.S;S.gear[S.cls]={"wear":S.wear,"weapons":S.weapons,"cur":S.cur};S.cls=c;var g:Dictionary=S.gear[c]
	if g.is_empty():G.start_gear(c)
	else:S.wear=g.wear;S.weapons=g.weapons;S.cur=g.cur
	G.player.refresh(true);G.fx.rise(G.player.position,40,G.glow_color(),.6,2.);G.audio.play("level");G.save()
func _notification(w:int)->void:
	if w==NOTIFICATION_WM_CLOSE_REQUEST and G.in_game:G.save()
	if w==NOTIFICATION_APPLICATION_FOCUS_OUT and G.in_game and not G.busy and G.ui and G.ui.screen=="" and not args.has("test"):G.ui.open("menu")
func _input(e:InputEvent)->void:
	if e is InputEventMouseMotion:G.input.mouse_moved=1.
	if e is InputEventMouseButton and e.pressed and e.button_index in[MOUSE_BUTTON_WHEEL_UP,MOUSE_BUTTON_WHEEL_DOWN] and G.in_game and G.ui.screen=="" and G.ui.talk.is_empty():zoom_by(-.06 if e.button_index==MOUSE_BUTTON_WHEEL_UP else .06)
	elif e is InputEventMouseButton and e.pressed and e.button_index in[MOUSE_BUTTON_WHEEL_UP,MOUSE_BUTTON_WHEEL_DOWN] and G.ui.screen=="map":G.ui.wheel+=1. if e.button_index==MOUSE_BUTTON_WHEEL_UP else -1.
	if e is InputEventKey and G.ui.screen=="new" and G.ui.sc.naming:
		G.ui.sc.type_key(e)
		if e.pressed and (e.keycode==KEY_ENTER and G.ui.sc.nm.strip_edges()!="" or e.keycode in[KEY_DOWN,KEY_TAB]):G.ui.sc.naming=false
func _process(dt:float)->void:
	dt=minf(dt,.05)
	if args.has("test"):dt=1./60.
	step(dt)
func step(dt:float)->void:
	var U:Ui=G.ui
	if G.in_game:
		var I:=G.input
		if U.screen!="" and not U.sc.locked():
			if I.hit("menu") or (U.screen=="bag" and I.hit("bag")) or (U.screen=="map" and I.hit("map")) or (U.screen=="follow" and I.hit("quest")) or (I.pad and (I.hit("back") or I.hit("map") and U.screen in U.sc.PAGES)):U.sc.back()
		elif U.screen=="" and not G.busy and not G.changing and not G.player.ko:
			if I.hit("menu"):U.open("menu")
			elif I.hit("bag"):U.open("bag")
			elif I.hit("map"):U.open(U.sc.page if I.pad else "map")
			elif I.hit("zoom"):zoom_next()
			elif I.hit("w1") or I.hit("w2"):_swap()
			elif I.hit("quest"):U.open("follow")
		if U.screen=="":G.tick(dt)
	else:
		if (G.input.hit("menu") or (G.input.pad and G.input.hit("back"))) and U.screen!="title" and U.screen!="":U.sc.back()
		title_t+=dt;G.stage.focus=Vector3(sin(title_t*.05)*22.,0,2.+sin(title_t*.031)*5.);G.now+=dt;G.fx.tick(dt)
		if randf()<dt*6.:G.fx.rise(G.stage.focus+Vector3(randf_range(-14,14),0,randf_range(-7,6)),1,Color("ffe9a0"),.5,1.)
	if keep_t>0.:
		keep_t-=dt
		if keep_t<=0. and not args.has("test"):
			var o:=FileAccess.open("user://options.json",FileAccess.WRITE);if o:o.store_string(JSON.stringify(opt))
	U.tick(dt);G.stage.place(dt);G.audio.tick(dt)
func zoom_by(d:float)->void:   ## the wheel of the mouse: a little closer or farther
	opt["view"]=snappedf(clampf(G.stage.view_to+d,Stage.NEAR,Stage.FAR),.01);G.stage.view_to=opt.view;keep_t=1.
func zoom_next()->void:   ## the controller: near, normal, far, and around again
	var L:=[.9,Stage.VIEW,Stage.FAR];var i:=0
	for k in 3:if absf(L[k]-G.stage.view_to)<absf(L[i]-G.stage.view_to):i=k
	zoom_by(L[(i+1)%3]-G.stage.view_to);G.audio.play("tick",-10.)
var keep_t:=0.
func _swap()->void:
	if G.fighting():G.ui.toast("Not in the middle of a fight.");return
	var k:=1-int(G.S.cur)
	if G.S.weapons[k]!=null:G.S.cur=k;G.player.refresh();G.audio.play("equip")
