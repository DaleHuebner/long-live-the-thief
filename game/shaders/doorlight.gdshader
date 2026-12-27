shader_type spatial;
render_mode unshaded, blend_add, cull_disabled, shadows_disabled, ambient_light_disabled, fog_disabled, depth_draw_never;
#include "world.gdshaderinc"
// the light that falls out of an open boss door onto the ground. UV.y runs away from the door
uniform vec4 col : source_color=vec4(1.);
uniform float k=.3;
void fragment(){
	float s=.10+.22*UV.y;float a=smoothstep(0.,s,UV.x)*(1.-smoothstep(1.-s,1.,UV.x))*(1.-smoothstep(.15,1.,UV.y));
	a*=.80+.12*sin(UV.x*21.+time_s*.9)+.08*sin(UV.x*37.-time_s*1.3);
	ALBEDO=col.rgb*a*k;
}
