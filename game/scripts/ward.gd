class_name Ward extends Node3D
## Something you must protect: a door, a cart, a person.
var hp:=1000.;var maxhp:=1000.;var rad:=1.;var vel:=Vector3.ZERO;var node:Node3D;var bar:=true;var on_hit:=Callable()
func alive()->bool:return hp>0.
func can_be_seen()->bool:return true
func take(i:Dictionary,_from:Vector3)->String:
	if hp<=0. or i.is_empty() or i.get("none",false):return ""
	var v:float=float(i.d)*float(i.get("m",1.))*.5 if float(i.get("p",0.))<=0. else maxhp*.05;hp-=v;G.ui.num(self,"-%d"%int(v),Color("ffb070"));G.audio.play("hit",-8.);G.fx.spark(position+Vector3(0,1,0),6,Color("ffd090"))
	if on_hit.is_valid():on_hit.call()
	return "hit"
func pull(_a,_b,_c)->void:pass
func tick(_dt:float)->void:if is_instance_valid(node):position=Vector3(node.position.x,0,node.position.z)
