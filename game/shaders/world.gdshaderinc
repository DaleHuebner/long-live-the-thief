global uniform float hq;   // 1: the full look with lamps, shine and bumps (Medium and High), 0: the light one
global uniform float fog_z;
global uniform vec4 sun_tint : source_color;
global uniform vec4 shade_tint : source_color;
global uniform vec4 fog_col : source_color;
global uniform vec4 fog_a;   // start, end, most, height
global uniform float px_m;   // meters per drawn pixel
global uniform float time_s;
global uniform float soft;   // 1 smooth picture, 0 the old look of big points
const float grit=0.;   // Dale wants the textures smooth: none of the old roughness is mixed in
global uniform float px_k;   // old points per point of the screen
global uniform vec3 hero_pos;
global uniform float hide_k;   // 1 while nothing of the hero can be seen
#define FINE min(1.,.55/max(px_k,.01))   // speckle never gets smaller than a point of the screen, or it would flicker
float fogf(vec3 w){float d=fog_z-w.z;float f=clamp((d-fog_a.x)/max(fog_a.y-fog_a.x,.01),0.,1.)*fog_a.z;return soft>.5?f:floor(f*8.+.5)/8.;}
float hash2(vec2 p){return fract(sin(dot(p,vec2(12.9898,78.233)))*43758.5453);}
const float BAYER[16]=float[16](0.,8.,2.,10.,12.,4.,14.,6.,3.,11.,1.,9.,15.,7.,13.,5.);
float dith(vec2 f){ivec2 i=ivec2(mod(f,4.));return (BAYER[i.y*4+i.x]+.5)/16.;}
bool hole(float q,vec2 f){return hide_k>.02&&q<1.05*hide_k&&dith(f)>clamp((q-.30*hide_k)/(.75*hide_k),0.,1.)*.75+.22;}   // things in front of the hero turn thin around the hero, but only while they cover all of them
float bayer(vec2 f){return soft>.5?.5:dith(f);}
float steps(float v,float n,float b){return soft>.5?v:floor(v*n+b)/n;}   // a few hard steps, or none
float ease(float x){return smoothstep(.12,.88,x);}
#define HARD(C,N,x) mix(C[int(clamp(floor(x),0.,float(N)-1.))].rgb,C[int(clamp(floor(x)+1.,0.,float(N)-1.))].rgb,smoothstep(.36,.64,fract(x)))
float cell3(vec3 p){p=fract(floor(p+.5)*.1031);p+=dot(p,p.zyx+31.32);return fract((p.x+p.y)*p.z);}   // no big factors here: neighbors must get the very same number, or seams show
float hash_s(vec2 p){vec3 q=fract(vec3(floor(p.xyx+.5))*.1031);q+=dot(q,q.yzx+33.33);return fract((q.x+q.y)*q.z);}
float grain3(vec3 p){vec3 i=floor(p);vec3 f=fract(p);f=f*f*(3.-2.*f);   // soft lumps in space, for things that turn and move
	return mix(mix(mix(cell3(i),cell3(i+vec3(1,0,0)),f.x),mix(cell3(i+vec3(0,1,0)),cell3(i+vec3(1,1,0)),f.x),f.y),mix(mix(cell3(i+vec3(0,0,1)),cell3(i+vec3(1,0,1)),f.x),mix(cell3(i+vec3(0,1,1)),cell3(i+vec3(1,1,1)),f.x),f.y),f.z);}
float melt(vec3 r,float y){return grain3(r*.42)*.40+grain3(r*1.1+3.)*.12+clamp(y/2.3,0.,1.)*.56;}   // figures fade from the feet up, in soft patches
#define RAMP(C,N,x) mix(C[int(clamp(floor(x),0.,float(N)-1.))].rgb,C[int(clamp(floor(x)+1.,0.,float(N)-1.))].rgb,ease(fract(x)))

// the engine brightens what light() writes once too often, this takes it back
vec3 tolin(vec3 c){return mix(pow((c+vec3(.055))/1.055,vec3(2.4)),c/12.92,lessThan(c,vec3(.04045)));}

const float BUMP=.5;const float OCC=.5;   // Dale, second test: half of the first
vec3 bump_(vec3 N,vec3 P,float h){if(hq<.5)return N;h*=BUMP;vec3 dx=dFdx(P);vec3 dy=dFdy(P);vec3 r1=cross(dy,N);vec3 r2=cross(N,dx);float d=dot(dx,r1);float hx=dFdx(h);float hy=dFdy(h);float m=.55*length(dx)*BUMP;hx=clamp(hx,-m,m);hy=clamp(hy,-m,m);return normalize(abs(d)*N-sign(d)*(hx*r1+hy*r2)+N*1e-9);}
vec4 cub_(sampler2D s,vec2 uv){if(hq<.5)return texture(s,uv);   // a picture read through a smooth curve instead of from point to point: no steps, no blocks
	vec2 z=vec2(textureSize(s,0));vec2 q=uv*z-.5;vec2 i=floor(q);vec2 f=q-i;vec2 g=1.-f;vec4 wx=vec4(g.x*g.x*g.x,4.-6.*f.x*f.x+3.*f.x*f.x*f.x,4.-6.*g.x*g.x+3.*g.x*g.x*g.x,f.x*f.x*f.x)/6.;vec4 wy=vec4(g.y*g.y*g.y,4.-6.*f.y*f.y+3.*f.y*f.y*f.y,4.-6.*g.y*g.y+3.*g.y*g.y*g.y,f.y*f.y*f.y)/6.;
	ivec2 b=ivec2(i)-1;ivec2 m=ivec2(z)-1;vec4 o=vec4(0.);for(int y=0;y<4;y++)for(int x=0;x<4;x++)o+=texelFetch(s,clamp(b+ivec2(x,y),ivec2(0),m),0)*wx[x]*wy[y];return o;}
global uniform vec3 cam_w;   // the eye of the world, figures in the menus have their own and get no lamps
global uniform vec4 env_lo : source_color;global uniform vec4 env_ho : source_color;global uniform vec4 env_hi : source_color;   // what the place around looks like: ground, horizon, above
global uniform vec4 moss_c : source_color;   // what grows on old stone here, a: how much
global uniform vec4 lamp0;global uniform vec4 lampc0;global uniform vec4 lamp1;global uniform vec4 lampc1;global uniform vec4 lamp2;global uniform vec4 lampc2;global uniform vec4 lamp3;global uniform vec4 lampc3;global uniform vec4 lamp4;global uniform vec4 lampc4;global uniform vec4 lamp5;global uniform vec4 lampc5;   // the nearest lamps: place and reach, color and strength
// physically based light: how a surface throws back the sun (GGX) and what it mirrors of the sky
float ggx_(float nh,float nl,float lh,float r){float a=r*r;float a2=a*a;float d=nh*nh*(a2-1.)+1.;return min(a2/(d*d)*.25/max(lh*lh*(r+.5),.05)*nl,14.);}
float fres_(float f0,float x){return f0+(1.-f0)*pow(clamp(1.-x,0.,1.),5.);}
vec3 env_(vec3 R,float r){   // a sky that is not there: bright above, warm at the horizon, dark land below; the rougher the more it runs together
	float w=mix(.05,.75,r);vec3 lo=env_lo.rgb;vec3 ho=env_ho.rgb;vec3 hi=env_hi.rgb;
	vec3 c=mix(lo,ho,smoothstep(-.12-w,.08+w,R.y));c=mix(c,hi,smoothstep(.12-w*.5,.60+w*.4,R.y));
	float b=smoothstep(.5+w,.95+w*.05,dot(R,normalize(vec3(-.75,.42,.30))));return c+vec3(1.,.95,.85)*b*(1.-r)*.24;}
vec3 lamp_(vec4 l,vec4 c,vec3 P,vec3 N,vec3 V,vec3 base,float r,float m){   // one lamp: a little light on the thing, and its glint
	if(c.a<.003)return vec3(0.);vec3 d=l.xyz-P;float q=length(d);float f=clamp(1.-q/l.w,0.,1.);if(f<=0.)return vec3(0.);f*=f;vec3 L=d/max(q,.05);vec3 H=normalize(L+V);
	float nl=max(dot(N,L),0.);float D=ggx_(max(dot(N,H),0.),nl,max(dot(L,H),0.),max(r,.22));float fl=.93+.07*sin(time_s*7.+l.x*3.)*sin(time_s*4.3+l.z);
	return c.rgb*c.a*f*fl*(base*(nl*.8+.12)*(1.-m*.55)+mix(vec3(.30*(1.-r*.75)),base*1.25+.1,m)*min(D,6.)*.55);}
vec3 lamps_(vec3 P,vec3 N,vec3 V,vec3 b,float r,float m){if(hq<.5)return vec3(0.);float k=1.-.80*smoothstep(.12,.52,dot(b,vec3(.30,.59,.11)));return k*(   // pale floors take less, or they would turn white
	lamp_(lamp0,lampc0,P,N,V,b,r,m)+lamp_(lamp1,lampc1,P,N,V,b,r,m)+lamp_(lamp2,lampc2,P,N,V,b,r,m)+lamp_(lamp3,lampc3,P,N,V,b,r,m)+lamp_(lamp4,lampc4,P,N,V,b,r,m)+lamp_(lamp5,lampc5,P,N,V,b,r,m));}
float caust(vec2 p,float t){   // light bent by the waves: thin bright lines that meet
	p=mod(p*.9,6.2832)-250.;vec2 i=p;float c=1.;
	for(int n=0;n<4;n++){float q=t*(1.-3.5/float(n+1));i=p+vec2(cos(q-i.x)+sin(q+i.y),sin(q-i.y)+cos(q+i.x));c+=1./length(vec2(p.x/(sin(i.x+q)/.005),p.y/(cos(i.y+q)/.005)));}
	c/=4.;c=1.17-pow(c,1.4);return pow(abs(c),5.5);}
