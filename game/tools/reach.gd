extends Node
# checks that every named place and exit can be walked to: --reach[=map,map]
var a:={}
func setup(x:Dictionary)->Node:a=x;return self
func _ready()->void:
	var st:=Stage.new();add_child(st);var L:=[]
	for n in DirAccess.get_files_at("res://data/maps"):if n.ends_with(".json"):L.append(n.trim_suffix(".json"))
	if a.reach!="1":L=Array(a.reach.split(","))
	for m in L:
		var w=World.new().setup(m,st);st.vp.add_child(w)
		for g in w.j.gather:w.solid_box(g[1],g[2],.45 if g[0]=="tree" else 1.05,-1.)
		for n in w.j.npcs:var p=w.slide(Vector3(n[1],0,n[2]),Vector2(.01,0),.3);w.solid_box(p.x,p.z,.34,-1.)
		var bad:=[]
		for step in[1.,.5]:
			var fl:={};var s0:Vector3=w.spot("start") if w.spots.has("start") else w.spot("in") if w.spots.has("in") else w.spot("plaza") if w.spots.has("plaza") else w.spot("A");s0=w.slide(s0,Vector2(.01,0),.45);var q:=[Vector2i(roundi(s0.x/step),roundi(s0.z/step))];fl[q[0]]=1;var i:=0
			while i<q.size():
				var c:Vector2i=q[i];i+=1
				for o in[Vector2i(1,0),Vector2i(-1,0),Vector2i(0,1),Vector2i(0,-1)]:
					var n:Vector2i=c+o
					if not fl.has(n) and w.clear(n.x*step,n.y*step)>.42:fl[n]=1;q.append(n)
			var chk:=func(nm:String,x:float,z:float,far:float):
				var ok:=false
				for k in q:if absf(k.x*step-x)<far and absf(k.y*step-z)<far:ok=true;break
				if not ok:bad.append("%s(%.1f)"%[nm,step])
			for n in w.spots:chk.call(n,w.spots[n][0],w.spots[n][1],2.2)
			for e in w.j.exits:if not e.has("spawn") or true:chk.call("exit "+e.to,e.x-e.dx*.6,e.z-e.dz*.6,.9)
		if bad.size()>0:print(m,": ",bad)
		w.queue_free()
	print("checked ",L.size());get_tree().quit()
