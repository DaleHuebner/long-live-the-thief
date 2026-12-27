shader_type spatial;
render_mode world_vertex_coords, unshaded, cull_disabled, shadows_disabled, ambient_light_disabled, fog_disabled, depth_draw_never;
#include "world.gdshaderinc"
// warnings on the ground. kind 0 circle, 1 ring, 2 lane, 3 cone, 4 everything but a circle, 5 plain disc
uniform int kind=0;
uniform vec4 a;      // sizes: circle r / ring inner, outer / lane length, width / cone r, half angle
uniform float p=0.;  // how close it is to landing
uniform float flash=0.;
uniform vec4 col : source_color=vec4(1.,.35,.16,1.);
uniform float k=1.;
varying vec2 lp;varying vec3 wpos;
void vertex(){lp=UV;wpos=VERTEX;}
void fragment(){
	float d;float f;vec2 q=lp;
	if(kind==0||kind==5){d=a.x-length(q);f=length(q)/max(a.x,.01);}
	else if(kind==1){float l=length(q);d=min(l-a.x,a.y-l);f=.5;}
	else if(kind==2){d=min(min(q.y,a.x-q.y),a.y*.5-abs(q.x));f=q.y/max(a.x,.01);}
	else if(kind==3){float l=length(q);float an=abs(atan(q.x,q.y));d=min(a.x-l,(a.y-an)*l);f=l/max(a.x,.01);}
	else{d=length(q)-a.x;f=1.-clamp(d/8.,0.,1.);}
	if(d<0.)discard;
	float w=px_m*.5;float rim=1.-smoothstep(0.,.42*(.5+.5*min(a.x,2.)/2.),d);float line=1.-smoothstep(px_m*1.6,px_m*3.2,d);if(soft<.5)line=step(.5,line);
	float fill=1.-smoothstep(p-.10,p+.04,f);float al=(kind==5?.50:.13+.15*fill*step(.001,p)+.20*rim*rim)*k;   // a soft glow that is strongest at the edge and fills up from the middle
	if(kind==4)al*=1.-smoothstep(9.,20.,length(q)-a.x);   // fades away far out, so it never ends in a straight line
	al=max(al,line*.55*min(1.,k*1.5));al=max(al,flash*.55);
	if(soft>.5)ALPHA=clamp(al,0.,1.)*smoothstep(0.,px_m*2.4,d);else{ALPHA=1.;if(al<=dith(FRAGCOORD.xy))discard;}
	vec3 c=mix(col.rgb,vec3(1.,.82,.52),clamp(rim*.30+flash*.45,0.,1.));
	ALBEDO=mix(c,col.rgb*.30,line*.75*(1.-step(.9,flash)));   // a dark edge, so that it shows on every ground
}
