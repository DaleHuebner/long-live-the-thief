shader_type spatial;
render_mode world_vertex_coords, unshaded, cull_disabled, shadows_disabled, ambient_light_disabled, fog_disabled;
#include "world.gdshaderinc"
varying vec4 c;
void vertex(){c=COLOR;}
void fragment(){vec2 g=abs(UV-.5);ALPHA=1.;if(soft>.5)ALPHA=smoothstep(.50,.30,length(g));else if(g.x*g.y>.022)discard;ALBEDO=c.rgb;}
