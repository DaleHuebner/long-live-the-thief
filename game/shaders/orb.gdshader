shader_type spatial;
render_mode world_vertex_coords, unshaded, cull_disabled, shadows_disabled, ambient_light_disabled, fog_disabled;
#include "world.gdshaderinc"
// every kind of magic has its own shape. 0 the old star (only the Last Star itself, and lights that just hang around)
// yours are bright and clean: 1 comet 2 wave 3 rune 4 lance, boss weapons 5 galaxy 6 falling star
// theirs have a dark rim: 10 flame 11 fog 12 thorns 13 web 14 void 15 spit 16 sun 17 bubble
uniform vec4 col : source_color=vec4(1.,.8,.4,1.);
uniform float dark=0.;
uniform int shape=0;
uniform float pure=0.;   // 1: the colour stays strong all the way in, with no white core
uniform float ang=0.;   // where it flies to, on the screen
varying float seed;
void vertex(){seed=fract(MODEL_MATRIX[3].y*7.);}
mat2 rot(float a){float c=cos(a);float s=sin(a);return mat2(vec2(c,-s),vec2(s,c));}
float star4(vec2 p,float r){p=abs(p)/r;float d=pow(p.x,.55)+pow(p.y,.55);return 1.-smoothstep(.80,1.05,d);}
void fragment(){
	vec2 g=UV-.5;vec3 c=col.rgb;float A=0.;vec3 W=vec3(1.,1.,.94);
	if(shape==0){
		float d=length(g)*2.;float t=time_s*9.;d+=.07*sin(atan(g.y,g.x)*5.+t);
		if(d>1.)discard;A=soft>.5?smoothstep(1.,.60,d):1.;
		if(soft<.5&&d>.62&&dith(FRAGCOORD.xy)>(1.-d)/.38*.9)discard;
		c=d<.34?W:d<.56?mix(col.rgb,vec3(1.),.45):col.rgb;
		if(soft>.5)c=mix(mix(W,mix(col.rgb,vec3(1.),.45),smoothstep(.26,.44,d)),col.rgb,smoothstep(.48,.66,d));
		if(dark>.5)c=mix(vec3(.05,.02,.1),col.rgb,soft>.5?smoothstep(.54,.70,d):step(.62,d));
	}else{
		vec2 p=vec2(g.x,-g.y)*3.2;vec2 f=rot(ang)*p;float t=time_s;float h=0.;   // f.x points ahead. h: how white hot
		W=mix(W,mix(col.rgb,vec3(1.),.30),pure);vec3 mid=mix(col.rgb,vec3(1.),.45-.35*pure);vec3 deep=col.rgb*.16+vec3(.03,.01,.05);
		if(shape==1||shape==6){
			float x=clamp((f.x+1.5)/1.9,0.,1.);float w=.44*x*x+.03;float y=f.y+.10*sin(f.x*5.+t*16.)*(1.-x);
			float tail=(1.-smoothstep(w*.55,w,abs(y)))*step(-1.5,f.x)*step(f.x,.42)*smoothstep(0.,.6,x);
			float hd=1.-smoothstep(.36,.46,length(f-vec2(.42,0.)));
			A=max(tail*(.25+.75*x),hd);h=max(1.-smoothstep(.16,.34,length(f-vec2(.42,0.))),tail*x*x*.35);
			if(shape==6){vec2 q=rot(t*5.)*(f-vec2(.42,0.));float s=max(star4(q,1.25),star4(rot(.785)*q,.72));A=max(tail*.9,s);h=max(1.-smoothstep(.10,.55,length(q)),tail*.25);
				vec2 k=vec2(f.x*5.+t*14.,f.y*5.);vec2 id=floor(k);float r=hash2(id);float sp=star4(fract(k)-.5,.55)*step(.62,r)*step(abs(f.y),.62*x+.1)*step(f.x,.3);A=max(A,sp);h=max(h,sp);}
		}else if(shape==2){
			vec2 q=f+vec2(.62,0.);float an=atan(q.y,q.x);float r=length(q);float w=.26*max(0.,cos(an*1.25));
			for(int i=0;i<3;i++){float R=1.42-.40*float(i);float ww=w*(1.-.22*float(i));float a=(1.-smoothstep(ww*.6,ww,abs(r-R)))*step(abs(an),1.2)*(1.-.28*float(i));A=max(A,a);h=max(h,(1.-smoothstep(0.,ww*.55,abs(r-R)))*step(abs(an),1.)*(i==0?1.:.35));}
		}else if(shape==3){
			vec2 q=rot(t*2.6)*p;float d=abs(q.x)+abs(q.y);vec2 q2=rot(-t*3.4)*p;float d2=max(abs(q2.x),abs(q2.y));float r=length(p);
			float a=1.-smoothstep(.07,.13,abs(d-1.18));float b=1.-smoothstep(.05,.10,abs(d2-.62));float e=1.-smoothstep(.22,.32,r);
			float dots=1.-smoothstep(.09,.15,length(abs(q)-vec2(.59)));A=max(max(a,b),max(e,dots));A=max(A,.30*(1.-smoothstep(.8,1.2,d)));h=max(e,max(b*.35,dots));
		}else if(shape==4){
			float x=(f.x+1.45)/2.9;float w=.22*smoothstep(0.,.85,x)*(1.-smoothstep(.85,1.,x))+.015;float a=(1.-smoothstep(w*.6,w,abs(f.y)))*step(0.,x)*step(x,1.);
			vec2 q=f-vec2(.72,0.);float ring=(1.-smoothstep(.05,.10,abs(length(q*vec2(2.6,1.))-.62)));vec2 q1=f-vec2(.05,0.);ring=max(ring,.6*(1.-smoothstep(.04,.09,abs(length(q1*vec2(2.6,1.))-.44))));
			A=max(a*(.35+.65*x),ring);h=max((1.-smoothstep(0.,w*.6,abs(f.y)))*a*x,ring*.3);
		}else if(shape==5){
			float r=length(p);float an=atan(p.y,p.x);float s=.5+.5*cos(2.*(an+log(r+.12)*2.6+t*5.));s=smoothstep(.42,.95,s)*(1.-smoothstep(.9,1.5,r));
			float e=1.-smoothstep(.22,.46,r);A=max(max(s,e),.32*(1.-smoothstep(.4,1.4,r)));h=max(e,s*.25);
			vec2 k=rot(t*1.6)*p*3.4;vec2 id=floor(k);float sp=star4(fract(k)-.5,.62)*step(.70,hash2(id+9.))*(1.-smoothstep(1.2,1.5,r));A=max(A,sp);h=max(h,sp);c=mix(col.rgb,vec3(.42,.34,1.),smoothstep(.4,1.3,r)*.8);mid=mix(c,vec3(1.),.45);
		}else{
			float a=0.;float bub=1.;   // how deep inside, 0 at the edge; how much of it you see
			if(shape==10){float x=clamp((f.x+1.45)/1.95,0.,1.);float n=grain3(vec3(f.x*3.+t*9.,f.y*3.,t*3.));float w=.64*pow(x,.9)*(.72+.55*n)+.02;a=f.x<.05?1.-abs(f.y+.12*(n-.5)*(1.-x))/w:1.-length(vec2(f.x-.05,f.y))/(.60*(.85+.25*n));a*=step(.02,x);h=smoothstep(.45,.95,a)*x;c=mix(col.rgb*vec3(1.,.45,.25),col.rgb,smoothstep(.2,.6,a));}
			else if(shape==11){float n=grain3(vec3(p*1.7,t*1.6));float r=length(p*vec2(1.,1.15));a=1.-(r+.75*(n-.5))/1.05;h=smoothstep(.55,1.,a)*.45;c=mix(col.rgb*.62,col.rgb,n);}
			else if(shape==12){vec2 q=rot(t*7.)*p;float an=atan(q.y,q.x);float z=abs(fract(an/6.28318*7.)-.5)*2.;float R=.50+.88*pow(z,2.2);a=1.-length(q)/R;h=smoothstep(.72,.95,a)*.6;}
			else if(shape==13){vec2 q=rot(t*3.)*p;float r=length(q);float an=atan(q.y,q.x);float sp=abs(fract(an/6.28318*8.)-.5)*2.;float edge=1.18-.18*(1.-sp);float rr=r/(1.-.14*(1.-sp));
				float ln=max(1.-smoothstep(.0,.16/max(r,.2),1.-sp),max(1.-smoothstep(.05,.10,abs(rr-.42)),max(1.-smoothstep(.05,.10,abs(rr-.78)),1.-smoothstep(.05,.11,abs(rr-1.16)))));a=r<edge*1.1?ln:0.;a=max(a,1.-r/.26);h=a*.55;}
			else if(shape==14){float r=length(p);float an=atan(p.y,p.x)-r*1.5+t*6.;float z=.5+.5*cos(an*3.);float hook=smoothstep(.50,.9,z)*(1.-smoothstep(1.0,1.42,r))*step(.4,r);float ring=1.-smoothstep(.09,.20,abs(r-.58));a=max(hook,ring);h=ring*.30;if(r<.50){a=1.;h=0.;c=vec3(.03,.0,.07);mid=c;}}
			else if(shape==15){vec2 q=f-vec2(.30,0.);float r=length(q*vec2(.82,1.+.10*sin(t*20.)));a=1.-r/.60;for(int i=0;i<3;i++){float o=float(i);vec2 b=f-vec2(-.55-.36*o,.16*sin(t*11.+o*2.4));a=max(a,1.-length(b)/(.30-.07*o));}h=1.-smoothstep(.10,.22,length(q-vec2(.08,.18)));}
			else if(shape==17){vec2 q=p*vec2(1.+.05*sin(t*9.),1.+.05*cos(t*9.));float r=length(q);a=1.-r/1.02;float skin=smoothstep(.52,.92,r);vec2 g1=(q-vec2(-.36,.40))*mat2(vec2(.75,.66),vec2(-.66,.75));
				float gl=1.-smoothstep(.13,.21,length(g1*vec2(1.,.55)));gl=max(gl,1.-smoothstep(.06,.12,length(q-vec2(.36,-.42))));h=max(gl,skin*.22);c=mix(col.rgb*.72,col.rgb,skin);bub=mix(.42,1.,max(skin,gl));}
			else{vec2 q=rot(t*3.)*p;float r=length(q);float an=atan(q.y,q.x);float z=abs(fract(an/6.28318*12.)-.5)*2.;float ray=(1.-r/(.72+.70*z*z))*step(.56,r);a=max(1.-r/.62,ray*1.4);h=smoothstep(.35,.7,1.-r/.62);if(r>.50&&r<.62){a=.12;}}
			A=smoothstep(.0,.06,a)*bub;vec3 rim=deep;float in_=shape==13||shape==14?smoothstep(.25,.60,a):smoothstep(.10,.24,a);c=mix(rim,c,in_);mid=mix(rim,mid,in_);
		}
		c=mix(c,mid,smoothstep(.0,.5,h));c=mix(c,W,smoothstep(.45,.95,h));
		if(A<.03)discard;ALPHA=A;
		if(soft<.5){if(A<dith(FRAGCOORD.xy)*.9+.05)discard;ALPHA=1.;}
	}
	if(shape==0)ALPHA=A;
	ALBEDO=c;
}
