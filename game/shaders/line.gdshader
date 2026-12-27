shader_type spatial;
render_mode world_vertex_coords, unshaded, cull_front, shadows_disabled, ambient_light_disabled, fog_disabled;
#include "world.gdshaderinc"
uniform sampler2D pal : source_color, filter_nearest, repeat_disable;
uniform sampler2D prop : filter_nearest, repeat_disable;
uniform float flash=0.;
uniform float gone=0.;
uniform float ghost=0.;
uniform float see=0.;
varying float bz;
uniform vec4 line_col : source_color=vec4(0.);
uniform float thick=1.;
uniform float back=.034;
varying float mid;varying vec3 wpos;varying float nol;varying vec3 rest;varying float oy;
void vertex(){
	mid=UV.x;wpos=VERTEX;rest=CUSTOM0.xyz;oy=MODEL_MATRIX[3].y;bz=MODEL_MATRIX[3].z;
	float w=1./float(textureSize(pal,0).x);float fl=floor(textureLod(prop,vec2(mid*w,7.5/9.),0.).r*255./16.+.01);nol=fl>=4.?1.:0.;
	vec3 vn=(VIEW_MATRIX*vec4(NORMAL,0.)).xyz;vec3 vp=(VIEW_MATRIX*vec4(VERTEX,1.)).xyz;
	vec2 d=vn.xy/max(length(vn),1e-5);float l=length(d);d=l>1e-4?d/l*min(1.,l*3.):vec2(0.);
	vp.xy+=d*px_m*(thick>.99&&soft>.5?.70*thick:thick)*1.02;vp.z-=back;
	if(nol>.5)vp.z-=1000.;
	POSITION=PROJECTION_MATRIX*vec4(vp,1.);
}
void fragment(){
	if(see>.5&&hide_k>.02&&bz>hero_pos.z+.35){float up=(wpos.y*.809-wpos.z*.5878)-(hero_pos.y*.809-hero_pos.z*.5878)-.75;float q=length(vec2(wpos.x-hero_pos.x,up*.8));if(hole(q,FRAGCOORD.xy))discard;}
	if(nol>.5)discard;
	if(gone>0.){if(soft>.5){if(melt(rest,wpos.y-oy)<gone*1.08)discard;}else{vec2 c=floor(FRAGCOORD.xy);if(hash2(c+floor(wpos.xy*3.))<gone)discard;}}
	float w=1./float(textureSize(pal,0).x);
	vec3 c=texture(pal,vec2(mid*w,8.5/9.)).rgb*mix(vec3(1.),sun_tint.rgb,.7);
	c=mix(c,line_col.rgb,line_col.a);c=mix(c,vec3(.46,.60,.84),ghost*.8);
	ALBEDO=mix(c,fog_col.rgb,fogf(wpos));
}
