shader_type spatial;
render_mode unshaded,cull_disabled,shadows_disabled;
// the sky behind the roof in "Counting Stars": the stars twinkle a little
uniform sampler2D tex:source_color,filter_linear;
global uniform float time_s;
float h(vec2 p){return fract(52.9829189*fract(dot(p,vec2(.06711056,.00583715))));}
void fragment(){
	vec3 c=texture(tex,UV).rgb;float l=max(c.r,max(c.g,c.b));vec2 k=floor(UV*vec2(80.,45.));
	float t=.5+.5*sin(time_s*(1.2+2.*h(k))+h(k+7.)*40.);
	ALBEDO=c*mix(1.,mix(.72,1.18,t),smoothstep(.45,.8,l));
}
