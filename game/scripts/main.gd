extends Node
func _ready()->void:
	var a:={}
	for s in OS.get_cmdline_user_args():
		var k:=s.trim_prefix("--").split("=",true,1);a[k[0]]=k[1] if k.size()>1 else "1"
	if a.has("parse"):
		for d in["res://scripts/","res://tools/"]:for n in DirAccess.get_files_at(d):if n.ends_with(".gd"):load(d+n)
		get_tree().quit();return
	if a.has("hair"):add_child(load("res://tools/hair.gd").new().setup(a));return
	if a.has("strip"):add_child(load("res://tools/strip.gd").new().setup(a));return
	if a.has("mobs"):add_child(load("res://tools/mstrip.gd").new().setup(a));return
	if a.has("shot"):add_child(load("res://tools/mapshot.gd").new().setup(a));return
	if a.has("reach"):add_child(load("res://tools/reach.gd").new().setup(a));return
	if a.has("view"):add_child(load("res://tools/view.gd").new().setup(a));return
	var g:=Game.new();g.args=a
	if a.has("test"):g.add_child(load("res://tools/play.gd").new().setup(a))
	add_child(g)
