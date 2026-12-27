shader_type spatial;
render_mode unshaded, cull_disabled, shadows_disabled, ambient_light_disabled, fog_disabled, depth_draw_never;
#include "world.gdshaderinc"
// an open door of light. In the middle you see the place it leads to
uniform vec4 col : source_color=vec4(1.);
uniform sampler2D pic : source_color, filter_linear_mipmap;
uniform float has=0.;
void fragment(){
	vec2 q=(UV-.5)*2.;float a=atan(q.y,q.x);float r=length(q)*(1.+.035*sin(a*5.+time_s*2.)+.025*sin(a*8.-time_s*3.1));
	if(r>1.)discard;
	float sw=.5+.5*sin(a*3.+r*9.-time_s*2.6);float in_=1.-smoothstep(.50,.74,r);
	vec2 u=vec2(.5)+q*.21+vec2(sin(time_s*.7+q.y*4.),cos(time_s*.6+q.x*4.))*.004;
	vec3 deep=mix(col.rgb*.16,col.rgb*.55,sw*r);vec3 c=mix(deep,mix(deep,texture(pic,u).rgb*1.08+col.rgb*.07,has),in_);
	float rim=smoothstep(.70,.86,r)*(1.-smoothstep(.93,1.,r));c=mix(c,mix(col.rgb,vec3(1.),.45+.35*sw),rim*.92);
	ALBEDO=c;ALPHA=(1.-smoothstep(.93,1.,r))*mix(.96,.86,rim);
}
