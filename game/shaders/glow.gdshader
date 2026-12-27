shader_type spatial;
render_mode world_vertex_coords, unshaded, blend_add, cull_disabled, shadows_disabled, ambient_light_disabled, fog_disabled, depth_draw_never;
#include "world.gdshaderinc"
uniform float k=.5;
uniform vec4 col : source_color=vec4(1.,.85,.5,1.);
varying vec3 wpos;
void vertex(){wpos=VERTEX;}
void fragment(){
	float d=length(UV-.5)*2.;float v=clamp(1.-d,0.,1.);v*=v;v*=.93+.07*sin(time_s*7.+wpos.x*3.)*sin(time_s*4.3+wpos.z);
	v=steps(v,7.,bayer(FRAGCOORD.xy)*.95);
	ALBEDO=col.rgb*COLOR.rgb*v*k;
}
