class_name Pad extends RefCounted
## Keyboard, mouse and controller in one place.
var pad:=false
var mouse_moved:=0.
const KEYS:={"up":[KEY_W,KEY_UP],"down":[KEY_S,KEY_DOWN],"left":[KEY_A,KEY_LEFT],"right":[KEY_D,KEY_RIGHT],"dash":[KEY_SPACE],"special":[KEY_Q],"flask":[KEY_R],"use":[KEY_E],"bag":[KEY_TAB,KEY_I],"map":[KEY_M],"menu":[KEY_ESCAPE],"w1":[KEY_1],"w2":[KEY_2],"ok":[KEY_ENTER,KEY_SPACE,KEY_E],"help":[KEY_F1],"quest":[KEY_T]}
const BTN:={"dash":JOY_BUTTON_A,"special":JOY_BUTTON_RIGHT_SHOULDER,"flask":JOY_BUTTON_LEFT_SHOULDER,"use":JOY_BUTTON_X,"map":JOY_BUTTON_BACK,"menu":JOY_BUTTON_START,"zoom":JOY_BUTTON_RIGHT_STICK,"w1":JOY_BUTTON_DPAD_LEFT,"w2":JOY_BUTTON_DPAD_RIGHT,"quest":JOY_BUTTON_DPAD_UP,"ok":JOY_BUTTON_A,"back":JOY_BUTTON_B,"up":JOY_BUTTON_DPAD_UP,"down":JOY_BUTTON_DPAD_DOWN,"left":JOY_BUTTON_DPAD_LEFT,"right":JOY_BUTTON_DPAD_RIGHT}
const NAMES:={"use":["E","X"],"attack":["Left click","RT"],"block":["Right click","LT"],"dash":["Space","A"],"special":["Q","RB"],"flask":["R","LB"],"bag":["Tab","Select"],"map":["M","Select"],"menu":["Esc","Start"],"ok":["E","A"],"back":["Esc","B"],"zoom":["Wheel","Right stick, click"],"move":["W A S D","Left stick"],"w1":["1","Left on the pad"],"w2":["2","Right on the pad"],"quest":["T","Up on the pad"]}
var fake:Dictionary={}      ## used by the play tests
var fake_hit:Dictionary={}
var fake_move:=Vector2.ZERO
var fake_aim:=Vector3.ZERO
var test:=false
static func setup()->void:
	for a in KEYS:
		if not InputMap.has_action(a):InputMap.add_action(a,.45)
		for k in KEYS[a]:var e:=InputEventKey.new();e.physical_keycode=k;InputMap.action_add_event(a,e)
	for a in BTN:
		if not InputMap.has_action(a):InputMap.add_action(a,.45)
		var e:=InputEventJoypadButton.new();e.button_index=BTN[a];InputMap.action_add_event(a,e)
	for q in[["attack",MOUSE_BUTTON_LEFT,JOY_AXIS_TRIGGER_RIGHT],["block",MOUSE_BUTTON_RIGHT,JOY_AXIS_TRIGGER_LEFT]]:
		InputMap.add_action(q[0],.35);var e:=InputEventMouseButton.new();e.button_index=q[1];InputMap.action_add_event(q[0],e);var j:=InputEventJoypadMotion.new();j.axis=q[2];j.axis_value=1.;InputMap.action_add_event(q[0],j)
func note(e:InputEvent)->void:
	if e is InputEventJoypadButton or (e is InputEventJoypadMotion and absf(e.axis_value)>.4):pad=true
	elif e is InputEventMouseMotion:
		if e.relative.length()>2.:pad=false
	elif e is InputEventMouseButton or e is InputEventKey:pad=false
	var m:=Input.MOUSE_MODE_HIDDEN if pad else Input.MOUSE_MODE_VISIBLE   # no pointer while a controller is in use
	if Input.mouse_mode!=m:Input.mouse_mode=m
func name(a:String)->String:return NAMES.get(a,["",""])[1 if pad else 0]
func move()->Vector3:
	if test:return Vector3(fake_move.x,0,fake_move.y)
	var k:=Vector2(Input.get_axis("left","right"),Input.get_axis("up","down")) if not pad else Vector2.ZERO
	var s:=Vector2(Input.get_joy_axis(0,JOY_AXIS_LEFT_X),Input.get_joy_axis(0,JOY_AXIS_LEFT_Y))
	if s.length()<.2:s=Vector2.ZERO
	var v:=k if k.length()>.1 else s
	return Vector3(v.x,0,v.y).limit_length(1.)
func aim(p:Vector3)->Vector3:
	if test:return fake_aim
	if pad:
		var s:=Vector2(Input.get_joy_axis(0,JOY_AXIS_RIGHT_X),Input.get_joy_axis(0,JOY_AXIS_RIGHT_Y));return Vector3(s.x,0,s.y).normalized() if s.length()>.35 else Vector3.ZERO
	var g:Vector3=G.stage.ground_at(G.stage.get_window().get_mouse_position()+Vector2(0,20*G.stage.zoom_f));var d:=g-p;d.y=0;return d.normalized() if d.length()>.15 else Vector3.ZERO
func held(a:String)->bool:return fake.get(a,false) if test else Input.is_action_pressed(a)
func hit(a:String)->bool:
	if test:var h:bool=fake_hit.get(a,false);fake_hit.erase(a);return h
	return Input.is_action_just_pressed(a)
