extends Node
## Sounds and music.
var pool:=[];var vs:={};var a:AudioStreamPlayer;var b:AudioStreamPlayer;var cur:="";var want:="";var vol_m:=.6;var vol_s:=.8;var fight:=false;var last:={};var clock:=0.
func _init()->void:
	for i in 14:var p:=AudioStreamPlayer.new();add_child(p);pool.append(p)
	a=AudioStreamPlayer.new();add_child(a);b=AudioStreamPlayer.new();add_child(b)
func volumes(m:float,s:float)->void:vol_m=m;vol_s=s
func snd(n:String)->AudioStream:
	if not vs.has(n):vs[n]=load("res://art/snd/%s.wav"%n) if ResourceLoader.exists("res://art/snd/%s.wav"%n) else null
	return vs[n]
func play(n:String,db:=0.,pitch:=1.)->void:
	if vol_s<=.01 or clock-last.get(n,-9.)<.035:return
	var s:=snd(n)
	if s==null:return
	if n in["quest","level"] and G.ui:G.ui.jingle=G.ui.t
	last[n]=clock
	for p in pool:if not p.playing:p.stream=s;p.volume_db=db-4.+linear_to_db(vol_s);p.pitch_scale=pitch*randf_range(.97,1.03);p.play();return
const VO:={"remy":1.35,"carol":1.45,"corvin":.95,"queen":1.2,"alden":.72,"himothy":.45,"button":.5,"nodd":1.1,"you":1.1}
func voice(who:String)->void:play("voice",-15.,VO.get(who,.85+.1*(absi(who.hash())%6)))
func song(map:String)->void:
	var n:=map
	if map!="title" and G.world:
		var ar:=int(G.world.j.area);var k:String=G.world.j.kind;ar=clampi(ar,1,6);n="inside" if k=="inside" else "deep%d"%ar if k=="dungeon" else "town%d"%ar if k=="town" else "wild%d"%ar
	fight=false;want=n
func boss(on:bool)->void:fight=on
## the rifle: four takes, never the same twice in a row, on players of its own, and the echo that rolls away after the last shot
var guns:=[];var gun_i:=0;var gun_l:=-1;var gun_t:=-1.;var gun_e:AudioStreamPlayer
func gun(pitch:=1.)->void:
	if guns.is_empty():
		for i in 5:var p:=AudioStreamPlayer.new();add_child(p);guns.append(p)
		gun_e=guns.pop_back()
	var k:=randi()%4;if k==gun_l:k=(k+1+randi()%3)%4
	gun_l=k;gun_t=clock;gun_e.stop()
	if vol_s<=.01:return
	var p:AudioStreamPlayer=guns[gun_i];gun_i=(gun_i+1)%4;p.stream=snd("gun_%d"%k);p.volume_db=-10.+linear_to_db(vol_s);p.pitch_scale=pitch*randf_range(.97,1.03);p.play()
var hush:=-1.      ## until then the music holds its breath
var over:=""       ## a song for a scene
func scene(n:String)->void:over=n
func stream(n:String)->AudioStream:
	if not vs.has("m_"+n):
		var s=load("res://art/music/%s.ogg"%n) if ResourceLoader.exists("res://art/music/%s.ogg"%n) else null
		if s:s.loop=n.begins_with("boss") or n=="last"
		vs["m_"+n]=s
	return vs["m_"+n]
## a land has two songs, and between two songs it is quiet for a while
var gap:=0.;var turn:={}
func next_(w:String)->String:
	if not w.begins_with("wild"):return w
	turn[w]=1-int(turn.get(w,1));return w+("b" if turn[w]==1 else "")
func tick(dt:float)->void:
	if gun_t>=0. and clock-gun_t>.15:
		gun_t=-1.
		if vol_s>.01:gun_e.stream=snd("gun_tail");gun_e.volume_db=-10.+linear_to_db(vol_s);gun_e.play()
	clock+=dt;var w:=over if over!="" else ("boss%d"%clampi(int(G.world.j.area) if G.world else 1,1,6) if fight else want)
	if w!=cur:
		cur=w;gap=0.;var s:=stream(next_(w));if s!=a.stream or s==null:
			var t:=a;a=b;b=t;a.stream=s;a.volume_db=-60.
			if s:a.play()
	var g:=linear_to_db(maxf(vol_m,.001))-9.-(26. if clock<hush else 0.)
	a.volume_db=move_toward(a.volume_db,g,dt*(45. if a.volume_db<g else 70. if clock<hush else 9999.));b.volume_db=move_toward(b.volume_db,-70.,dt*38.)
	if b.playing and b.volume_db<-55.:b.stop()
	if a.stream and not a.playing and a.stream is AudioStreamOggVorbis and not a.stream.loop and cur!="":
		if gap<=0.:gap=randf_range(7.,14.) if cur!="title" else 3.
		gap-=dt
		if gap<=0.:
			var s2:=stream(next_(cur));if s2:a.stream=s2;a.play()
