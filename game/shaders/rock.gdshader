shader_type spatial;
render_mode world_vertex_coords, unshaded, cull_disabled, shadows_disabled, ambient_light_disabled, fog_disabled;
#include "world.gdshaderinc"
// cliff faces and cave walls: UV.x along the edge in meters, UV.y height in meters, COLOR.r light, COLOR.g 1 for the top cap, COLOR.b fade out
uniform sampler2D noise : filter_nearest, repeat_enable;
uniform sampler2D noisel : filter_linear, repeat_enable;
uniform vec4 r_col[5] : source_color;
uniform vec4 void_c : source_color;
uniform float style=0.;   // 0 rock, 1 bricks, 2 plaster with beams
uniform float see=1.;
varying vec3 wpos;varying float ez;
void vertex(){wpos=VERTEX;ez=VERTEX.z;}
void fragment(){
	vec2 t=UV/px_m*vec2(1.,.809);vec3 c;float f=clamp(COLOR.b,0.,1.);float b=.5;
	if(soft>.5){
		vec2 u=t+vec2(37.,91.);float n=texture(noisel,mat2(vec2(.94,.34),vec2(-.34,.94))*u*vec2(1.,.8)/900.).r;float a=texture(noisel,(u*vec2(.35,1.5)+99.)/760.).a;float w=px_m*.55;float v;float no=texture(noisel,t*vec2(1.,.55)/512.).r-.5;float ao=texture(noisel,(t*vec2(.5,1.6)+99.)/512.).a-.5;
		if(style<.5)v=.36+(n-.5)*1.0+(a-.5)*.34+.22*COLOR.r;
		else if(style<1.5){vec2 q=vec2(UV.x/1.1,UV.y/.46);float r=floor(q.y);q.x+=mod(r,2.)*.5;vec2 g=fract(q);float h=hash2(floor(q));v=.32+h*.22+(n-.5)*.35+(no*.5+ao*.6)*grit+.2*COLOR.r;vec2 e=min(g,1.-g)*vec2(1.1,.46);float ln=1.-smoothstep(px_m*.7-w,px_m*.7+w,min(e.x,e.y));v+=.12*(1.-smoothstep(px_m*1.6,px_m*2.6,(1.-g.y)*.46))*(1.-ln);v-=.36*ln;}
		else{v=.62+(n-.5)*.22+(no*.35+ao*.4)*grit;float x=fract(UV.x/2.6)*2.6;float bm=max(max(1.-smoothstep(.23-w,.23+w,x),1.-smoothstep(.28-w,.28+w,UV.y)),smoothstep(2.35-w,2.35+w,UV.y)*(1.-smoothstep(2.6-w,2.6+w,UV.y)));v=mix(v,.10+(a-.5)*.25,bm);}
		v*=1.-.45*clamp(1.-UV.y/.6,0.,1.)*step(0.,UV.y);
		if(hq>.5){vec3 q=wpos*vec3(1.,1.,1.);float hr=style<.5?(grain3(q*vec3(1.3,2.6,1.3))*.6+grain3(q*vec3(3.6,7.,3.6)+4.)*.3+grain3(q*vec3(11.,15.,11.)+9.)*.03):v;
		float eps=.06;float h2=style<.5?(grain3((q+vec3(-.7,1.,.3)*eps)*vec3(1.3,2.6,1.3))*.6+grain3((q+vec3(-.7,1.,.3)*eps)*vec3(3.6,7.,3.6)+4.)*.3+grain3((q+vec3(-.7,1.,.3)*eps)*vec3(11.,15.,11.)+9.)*.03):v;
		float li=clamp((hr-h2)*3.6,-.38,.40);v+=li*.24;v+=.10*.24*smoothstep(.16,.36,li);}   // lumps in the rock, lit from the upper left
		c=RAMP(r_col,5,clamp(v,0.,1.)*4.);
		if(style<.5&&grit>.01){float vo=(.30+no*1.5+ao*.9+.22*COLOR.r)*(1.-.45*clamp(1.-UV.y/.6,0.,1.)*step(0.,UV.y));c=mix(c,HARD(r_col,5,clamp(vo,0.,1.)*4.),grit);}
		if(COLOR.g>.5)c=mix(r_col[4].rgb,mix(r_col[2].rgb,void_c.rgb,clamp(UV.y,0.,1.)),smoothstep(.07-w,.07+w,UV.y));
	}else{
	t=floor(t);
	float n=texture(noise,t*vec2(1.,.55)/512.).r;float a=texture(noise,(t*vec2(.5,1.6)+99.)/512.).a;
	b=bayer(FRAGCOORD.xy);float v;
	if(style<.5)v=.30+(n-.5)*1.5+(a-.5)*.9+.22*COLOR.r;
	else if(style<1.5){vec2 q=vec2(UV.x/1.1,UV.y/.46);float r=floor(q.y);q.x+=mod(r,2.)*.5;vec2 f=fract(q);float h=hash2(floor(q));v=.30+h*.28+(n-.5)*.5+.2*COLOR.r;if(f.x<px_m/1.1*1.2||f.y<px_m/.46*1.5)v-=.42;else if(f.y>1.-px_m/.46*1.6)v+=.2;}
	else{v=.62+(n-.5)*.35;float x=fract(UV.x/2.6);if(x<.09||UV.y<.28||UV.y>2.35&&UV.y<2.6)v=.10+(a-.5)*.3;}
	v*=1.-.45*clamp(1.-UV.y/.5,0.,1.)*step(0.,UV.y);
	c=r_col[int(clamp(floor(v*4.+b*.4+.3),0.,4.))].rgb;
	if(COLOR.g>.5){c=mix(r_col[2].rgb,void_c.rgb,floor(clamp(UV.y,0.,1.)*4.+b*.9)/4.);if(UV.y<.07)c=r_col[4].rgb;}
	}
	if(soft>.5)c*=1.+(texture(noisel,(mat2(vec2(.8,.6),vec2(-.6,.8))*t*1.3*FINE+51.)/512.).a-.5)*grit*.34;
	c=mix(c,void_c.rgb,steps(f,6.,b*.9));
	if(see>.5&&hide_k>.02&&ez>hero_pos.z+.3&&UV.y>0.){float up=(wpos.y*.809-wpos.z*.5878)-(hero_pos.y*.809-hero_pos.z*.5878)-.75;float q=length(vec2(wpos.x-hero_pos.x,up*.8));if(hole(q,FRAGCOORD.xy))discard;}
	vec3 wn=normalize(cross(dFdy(wpos),dFdx(wpos)));if(wn.y<-.01||wn.z<0.)wn=-wn;vec3 lm=vec3(0.);if(hq>.5&&soft>.5&&COLOR.g<.5){float e=.05;float h0=grain3(wpos*vec3(3.6,7.,3.6)+4.);wn=normalize(wn-vec3(grain3((wpos+vec3(e,0,0))*vec3(3.6,7.,3.6)+4.)-h0,grain3((wpos+vec3(0,e,0))*vec3(3.6,7.,3.6)+4.)-h0,0.)*1.6);lm=lamps_(wpos,wn,vec3(0.,.588,.809),c,.55,0.)*(1.-f);}
	ALBEDO=mix(c*sun_tint.rgb+lm,fog_col.rgb,fogf(wpos));
}
