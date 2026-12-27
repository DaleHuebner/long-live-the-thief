extends Node
# pictures of places: --shot="map,x,z;map,spot" --out=/tmp/m --w=1920 --h=1080
var a:={};var L:=[];var st:Stage;var w:World;var h:HeroRig;var i:=0;var f:=0
func setup(x:Dictionary)->Node:a=x;return self
func _ready()->void:
	get_window().size=Vector2i(int(a.get("w","1920")),int(a.get("h","1080")));st=Stage.new();add_child(st)
	for q in a.shot.split(";"):L.append(q.split(","))
	next()
func next()->void:
	if i>=L.size():get_tree().quit();return
	if w:w.queue_free();h.queue_free()
	var t0:=Time.get_ticks_msec();w=World.new().setup(L[i][0],st);st.vp.add_child(w);print(L[i][0]," loaded in ",Time.get_ticks_msec()-t0," ms, objects ",w.get_child_count())
	var p:Vector3=w.spot(L[i][1]) if L[i].size()==2 else Vector3(float(L[i][1]),0,float(L[i][2]))
	h=HeroRig.new();st.vp.add_child(h);h.dress({"cls":"melee","skin":"fair","hair":"brown","style":"short","eyes":"blue","beard":"none","cloth":"red","gear":{},"cape":0,"weapon":"sword","wtier":1});h.position=w.slide(p,Vector2(.01,0),.35);h.yaw=.5;st.focus=h.position;f=0
func _process(dt:float)->void:
	st.place(dt);if h:h.tick(dt);RenderingServer.global_shader_parameter_set("hero_pos",h.position)
	f+=1
	if f==6:await RenderingServer.frame_post_draw;get_viewport().get_texture().get_image().save_png("%s%d.png"%[a.get("out","/tmp/m"),i]);i+=1;next()
