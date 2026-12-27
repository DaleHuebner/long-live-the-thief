shader_type spatial;
render_mode unshaded, cull_disabled, shadows_disabled, ambient_light_disabled, fog_disabled, depth_draw_never;
#include "world.gdshaderinc"
// fire (0), wind (1), and a beam of light (2)
uniform int mode=0;uniform float g=0.;uniform float gone=0.;
uniform vec4 col : source_color=vec4(1.,.5,.15,1.);
varying float sd;varying float u_;
float n2(vec2 p){vec2 i=floor(p);vec2 f=fract(p);f=f*f*(3.-2.*f);return mix(mix(hash2(i),hash2(i+vec2(1,0)),f.x),mix(hash2(i+vec2(0,1)),hash2(i+vec2(1,1)),f.x),f.y);}
void vertex(){
	sd=0.;u_=1.;
	if(mode<2){float d=INSTANCE_CUSTOM.x;sd=INSTANCE_CUSTOM.y;float u=clamp((g*1.5-d)/max(1.5-d-.35,.2),0.,1.);u_=u;VERTEX.y*=u*(1.+.16*sin(time_s*11.+sd*31.));VERTEX.x+=sin(time_s*7.+sd*17.+UV.y*3.)*.09*(1.-UV.y);VERTEX.xz*=mix(.5,1.,u);}
}
void fragment(){
	vec2 q=UV;float a;vec3 c;
	if(mode==0){float h=1.-q.y;float w=(1.-h*h)*(.30+.20*smoothstep(0.,.25,h));float n=n2(vec2(q.x*3.+sd*9.,q.y*3.2+time_s*3.6));float d=abs(q.x-.5+(n-.5)*.34*h)/max(w,.01);
		a=(1.-smoothstep(.72,1.,d))*(1.-smoothstep(.70,1.,h+n*.22))*smoothstep(0.,.05,h+.04);float core=clamp((1.-d)*1.7-h*.9,0.,1.);
		vec3 deep=pow(col.rgb,vec3(1.7))*vec3(.95,.72,.8);c=mix(deep,col.rgb,smoothstep(.0,.45,core));c=mix(c,mix(col.rgb,vec3(1.,.96,.72),.80),smoothstep(.45,.95,core));a*=(.62+.34*core)*min(1.,u_*2.);}
	else if(mode==1){float h=1.-q.y;float s=sin(q.x*3.1416);float b=fract(h*2.6+q.x*.8+sd*5.-time_s*2.6);a=s*smoothstep(0.,.12,h)*(1.-smoothstep(.5,1.,h))*(.16+.70*smoothstep(.72,.95,b)*(1.-smoothstep(.96,1.,b)));c=mix(col.rgb,vec3(1.),.45*b);a*=u_;}
	else{float r=abs(q.x-.5)*2.;float w=1.+.10*sin(q.y*40.-time_s*30.);r/=w;float core=1.-smoothstep(.25,.55,r);a=max(core,(1.-smoothstep(.35,1.,r))*.62);a*=g;c=mix(col.rgb,vec3(1.,.99,.92),core*.86);c+=col.rgb*.25*sin(q.y*70.-time_s*46.)*(1.-core);a*=smoothstep(0.,.015,q.y)*(1.-smoothstep(.93,1.,q.y));}
	ALBEDO=c;ALPHA=clamp(a*(1.-gone),0.,1.);
}
