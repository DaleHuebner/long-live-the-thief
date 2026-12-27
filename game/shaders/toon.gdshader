shader_type spatial;
render_mode world_vertex_coords, ambient_light_disabled, specular_disabled, cull_back;
#include "world.gdshaderinc"
uniform sampler2D pal : source_color, filter_nearest, repeat_disable;
uniform sampler2D prop : filter_nearest, repeat_disable;
uniform sampler2D kinds : filter_nearest, repeat_disable;
varying float inw;varying float rou;varying float wear;varying float grime;varying float mossy;varying float met;varying float shiny;varying float thin;varying float skn;varying vec3 nflat;
uniform float flash=0.;
uniform vec4 flash_col : source_color=vec4(1.);
uniform float gone=0.;
uniform float ghost=0.;   // a pale, misty figure
uniform float see=0.;
varying float bz;
uniform vec4 tint : source_color=vec4(1.);
uniform float glow_line=0.;
uniform float crack=0.;   // glowing cracks in armor, 0 to 1.3
uniform vec4 glow_c : source_color=vec4(0.);   // light that sits in a weapon, a: how much
varying float mid;varying float ao;varying vec3 wpos;varying vec3 rest;varying float oy;varying float gr;
void vertex(){mid=UV.x;ao=UV.y;rest=CUSTOM0.xyz;oy=MODEL_MATRIX[3].y;wpos=VERTEX;inw=distance(CAMERA_POSITION_WORLD,cam_w)<.6?1.:0.;bz=MODEL_MATRIX[3].z;}
void fragment(){
	if(see>.5&&hide_k>.02&&bz>hero_pos.z+.35){float up=(wpos.y*.809-wpos.z*.5878)-(hero_pos.y*.809-hero_pos.z*.5878)-.75;float q=length(vec2(wpos.x-hero_pos.x,up*.8));if(hole(q,FRAGCOORD.xy))discard;}
	float edge=0.;
	if(gone>0.){if(soft>.5){float q=melt(rest,wpos.y-oy);if(q<gone*1.08)discard;edge=1.-smoothstep(0.,.07,q-gone*1.08);}else{vec2 c=floor(FRAGCOORD.xy);if(hash2(c+floor(wpos.xy*3.))<gone)discard;}}
	ALBEDO=vec3(1.);ROUGHNESS=1.;
	vec2 t=vec2(1./float(textureSize(pal,0).x),1./9.);
	vec3 p=texture(prop,vec2(mid*t.x,7.5*t.y)).rgb*255.;
	float fl=floor(p.r/16.+.01);float gw=mod(floor(p.r+.5),16.)/15.;gr=0.;
	if(soft>.5&&gw*grit>.01)gr=((grain3(rest*vec3(.55,.8,.55))-.5)*.6+(grain3(rest*vec3(1.5,1.9,1.5)+7.)-.5))*gw*grit;   // the old roughness, fixed to the thing itself
	vec4 kd=texture(kinds,vec2(mid*t.x,.5));int K=int(kd.r*255./20.+.5);shiny=kd.g;skn=K==7?1.:0.;thin=K==4?1.:K==3?.45:K==6?.8:0.;nflat=NORMAL;float hh=0.;vec3 q3=rest*.04;
	wear=0.;grime=0.;mossy=0.;if(hq>.5){
	if(K==1){float fl2=smoothstep(.55,.85,(INV_VIEW_MATRIX*vec4(NORMAL,0.)).y);hh=mix((grain3(q3*vec3(26.,2.6,26.))-.5)*.018,(grain3(q3*vec3(5.,5.,5.))-.5)*.030,fl2);}
	else if(K==2){hh=(grain3(q3*9.)-.5)*.05+(grain3(q3*26.+3.)-.5)*.022;}
	else if(K==3){hh=(grain3(q3*vec3(14.,5.,14.))-.5)*.022;}
	else if(K==4){hh=(grain3(q3*16.)-.5)*.045;}
	else if(K==5){hh=(grain3(q3*20.)-.5)*.010;}
	{vec3 dn=dFdx(NORMAL);vec3 dm=dFdy(NORMAL);vec3 px_=dFdx(VERTEX);vec3 py_=dFdy(VERTEX);float cv=(dot(dn,px_)+dot(dm,py_))/max(dot(px_,px_)+dot(py_,py_),1e-9);float nz=grain3(q3*vec3(17.)+2.);float nw=grain3(q3*vec3(46.,30.,46.)+8.);
	bool ok=K==1||K==2||K==5;wear=ok?smoothstep(9.,34.,cv)*smoothstep(.30,.62,nz*.6+nw*.4):0.;grime=ok||K==3?clamp(smoothstep(3.,26.,-cv)*.7+(1.-ao)*.9,0.,1.)*smoothstep(.10,.80,K==1?grain3(q3*5.+2.):nz)*(K==1?.6:1.):0.;
	float upw=(INV_VIEW_MATRIX*vec4(NORMAL,0.)).y;mossy=K==2?moss_c.a*smoothstep(.40,.95,upw*.55+grain3(q3*4.5+1.)*.62+(1.-ao)*.3):0.;}
	if(hh!=0.){NORMAL=bump_(NORMAL,VERTEX,hh);gr+=clamp(hh*6.,-.16,.16)*BUMP;}
	}
	rou=K==1?.62:K==2?.80:K==3?.88:K==4?.50:K==5?.30:K==6?.14:K==7?.48:.66;met=K==5&&hq>.5?1.:0.;rou=clamp(rou+(grain3(q3*vec3(11.))-.5)*(K==5?.20:.16)-wear*.10+grime*.28+mossy*.2,.08,1.);
	vec3 fc=fog_col.rgb;float ff=fogf(wpos);
	if(mod(floor(fl/2.),2.)>.5){vec3 c=texture(pal,vec2(mid*t.x,.5*t.y)).rgb*tint.rgb;ALBEDO=vec3(0.);EMISSION=mix(mix(c*(1.+.16*kd.b*(.9+.1*sin(time_s*2.3+wpos.x*3.))),fc,ff),flash_col.rgb,flash);}
	else{ALBEDO=vec3((1.-ff)*(1.-flash));EMISSION=fc*ff*(1.-flash)+flash_col.rgb*flash;}
	if(kd.b>.1&&mod(floor(fl/2.),2.)<.5){vec3 c=texture(pal,vec2(mid*t.x,4.5*t.y)).rgb*tint.rgb;float r=pow(1.-clamp(dot(NORMAL,VIEW),0.,1.),1.4);EMISSION+=c*vec3(1.,.90,.72)*kd.b*(.46+.6*r)*(.88+.12*sin(time_s*1.9+wpos.x*2.));}
	if(hq>.5&&inw>.5&&mod(floor(fl/2.),2.)<.5){vec3 b0=texture(pal,vec2(mid*t.x,4.5*t.y)).rgb*tint.rgb;EMISSION+=lamps_(wpos,mat3(INV_VIEW_MATRIX)*NORMAL,mat3(INV_VIEW_MATRIX)*VIEW,b0,rou,met)*(.55+.45*ao)*(1.-ff)*(1.-flash);}
	if(ghost>0.){float r=pow(1.-clamp(dot(NORMAL,VIEW),0.,1.),1.6);float lo=1.-smoothstep(.0,.9,wpos.y-oy);ALBEDO*=1.-ghost*(.42+.35*lo);EMISSION+=vec3(.50,.68,.95)*ghost*(.14+.55*r+.16*lo);}
	if(glow_c.a>.001){float r=pow(1.-clamp(dot(NORMAL,VIEW),0.,1.),1.5);ALBEDO*=1.-.35*min(glow_c.a,1.);EMISSION+=glow_c.rgb*glow_c.a*(.20+.55*r);}
	if(crack>.01){vec3 c3=rest*.04;c3+=.30*vec3(grain3(c3*2.7+4.),grain3(c3*2.7+13.),grain3(c3*2.7+29.));float l1=abs(grain3(c3*1.9+1.)-.5);float l2=abs(grain3(c3*3.3+17.)-.5);float on=1.-smoothstep(crack*.62-.10,crack*.62+.02,grain3(c3*1.15+41.));float w=.012+.020*crack;
		float ln=max(1.-smoothstep(w*.45,w,l1),(1.-smoothstep(w*.4,w*.9,l2))*step(.55,crack))*on;float gl=(1.-smoothstep(0.,w*4.5,l1))*on;float pl=.86+.14*sin(time_s*3.1+wpos.y*2.);ALBEDO*=1.-ln;EMISSION+=(vec3(1.,.74,.30)*ln*1.25+vec3(.95,.42,.10)*gl*.22)*pl*(1.-flash);}
	EMISSION+=vec3(.85,.93,1.)*edge;
}
vec3 base_(float u){return texture(pal,vec2(u,5.5/9.)).rgb;}
void light(){
	float w=1./float(textureSize(pal,0).x);
	vec3 p=texture(prop,vec2(mid*w,7.5/9.)).rgb*255.;
	float metal=mod(floor(p.r/16.+.01),2.);
	float L=dot(NORMAL,LIGHT);
	if(LIGHT_IS_DIRECTIONAL){
		float v=L>0.?.36+.52*L:.36+.32*L;
		float s=soft>.5?smoothstep(.22,.78,ATTENUATION):step(.45,ATTENUATION);
		if(skn>.5)v=mix(v,.36+.52*clamp((L+.45)/1.45,0.,1.),.75);   // light goes a little way into skin
		v=mix(min(v,.42)-.04,v,s);
		v=v*(.74+.26*ao)+.04*NORMAL.y;
		if(metal>.5&&met<.5){vec3 h=normalize(LIGHT+VIEW);v=.44+(v-.5)*1.12+.40*s*pow(max(dot(NORMAL,h),0.),45.);}
		v+=.16*pow(clamp(1.-dot(NORMAL,VIEW),0.,1.),3.)*clamp(NORMAL.x*.8+NORMAL.y*.3,0.,1.);
		v+=gr*.32;
		float b=step(.30,v)+step(.42,v)+step(.54,v)+step(.68,v)+step(.85,v)+step(.985,v);
		if(soft>.5){vec2 e=vec2(-.045,.045);b=smoothstep(.30+e.x,.30+e.y,v)+smoothstep(.42+e.x,.42+e.y,v)+smoothstep(.54+e.x,.54+e.y,v)+smoothstep(.68+e.x,.68+e.y,v)+smoothstep(.85+e.x,.85+e.y,v)+smoothstep(.985+e.x,.985+e.y,v);}
		b=clamp(b,floor(p.g/32.+.01),floor(p.b/32.+.01));
		vec3 c=mix(texture(pal,vec2(mid*w,(floor(b)+.5)/9.)).rgb,texture(pal,vec2(mid*w,(ceil(b)+.5)/9.)).rgb,fract(b));
		if(hq>.5){
		if(skn>.5){float e=(L-.12)/.38;c+=vec3(.17,.035,.015)*exp(-e*e)*(.45+.55*s);}   // and comes out red where it turns to shade
		if(thin>.01){vec3 hi=texture(pal,vec2(mid*w,5.5/9.)).rgb;float th=(1.-smoothstep(-.55,.45,L))*(.35+.65*s);float rm=pow(1.-clamp(dot(NORMAL,VIEW),0.,1.),2.)*(.3+.7*s);c+=hi*hi*vec3(1.1,1.,.7)*thin*(th*.24+rm*.20);}   // leaves, cloth and crystal let some of it through
		c=mix(c,moss_c.rgb*(.45+.65*clamp(v,0.,1.)),mossy*.62);c*=1.-grime*.34;c=mix(c,c*1.25+base_(mid*w)*.16+.03,wear*(met>.5?.75:.45));
		vec3 hv=normalize(LIGHT+VIEW);float nl=max(L,0.);float nv=max(dot(NORMAL,VIEW),0.);float lh=max(dot(LIGHT,hv),0.);float D=ggx_(max(dot(NORMAL,hv),0.),nl,lh,rou);
		vec3 rw=mat3(INV_VIEW_MATRIX)*reflect(-VIEW,NORMAL);vec3 ev=env_(rw,rou)*(.60+.40*s)*(.55+.45*ao);
		vec3 base=texture(pal,vec2(mid*w,4.5/9.)).rgb;
		if(met>.5){c=mix(c*.38+base*ev*1.02,c,.16);c+=mix(base,vec3(1.),.35)*D*s*.20;c+=ev*fres_(0.,nv)*.6;}
		else{c+=vec3(1.,.95,.84)*D*s*(shiny>.4||rou<.2?.22:.11);c+=ev*fres_(rou<.3?.16:.09,nv)*(1.-rou)*(rou<.3?1.:.75);}
		}
		DIFFUSE_LIGHT+=tolin(c*tint.rgb*mix(shade_tint.rgb,vec3(1.),clamp(b/3.,0.,1.))*sun_tint.rgb);
	}else{
		float v=clamp(L*.7+.3,0.,1.)*ATTENUATION;float b=soft>.5?v:floor(v*5.+.5)/5.;
		vec3 c=texture(pal,vec2(mid*w,4.5/9.)).rgb;
		DIFFUSE_LIGHT+=c*b*LIGHT_COLOR*.318;
	}
}
