class_name Spar extends RefCounted
## A fight between people of the story. Two stand face to face: one steps in and swings, the other blocks,
## staggers back or shoves. Then both catch their breath. Every sound belongs to a blow you can see.
var q:Quest;var on:Array;var r:=0;var n_:=0
func _init(quest:Quest,on_:Array)->void:q=quest;on=on_;r=q.run
func ok(a:Npc)->bool:return on[0] and r==q.run and is_instance_valid(a)
func snd(n:String,at:Vector3,db:=-7.,pitch:=1.)->void:   ## quieter the further away you are
	var d:=at.distance_to(G.player.position)
	if d<26.:G.audio.play(n,db-maxf(0.,d-4.)*1.05,pitch)
func _to(n:Npc,v:Vector3)->void:   ## a step this frame, and never off the ground
	var p:=n.position+v*.12
	if G.world.raw(p.x,p.z)<-.5:n.shift=v
func _face(a:Npc,b:Npc)->Vector3:
	var d:=b.position-a.position;d.y=0;d=d.normalized() if d.length()>.01 else Vector3(1,0,0);a.yaw=atan2(d.x,d.z);b.yaw=atan2(-d.x,-d.z);return d
func pair(a:Npc,b:Npc,mid:Vector3,first:=0.)->void:
	for n in[a,b]:n.face_you=false
	var gap:=1.9;var t:=first;var side:=1.;var who:=randi()%2
	while ok(a) and ok(b):
		while t>0. and ok(a) and ok(b):   # eye each other, a slow step to the side
			t-=q.dt();var d:=_face(a,b);var s:=Vector3(-d.z,0,d.x)*side*.42;var e:=a.position.distance_to(b.position)-gap;var c:=(mid-(a.position+b.position)*.5)*.5;c.y=0
			_to(a,s+d*clampf(e*2.4,-1.6,1.6)+c);_to(b,-s-d*clampf(e*2.4,-1.6,1.6)+c);await q.f()
		if not (ok(a) and ok(b)):return
		var X:=a if who==0 else b;var Y:=b if who==0 else a;var k:=randf();var blows:=2 if k<.22 else 1
		for i in blows:
			X.rig.strike("melee" if i==0 else "slam",.36,.11,.42 if i==blows-1 else .16)
			if k<.74:Y.rig.strike("guard" if Y.slug.contains("knight") else "cast",.46,.22,.34)   # a shield, or the staff held up
			t=.40
			while t>0. and ok(X) and ok(Y):   # step in while the arm goes back
				t-=q.dt();var d:=_face(X,Y);if t<.30 and X.position.distance_to(Y.position)>1.42:_to(X,d*2.7)
				await q.f()
			if not (ok(X) and ok(Y)):return
			var d:=_face(X,Y);var hit:=X.position.lerp(Y.position,.55)+Vector3(0,1.25,.55);n_=(n_+1+randi()%3)%4;snd("clash%d"%(n_+1),hit,-7. if i==0 else -5.,randf_range(.92,1.06));G.fx.spark(hit,14,Color("ffd27a"),4.,.45,-d*.8,3.2);G.fx.spark(hit,5,Color.WHITE,1.2,.16,Vector3.ZERO,7.,0.)
			if k<.52:await _back(Y,d,.9,.14)
			elif k<.74:   # blocked, and shoved right back
				await _back(Y,d,.5,.12);if not (ok(X) and ok(Y)):return
				Y.rig.strike("charge",.14,.12,.4);await q.wait(.17)
				if ok(X) and ok(Y):snd("thud2",hit,-8.);X.rig.hurt(-d,1.3);G.fx.puff(X.position,5,Color("b8a8b0"));await _back(X,-d,3.4,.32)
			else:Y.rig.hurt(d,1.5);G.fx.puff(Y.position,4,Color("b8a8b0"));await _back(Y,d,3.,.34)
			if i<blows-1:await q.wait(.16)
		if randf()<.72:who=1-who
		side=1. if randf()<.5 else -1.;t=randf_range(.75,1.5)
func _back(n:Npc,d:Vector3,v:float,s:float)->void:
	var t:=s
	while t>0. and ok(n):t-=q.dt();_to(n,d*v*(.35+t/s));await q.f()
func fan(n:Npc,at:Vector3)->void:   ## one who watches, and has a lot to say about it
	n.face_you=false;var t:=.8
	while ok(n):
		t-=q.dt();var d:=at-n.position;n.yaw=atan2(d.x,d.z);n.talk=.35+.35*sin(G.now*5.)
		if t<=0.:t=randf_range(2.4,4.2);n.rig.strike("roar" if randf()<.5 else "slam",.3,.12,.5)
		await q.f()
	if is_instance_valid(n):n.talk=0.
