class_name Wisp
## Candle wisps: the ones that need help burn blue, the ones that shoot at you burn red. Nothing else tells them apart, so everything about them has that color.
const BLUE:=Color("4db4ff");const RED:=Color("ff3b30")
const PAL:={true:{"g_sap":["4db4ff"],"g_sap2":["e2f7ff"],"bone":["2b3c62","4a6a9c","74a0cf","a2cbea","cbe8f8","ebf9ff","ffffff"],"sap":["1d3a70","2a62a8","4db4ff","8fd6ff","c8efff"]},
	false:{"g_sap":["ff3b30"],"g_sap2":["ffd9a8"],"bone":["3a1420","6b1f2a","a03234","cf5145","e87f68","f7b29a","ffe0cc"],"sap":["4a0f1c","8c1a22","ff3b30","ff7a5c","ffc09a"],"bark":["1e1014","2e181c","402226","543034","6a4040"],"barkD":["170c10","241216","321a1e","42262a","543436"]}}
## the light around it and under it. It goes out together with the wisp
static func light(r:Rig,friend:bool)->void:
	for flat in[false,true]:
		var mi:=MeshInstance3D.new();var m:=ShaderMaterial.new();m.shader=load("res://shaders/halo.gdshader");m.set_shader_parameter("col",BLUE if friend else RED);m.set_shader_parameter("flat_",1. if flat else 0.);m.set_shader_parameter("k",.5 if flat else 1.)
		if flat:var p:=PlaneMesh.new();p.size=Vector2(118,118);mi.mesh=p;mi.position=Vector3(0,1.6,0)
		else:var q:=QuadMesh.new();q.size=Vector2(78,78);mi.mesh=q
		mi.material_override=m;mi.cast_shadow=GeometryInstance3D.SHADOW_CASTING_SETTING_OFF;mi.extra_cull_margin=2.;r.mats.append(m)
		if flat:r.add_child(mi)
		else:
			var b:=BoneAttachment3D.new();b.bone_name="flame";r.sk.add_child(b);b.bone_idx=r.sk.find_bone("flame");mi.position=Vector3(0,7,0);b.add_child(mi)
