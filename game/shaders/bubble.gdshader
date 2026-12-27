shader_type spatial;
render_mode unshaded, cull_back, shadows_disabled, ambient_light_disabled, fog_disabled, depth_draw_never;
#include "world.gdshaderinc"
// a shield of light around a boss. It cracks as it gets weaker
uniform vec4 col : source_color=vec4(1.,.9,.5,1.);uniform float hurt=0.;uniform float a=1.;
varying vec3 p_;
float c3(vec3 p){vec3 i=floor(p);vec3 f=fract(p);float d1=9.;float d2=9.;for(int x=-1;x<2;x++)for(int y=-1;y<2;y++)for(int z=-1;z<2;z++){vec3 g=vec3(float(x),float(y),float(z));vec3 o=vec3(cell3(i+g),cell3(i+g+7.3),cell3(i+g+13.7));float d=length(g+o-f);if(d<d1){d2=d1;d1=d;}else d2=min(d2,d);}return d2-d1;}
void vertex(){p_=VERTEX;}
void fragment(){
	float f=1.-abs(dot(normalize(NORMAL),normalize(VIEW)));float r=pow(f,2.2);float cr=0.;
	if(hurt>.02)cr=(1.-smoothstep(.02,.02+.10*hurt,c3(p_*2.6)))*step(cell3(floor(p_*1.7)),hurt*1.25);
	float b=smoothstep(.9,1.,sin(p_.y*7.-time_s*4.)*.5+.5)*.16;
	ALBEDO=mix(col.rgb,vec3(1.),clamp(cr+r*.4,0.,1.));ALPHA=clamp((.10+r*.62+b+cr*.9)*a,0.,1.);
}
