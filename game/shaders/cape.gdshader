shader_type spatial;
// The capes: the picture from the board on moving cloth. The hems of the last three crumble, burn and drop stars.
render_mode world_vertex_coords, ambient_light_disabled, specular_disabled, cull_disabled;
#include "world.gdshaderinc"
uniform sampler2D tex : source_color, filter_linear, repeat_disable;
uniform sampler2D sky : source_color, filter_linear, repeat_disable;   // the last two: a whole spiral as large as the cloth
uniform sampler2D mask : filter_linear, repeat_disable;                         // and where the cloth shows it, so that collar, seams and hem stay
uniform vec4 org;      // middle, row of the neck, width and height of the picture
uniform int kind=1;
uniform vec4 lining : source_color=vec4(.2,.2,.2,1.);
uniform float flash=0.;
uniform vec4 flash_col : source_color=vec4(1.);
uniform float gone=0.;
uniform float ghost=0.;
uniform vec4 tint : source_color=vec4(1.);
varying vec3 wpos;varying float glow;varying vec3 body;
void vertex(){wpos=VERTEX;}
float n2(vec2 p){vec2 i=floor(p);vec2 f=fract(p);f=f*f*(3.-2.*f);return mix(mix(hash2(i),hash2(i+vec2(1,0)),f.x),mix(hash2(i+vec2(0,1)),hash2(i+vec2(1,1)),f.x),f.y);}
vec4 T(vec2 q){vec2 u=(q*16.+org.xy)/org.zw;if(u.x<0.||u.x>1.||u.y<0.||u.y>1.)return vec4(0.);return texture(tex,u);}
// the picture of the cape with the sky turning behind its seams; the folds of the cloth stay where they are
vec4 S(vec2 p,vec2 m,float a){
	vec4 c=T(p);vec2 u=(p*16.+org.xy)/org.zw;float k=(u.x<0.||u.x>1.||u.y<0.||u.y>1.)?0.:texture(mask,u).r;if(k<=0.)return c;
	vec2 q=p-m;q.y/=1.12;q=mat2(vec2(cos(a),sin(a)),vec2(-sin(a),cos(a)))*q;vec3 s=texture(sky,q/38.+.5).rgb;
	float f=smoothstep(12.,27.,p.y);s*=1.-.20*f*smoothstep(.15,.75,sin(p.x*1.55+sin(p.x*.6)*.8));
	return vec4(mix(c.rgb,s,k),max(c.a,k));}
void fragment(){
	vec2 p=UV;float t=time_s;vec4 c;float g=0.;vec2 q=p;
	if(kind==1){q.y+=sin(t*2.1+p.x*1.4)*.28*smoothstep(17.,28.,p.y);c=T(q);}
	else if(kind==2){c=T(p);float f=smoothstep(17.5,20.5,p.y);if(f>0.){vec4 d=T(p+vec2(sin(t*.55+p.y*.9)*1.3,sin(t*.8+p.x*.5)*.7)*f);if(d.a>.9)c.rgb=mix(c.rgb,d.rgb,f);}}
	else if(kind==3){float f=max(p.y-23.4,0.)/3.;q.x+=sin(t*2.3+floor((p.x+13.)/2.35)*1.9)*.32*min(f,1.);c=T(q);float r=fract(t*.22+hash2(floor((p+vec2(13.,0.))/2.35)));g=(1.-smoothstep(0.,.10,abs(r-.5)))*smoothstep(.62,.95,c.b)*.9;}
	else if(kind==4){
		c=S(p,vec2(-.63,14.1),-t*.55);
		g=smoothstep(.62,.95,max(c.r,c.b))*.75;
		// the hem breaks into small squares that come loose and drift away
		vec2 b=floor(p*1.25);float r=hash2(b);float w=smoothstep(22.,29.5,p.y+.9*sin(t*.9+b.x*1.3));if(r<w*(.80+.35*sin(t*(.5+r)+r*40.)))c.a=0.;
		for(int i=0;i<3;i++){float fi=float(i);float w0=1.55+fi*.4;float cx=floor(p.x/w0);float h=hash2(vec2(cx,fi*7.+2.));float life=fract(t*(.16+.10*h)+h*5.);float y=22.5+life*11.5;float x=(cx+.5+.24*sin(t*1.3+h*20.))*w0;float sz=(.62-.16*fi)*(1.-life);vec2 e=abs(vec2(p.x-x,p.y-y));float a=t*(1.+h)+h*6.;vec2 o=vec2(p.x-x,p.y-y);o=vec2(o.x*cos(a)-o.y*sin(a),o.x*sin(a)+o.y*cos(a));
			if(max(abs(o.x),abs(o.y))<sz&&abs(p.x)<11.5){c=vec4(mix(vec3(.10,.035,.24),vec3(.34,.12,.72),step(.4,h)),1.);if(max(abs(o.x),abs(o.y))<sz*.5&&h>.4)c.rgb=vec3(.50,.26,.95);g=.55;}}
	}else if(kind==5){
		float k=smoothstep(8.,27.,p.y);q.x+=(n2(vec2(p.x*.55,p.y*.32-t*2.0))-.5)*2.6*k;q.y+=(n2(vec2(p.x*.8+9.,p.y*.28-t*2.6))-.5)*5.5*k;c=T(q);if(k<.02)c=T(p);
		float ed=T(vec2(p.x,min(p.y,22.))).a;if(p.y<22.)c.a=max(c.a,ed)*ed;
		g=smoothstep(.55,1.,c.r)*(.45+.4*k);
		for(int i=0;i<3;i++){float fi=float(i);float w0=1.9+fi*.5;float cx=floor(p.x/w0);float h=hash2(vec2(cx,fi*5.+1.));float life=fract(t*(.35+.25*h)+h*7.);float y=23.+life*11.;float x=(cx+.5+.26*sin(t*3.+h*20.))*w0;float sz=.46*(1.-life);vec2 o=abs(vec2(p.x-x,p.y-y));if(o.x+o.y<sz&&abs(p.x)<12.){c=vec4(mix(vec3(1.,.72,.16),vec3(.95,.20,.03),life),1.);g=1.;}}
	}else{
		c=S(p,vec2(-.8,14.9),t*.42);
		float br=max(c.r,max(c.g,c.b));g=smoothstep(.6,.95,br)*.55*(.75+.5*sin(t*2.4+hash2(floor(p*.7))*20.));
		if(c.a<.5&&p.y>22.&&abs(p.x)<10.7){   // light runs off the golden edge
			float cx=floor(p.x/.95);float h=hash2(vec2(cx,3.));float len=26.2+(1.6+3.4*h)*(.6+.4*sin(t*(.8+h)+h*30.));if(p.y<len&&hash2(vec2(cx,8.))>.25){float v=(p.y-22.)/(len-22.);c=vec4(mix(vec3(.24,.10,.56),vec3(.72,.24,.52),h*v),step(abs(fract(p.x/.95)-.5),.5*sqrt(max(1.-v*v,0.))));g=.35;}
		}
		for(int i=0;i<3;i++){float fi=float(i);float w0=2.6+fi*.7;float cx=floor(p.x/w0);float h=hash2(vec2(cx,fi*9.+4.));float life=fract(t*(.15+.12*h)+h*3.);float y=24.5+life*10.5;float x=(cx+.5+.18*sin(t+h*20.))*w0;float sz=(1.25-.2*fi)*sin(min(life*5.,1.)*1.57)*(1.-life*life);vec2 o=abs(vec2(p.x-x,p.y-y));
			if(sqrt(o.x)+sqrt(o.y)<sqrt(max(sz,.001))&&abs(p.x)<11.8){c=vec4(h>.7?vec3(1.,.55,.78):vec3(1.,.80,.30),1.);if(o.x+o.y<sz*.3)c.rgb=vec3(1.,.97,.82);g=1.;}}
	}
	if(c.a<.5)discard;
	if(gone>0.){float z=n2(p*.6)*.6+n2(p*1.7+5.)*.4;if(z*.7+(1.-p.y/34.)*.3<gone*1.05)discard;}
	if(!FRONT_FACING){float h=kind>3?smoothstep(18.,25.,p.y):smoothstep(24.,27.,p.y);c.rgb=mix(lining.rgb*(.75+.5*dot(c.rgb,vec3(.3,.5,.2))),c.rgb*.8,h);g*=h*.8;}
	float ff=fogf(wpos);body=c.rgb*tint.rgb;glow=g;ROUGHNESS=1.;
	ALBEDO=vec3((1.-ff)*(1.-flash)*(1.-g)*(1.-.5*ghost));EMISSION=body*g*(1.-ff)*(1.-flash)+fog_col.rgb*ff*(1.-flash)+flash_col.rgb*flash+vec3(.50,.68,.95)*ghost*.3;
	if(hq>.5&&distance(CAMERA_POSITION_WORLD,cam_w)<.6)EMISSION+=lamps_(wpos,mat3(INV_VIEW_MATRIX)*NORMAL,mat3(INV_VIEW_MATRIX)*VIEW,body*.9,.8,0.)*(1.-ff)*(1.-flash)*(1.-g);
}
void light(){
	float L=dot(NORMAL,LIGHT);
	if(LIGHT_IS_DIRECTIONAL){
		float v=.62+.46*max(L,0.);float s=smoothstep(.22,.78,ATTENUATION);v=min(mix(min(v,.60),v,s),1.04);
		DIFFUSE_LIGHT+=tolin(body*mix(shade_tint.rgb,vec3(1.),clamp((v-.45)*2.4,0.,1.))*sun_tint.rgb*min(v*1.04,1.08));
	}else DIFFUSE_LIGHT+=body*clamp(L*.7+.3,0.,1.)*ATTENUATION*LIGHT_COLOR*.318;
}
