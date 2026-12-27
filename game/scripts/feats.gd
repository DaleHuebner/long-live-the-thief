extends RefCounted
## Achievements. They belong to the player, not to one story, so they stay when a story is erased. The ids are for Steam later: never change them
const F:="user://feats.json"
var got:={};var show_:=[];var t:=0.;var first:=true
## id, name, what to do, kind (town, mini, boss, end, more), area
const L:=[
["town1","Local Hero","Win Starbrook as an ally.","town",1],["m1a","Thorn in My Side","Beat Old Briarback.","mini",1],["m1b","This'll Do","Beat the Thistle Queen.","mini",1],["b1","The Buck Stops Here","Beat the Hollow Stag.","boss",1],
["town2","Saved by the Bell","Win Bellridge as an ally.","town",2],["m2a","Rock Bottom","Beat Cragjaw.","mini",2],["m2b","Mist Opportunity","Beat the Mist Widow.","mini",2],["b2","Mane Event","Beat Gravelmane, the Ridge King.","boss",2],
["town3","Hanging by a Thread","Win Threadwell as an ally.","town",3],["m3a","Loom Service","Beat the Loom Mother.","mini",3],["m3b","Heavy Metal","Beat the Tungsten Warden.","mini",3],["b3","Grounded","Beat Skyrend, the Great Wyvern.","boss",3],
["town4","Not So Dim","Win Dimwick as an ally.","town",4],["m4a","Null and Void","Beat Captain Nullblade.","mini",4],["m4b","Beyond the Pale","Beat the Pale Hunter.","mini",4],["b4","Throne Away","Beat Alden, the Void Regent.","boss",4],
["town5","Happily Ever Afterglow","Win Afterglow as an ally.","town",5],["m5a","Get to the Point","Beat Sunspear.","mini",5],["m5b","You're Fired","Beat the Emberweaver.","mini",5],["b5","Sunset","Beat Solmarch, the Aether Giant.","boss",5],
["town6","Worth a Shot","Win Longshot as an ally.","town",6],["m6a","Indigestion","Beat the Star Eater.","mini",6],["m6b","Timber!","Beat the Fallen Titan.","mini",6],["b6","Good Night, Himothy","Beat Himothy, the Last Star.","boss",6],
["end_keep","Finders Keepers","Finish the story and keep the light.","end",0],["end_give","Give and Let Live","Finish the story and give the light away.","end",0],
["set","Dressed for It","Wear a full set of one class.","more",0],["temper","Some Like It Hot","Temper one piece five times.","more",0],["house","Home Improvement","Build all six parts of your house.","more",0],["starless","Lights Out","Beat all six bosses of the starless night.","more",0]]
func _init()->void:
	if FileAccess.file_exists(F):var d=JSON.parse_string(FileAccess.get_file_as_string(F));if d is Dictionary:got=d
func done(id:String)->bool:
	var S:Dictionary=G.S
	if id.begins_with("town"):return S.towns.has(id.substr(4))
	match id:
		"end_keep":return S.beaten.has("b6") and str(S.flags.get("ending","give"))=="keep"
		"end_give":return S.beaten.has("b6") and str(S.flags.get("ending","give"))=="give"
		"set":return G.full_set()!=""
		"temper":return (S.inv+S.weapons+S.wear.values()).any(func(i):return i is Dictionary and int(i.get("tm",0))>=5)
		"house":return S.house.size()>=6
		"starless":return S.sl_beaten.size()>=6
	return S.beaten.has(id)
func tick(dt:float)->void:   ## once a second. Dev mode earns nothing
	t-=dt
	if t>0. or G.dev() or G.S.is_empty():return
	t=1.;var N:=[]
	for f in L:if not got.has(f[0]) and done(f[0]):got[f[0]]=int(Time.get_unix_time_from_system());N.append(f)
	if N.is_empty():first=false;return
	var o:=FileAccess.open(F,FileAccess.WRITE);if o:o.store_string(JSON.stringify(got))
	if first and N.size()>2:show_.append([["","%d achievements"%N.size(),"For what your story has done so far.","end",0],0.])   # an older story comes in with all it has done
	else:for f in N:show_.append([f,0.])
	first=false
const AREA:=["8a6a3a","3f8a4a","7f8f9a","3a6ab0","7a4ac0","d09a2a","4a4ac8"]
func medal(p:Vector2,r:float,f:Array,on:bool)->void:
	var u=G.ui;var C:Control=u.C;var c:=Color(AREA[f[4]]) if on else Color("3a3034");var ring:=Color("ffd76a") if on else Color("5a4c44");var i:=Color("fff4dc") if on else Color("756860")
	C.draw_circle(p+Vector2(0,1.5),r+1.5,Color(.03,.02,.05,.7));C.draw_circle(p,r,ring);C.draw_circle(p,r*.78,c.darkened(.35));C.draw_circle(p-Vector2(0,r*.06),r*.68,c)
	var k:=r/13.
	match f[3]:
		"town":C.draw_colored_polygon(PackedVector2Array([p+Vector2(-7,0)*k,p+Vector2(0,-7)*k,p+Vector2(7,0)*k]),i);C.draw_rect(Rect2(p+Vector2(-5,0)*k,Vector2(10,6)*k),i);C.draw_rect(Rect2(p+Vector2(-1.6,2)*k,Vector2(3.2,4)*k),c.darkened(.4))
		"mini","boss":   # crossed blades, and a crown for the six bosses
			for s in[-1.,1.]:C.draw_line(p+Vector2(-5.5*s,6)*k,p+Vector2(5.5*s,-4 if f[3]=="boss" else -6)*k,i,2.2*k,true);C.draw_line(p+Vector2(-6.2*s,2.2)*k,p+Vector2(-2.2*s,6)*k,i,1.6*k,true)
			if f[3]=="boss":C.draw_colored_polygon(PackedVector2Array([p+Vector2(-5,-4)*k,p+Vector2(-5.6,-9)*k,p+Vector2(-2.6,-6.6)*k,p+Vector2(0,-10)*k,p+Vector2(2.6,-6.6)*k,p+Vector2(5.6,-9)*k,p+Vector2(5,-4)*k]),ring if on else i)
		_:
			var q:=PackedVector2Array();for n in 10:q.append(p+Vector2.from_angle(-PI*.5+PI*n/5.)*(8. if n%2==0 else 3.4)*k)
			C.draw_colored_polygon(q,i)
func draw(dt:float)->void:   ## the sign that slides in at the top. It waits until nobody talks
	var u=G.ui
	if show_.is_empty() or u.screen!="" or not u.talk.is_empty() or u.scene_bars>.05 or u.fade_>.3:return
	var q:Array=show_[0]
	if q[1]==0.:
		if u.t-u.jingle<3.:return   # the jingle of the quest first
		if show_.size()>1:   # several at once share one sign and one sound
			var A:=[];for s in show_:A.append(s[0])
			show_.clear();q=[["","%d achievements"%A.size(),", ".join(A.slice(0,3).map(func(f):return f[1]))+(", and %d more"%(A.size()-3) if A.size()>3 else ""),A[0][3],A[0][4]],0.];show_.append(q)
		G.audio.play("feat",-9.)
	q[1]+=dt;if q[1]>4.6:show_.pop_front();return
	var f:Array=q[0];var a:=clampf(minf(q[1]*4.,(4.6-q[1])*3.),0.,1.);var w:=clampf(maxf(u.width(f[1],19),u.width(f[2],14))+74.,250.,640.);var y:=lerpf(-60.,16. if u.bossb==null else 66.,1.-pow(1.-a,3.));var r:=Rect2(u.sz.x*.5-w*.5,y,w,50)
	u.C.draw_rect(r,Color(.07,.05,.08,.94));u.C.draw_rect(r,Color("ffd76a"),false,1.5);medal(r.position+Vector2(28,25),17.,f,true);u.txt(r.position+Vector2(56,7),f[1],19,Color("ffd76a"));u.txt(r.position+Vector2(56,29),f[2],14,Color("fff4dc"))
func page(r:Rect2)->void:
	var u=G.ui;var w:=(r.size.x-40.)/6.;var pick:=[]
	for i in L.size():
		var f:Array=L[i];var col:=i/4 if i<24 else i-24;var row:=i%4 if i<24 else 4;var q:=Rect2(r.position.x+20+col*w,r.position.y+68+row*62+(8 if row==4 else 0),w-6,57);var on:=got.has(f[0])
		u.inset(q,Color(.10,.07,.06,.9) if on else Color(.06,.045,.06,.85),Color("c89040") if on else Color("4a3a34"));if u.btn(q,"",func():pass,{"bare":true,"start":i==0}):pick=f
		medal(q.position+Vector2(20,28),13.,f,on);var h:float=u.pheight(f[1],q.size.x-44,14);u.para(q.position+Vector2(40,28.5-h*.5),f[1],q.size.x-44,14,Color("fff4dc") if on else Color("9a8c7c"))
	for a in range(1,7):u.txt(Vector2(r.position.x+22+(a-1)*w,r.position.y+48),DB.AREAS[a],15,Color("ffd76a"))
	var y:=r.end.y-33.
	if pick.is_empty():u.txt(Vector2(r.position.x+22,y),"%d of %d. They stay yours in every story."%[L.filter(func(f):return got.has(f[0])).size(),L.size()],15,Color("c8b89c"))
	else:u.txt(Vector2(r.position.x+22,y),"One of the two endings." if pick[3]=="end" and not got.has(pick[0]) else pick[2],16,Color("fff4dc") if got.has(pick[0]) else Color("c8b89c"))
