shader_type spatial;
render_mode unshaded, blend_premul_alpha, cull_disabled, depth_test_disabled, depth_draw_never, shadows_disabled, ambient_light_disabled, fog_disabled;
// light that spills out of whatever shines
uniform sampler2D scr : hint_screen_texture, filter_linear_mipmap, repeat_disable;
uniform float bloom=.50;uniform float thr=.93;uniform float vig=.17;
void vertex(){POSITION=vec4(VERTEX.xy*2.,0.,1.);}
vec3 hot(vec2 u,float l){vec3 c=textureLod(scr,u,l).rgb;float m=dot(c,vec3(.30,.59,.11));return c*smoothstep(thr,thr+.12,m);}
void fragment(){
	vec2 u=SCREEN_UV;vec2 p=2./VIEWPORT_SIZE;
	vec3 b=vec3(0.);for(int i=0;i<12;i++){float t=float(i)*2.399;vec2 o=vec2(cos(t),sin(t))*p;b+=hot(u+o*5.,3.)*.5+hot(u+o*(7.+float(i)),4.)*.35+hot(u+o*(12.+2.6*float(i)),5.)*.34+hot(u+o*(30.+5.*float(i)),6.)*.30;}
	vec2 q=abs(u-.5)*2.;float e=smoothstep(.62,1.42,length(q*vec2(.96,1.)));   // the edge of the picture a touch darker
	ALBEDO=b/12.*bloom;ALPHA=e*vig;
}
