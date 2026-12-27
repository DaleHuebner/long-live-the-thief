shader_type spatial;
render_mode world_vertex_coords, unshaded, blend_mix, cull_disabled, depth_draw_never, shadows_disabled, ambient_light_disabled, fog_disabled;
#include "world.gdshaderinc"
// a sweep of light over the ground: an arc or a whole ring that opens up and fades. u from 0 to 1 is its time
uniform vec4 col : source_color=vec4(1.);
uniform vec4 col2 : source_color=vec4(1.);
uniform float u=0.;
uniform float half_=3.2;  // half of the angle
uniform float stars=0.;
uniform float claw=0.;    // -1 or 1: one thin cut that runs from side to side, -2 or 2: the scratch that it leaves
void fragment(){
	vec2 g=(UV-.5)*2.;float r=length(g);float an=atan(g.x,g.y);
	float e=1.-pow(1.-u,2.6);float R=.30+.66*e;float w=mix(.34,.07,e);
	float a=smoothstep(R-w,R,r)*(1.-smoothstep(R,R+.035,r));
	float side=half_>3.1?1.:1.-smoothstep(half_*.72,half_,abs(an));
	float core=smoothstep(R-w*.30,R,r)*(1.-smoothstep(R,R+.02,r));
	vec3 c=mix(col.rgb,col2.rgb,core*.85);
	if(abs(claw)>.5){float g_=an*sign(claw)/half_*.5+.5;float head=abs(claw)>1.5?1.:min(1.,u*2.6);float taper=sin(clamp(g_,0.,1.)*3.1416);float wd=(abs(claw)>1.5?.013:.034)*taper;
		float cut=1.-smoothstep(wd*.5,wd,abs(r-.94-.02*taper));float on=step(g_,head)*step(0.,g_)*step(g_,1.);float fade=abs(claw)>1.5?1.-smoothstep(.45,1.,u):smoothstep(head-.75,head,g_)*(1.-smoothstep(.55,1.,u));ALBEDO=c;ALPHA=clamp(cut*on*fade*(abs(claw)>1.5?.55:1.),0.,1.);}
	else{
	if(stars>.5){vec2 q=vec2(an*7.,r*9.);vec2 id=floor(q);vec2 f=fract(q)-.5;float h=hash2(id+3.);f/=.35+.65*h;float s=max(0.,1.-(abs(f.x)*abs(f.y)*46.+length(f)*2.1));float z=s*s*step(.55,h)*smoothstep(R-.42,R-.05,r)*(1.-smoothstep(R,R+.03,r))*1.6;c=mix(c,vec3(1.,.97,.85),clamp(z*1.5,0.,1.));a=max(a,z);}
	ALBEDO=c;ALPHA=clamp(a*side*(1.-u*u)*.95,0.,1.);}
}
