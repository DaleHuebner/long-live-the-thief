shader_type spatial;
render_mode world_vertex_coords, unshaded, blend_add, cull_disabled, shadows_disabled, ambient_light_disabled, fog_disabled, depth_draw_never;
#include "world.gdshaderinc"
// a small star of light that blinks now and then on things you can gather
uniform float at=0.;uniform vec4 col : source_color=vec4(1.);
varying float k;
void vertex(){
	vec3 o=MODEL_MATRIX[3].xyz;float t=fract(time_s*.36+at);k=smoothstep(0.,.10,t)*(1.-smoothstep(.10,.30,t));vec2 p=(UV-.5)*vec2(1.,-1.)*(.55+.45*k);
	vec3 r=INV_VIEW_MATRIX[0].xyz;vec3 u=INV_VIEW_MATRIX[1].xyz;VERTEX=o+vec3(o.x,0.,o.z)*vec3(0.,1.,0.)+(r*p.x+u*p.y)*1.05+INV_VIEW_MATRIX[2].xyz*1.4;
}
void fragment(){
	vec2 p=abs(UV-.5)*2.;float d=length(p);float s=max(0.,1.-d);float ray=max(smoothstep(.10*s+.01,0.,p.x),smoothstep(.10*s+.01,0.,p.y))*s;float a=(ray+pow(s,5.)*1.2)*k;if(a<.01)discard;
	ALBEDO=mix(col.rgb,vec3(1.),clamp(a*1.2,0.,1.))*a;
}
