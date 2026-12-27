shader_type spatial;
render_mode world_vertex_coords, unshaded, blend_mix, cull_front, depth_draw_always, shadows_disabled, ambient_light_disabled, fog_disabled;
#include "world.gdshaderinc"
// soft light around a weapon: three skins, each a little wider than the last, that shine through behind it
uniform vec4 col : source_color=vec4(1.);
uniform vec4 col2 : source_color=vec4(1.);
uniform float k=0.;      // how strong
uniform float wide=.05;  // meters
uniform float boss=0.;   // the weapons of the bosses: two colors that climb along them like slow fire
varying vec3 rest;
void vertex(){
	rest=CUSTOM0.xyz;float w=wide*(1.+.15*sin(time_s*3.+rest.y*.12));
	if(boss>.5)w*=.45+1.25*grain3(rest*.20+vec3(0.,-time_s*2.2,time_s*.6));
	vec3 vn=(VIEW_MATRIX*vec4(NORMAL,0.)).xyz;vec3 vp=(VIEW_MATRIX*vec4(VERTEX,1.)).xyz;
	vec2 d=vn.xy/max(length(vn),1e-5);float l=length(d);d=l>1e-4?d/l*min(1.,l*3.):vec2(0.);
	vp.xy+=d*w;vp.z-=.05;POSITION=PROJECTION_MATRIX*vec4(vp,1.);
}
void fragment(){
	vec3 c=col.rgb;float a=k;
	if(boss>.5){float n=grain3(rest*.20+vec3(0.,-time_s*1.6,0.));c=mix(col.rgb,col2.rgb,smoothstep(.35,.70,n));a*=.7+.6*n;}
	ALBEDO=mix(c,vec3(1.),.12);ALPHA=clamp(a,0.,.85);
}
