class_name Gatherable extends Node3D
## A tree or a rock you can get materials from. Back after 3 minutes.
var fl:Dictionary;var full_:String;var cut:String;var key:String;var tree:bool;var tag:="w1";var mi:MeshInstance3D;var hits:=0;var need:=3;var sh:=0.;var ar:=1;var here:=true;var t:=0.;var cov:={}
func setup(f:Dictionary,a:String,b:String,p:Vector3,k:String,tr:bool,area:int)->void:fl=f;full_=a;cut=b;key=k;tree=tr;ar=area;position=p;here=not away();show_()
func away()->bool:return G.S.cut.has(key) and G.now_real()-float(G.S.cut[key])<180.
func show_()->void:
	if mi:mi.queue_free()
	if not cov.is_empty():G.world.cover_drop(cov)
	cov=G.world.cover_add(fl.s[full_ if here else cut],position.x,position.z,false)
	mi=MeshInstance3D.new();var A:=[[],[],[],[],[]];World.add_sprite(A,fl.s[full_ if here else cut],0.,0.,false,1. if tree and here else 0.);mi.mesh=World.sprite_mesh(A);var m:=ShaderMaterial.new();m.shader=load("res://shaders/sprite.gdshader");m.set_shader_parameter("tex",fl.tex);mi.material_override=m;mi.cast_shadow=GeometryInstance3D.SHADOW_CASTING_SETTING_OFF;mi.extra_cull_margin=6.;add_child(mi)
	if here:
		for i in 1:var g=G.world.glow(position.x,position.z,1.5 if tree else 1.9,Color("ffe9a0"),.03,.24);g.reparent(self);g.position=Vector3(0,.03,0)
		for i in 1 if tree else 2:_glint(Vector3(.28,.62,.2) if tree else [Vector3(-.35,.75,.3),Vector3(.45,.45,.4)][i],randf())
	else:for c in get_children():if c!=mi:c.queue_free()
const SHINE:=["ffe9a0","ffd27a","cfe8ff","9fe8ff","dca8ff","a8fff0","fff2b0"]
func _glint(p:Vector3,at:float)->void:   ## a little star now and then: this one can be gathered
	var q:=MeshInstance3D.new();var m:=ShaderMaterial.new();m.shader=load("res://shaders/glint.gdshader");m.set_shader_parameter("at",at);m.set_shader_parameter("col",Color(SHINE[ar] if not tree else "ffe9a0"));q.mesh=QuadMesh.new();q.material_override=m;q.position=p;q.cast_shadow=GeometryInstance3D.SHADOW_CASTING_SETTING_OFF;add_child(q)
## a weapon only shakes it. It takes the hatchet or the pickaxe
func bump()->void:
	if here:sh=.18;G.fx.spark(position+Vector3(0,1.,.3),4,Color("e8c890") if tree else Color("ffe0b0"),1.8)
func hit()->void:
	if not here:return
	if hits==0:need=1+absi(hash(key+str(G.S.cut.get(key,0))))%4   # one to four swings, the same for this rock until it has grown back
	hits+=1;sh=.25;G.audio.play("chop" if tree else "chip",-4.,randf_range(.9,1.1));var q:=G.player.position.lerp(position,.6)+Vector3(0,.85 if tree else .7,.1);G.fx.spark(q,10,Color("e8c890") if tree else Color("ffe0b0"),2.8)
	if not tree:G.fx.spark(q,5,Color("a8a0a0"),2.)
	if hits>=need:
		var n:=need*2+(1 if G.has_perk("fingers") else 0);hits=0;here=false;G.S.cut[key]=G.now_real();G.give(tag,n,position+Vector3(0,.5,0));G.stat("gathered",n);G.fx.spark(q,8+n*4,Color("e8c890") if tree else Color("ffe0b0"),2.6+n*.3);G.stat("cut_tree" if tree else "cut_rock");G.audio.play("find",-6.);G.quest.event("gather",tag);show_();t=0.
func _process(dt:float)->void:
	if sh>0.:sh-=dt;mi.position.x=roundf(sin(sh*60.)*2.)*Stage.PX if sh>0. else 0.
	if not here:
		t+=dt
		if t>1.:
			t=0.
			if not away() and G.player.position.distance_to(position)>1.6:here=true;show_();G.fx.rise(position,12,Color("ffe9a0"),.6,1.2)
