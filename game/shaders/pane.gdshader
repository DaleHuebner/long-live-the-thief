shader_type spatial;
render_mode world_vertex_coords, unshaded, blend_add, cull_disabled, shadows_disabled, ambient_light_disabled, fog_disabled, depth_draw_never;
#include "world.gdshaderinc"
// the light that falls through a window onto the floor, with the shadow of its bars
uniform vec4 col : source_color=vec4(1.);
uniform float k=.3;
void fragment(){
	vec2 g=UV;float s=.05+.10*g.y;float a=smoothstep(0.,s,g.x)*(1.-smoothstep(1.-s,1.,g.x))*smoothstep(0.,.08,g.y)*(1.-smoothstep(.80,1.,g.y));
	float w=.025+.02*g.y;a*=.35+.65*smoothstep(w,w+s*.6,abs(g.x-.5))*smoothstep(w,w+s*.6,abs(g.y-.48));
	ALBEDO=col.rgb*a*(1.-.45*g.y)*k*(.96+.04*sin(time_s*.7));
}
