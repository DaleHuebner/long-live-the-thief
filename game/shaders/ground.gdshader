shader_type spatial;
render_mode world_vertex_coords, ambient_light_disabled, specular_disabled, cull_back;
#include "world.gdshaderinc"
uniform sampler2D mask : filter_linear, repeat_disable;
uniform sampler2D noise : filter_nearest, repeat_enable;
uniform sampler2D deco : filter_linear, repeat_enable;   // soft blades of grass and pebbles
uniform sampler2D noisel : filter_linear, repeat_enable;
uniform vec4 g_col[5] : source_color;
uniform vec4 p_col[5] : source_color;
uniform vec4 w_col[5] : source_color;
uniform vec4 t_col[4] : source_color;
uniform vec4 b_col[3] : source_color;
uniform vec4 rim : source_color;
uniform vec4 bank : source_color=vec4(.79,.7,.48,1.);
uniform vec4 shade_c : source_color=vec4(.6,.64,.86,1.);
uniform vec2 size=vec2(100.);
uniform float cut=0.;      // 1: nothing outside the edge
uniform float tiles=0.;    // 1 stone tiles, 2 planks
uniform float seed=0.;
// streets and squares of the towns, laid in stone: red how far inside the paving, green how far inside the square
uniform sampler2D pavem : filter_linear, repeat_disable;
uniform vec4 pave=vec4(0.);       // which town, the middle of the square, how far the rings around it go
uniform vec4 s_col[5] : source_color;
uniform vec4 s_two : source_color;   // a second kind of stone
uniform vec4 joint : source_color;
varying vec3 wpos;varying vec3 col_l;varying vec3 col_d;varying vec3 n0;varying float glos;varying float wet;
void vertex(){wpos=VERTEX;}
int idx(float v,float n,float b,float d){return int(clamp(floor(v*(n-1.)+b*d+(1.-d)*.5),0.,n-1.));}
float edge_(float a,float v,float w){return smoothstep(a-w,a+w,v);}
// one stone: x how far to its edge in meters as seen, y its own number, z 0 at its upper edge to 1 at its lower edge
vec3 slab_(vec2 p,vec2 hs,float r,float h){vec2 q=(abs(p)-hs)*vec2(1.,.5878)+r;return vec3(r-length(max(q,0.))-min(max(q.x,q.y),0.),h,p.y/hs.y*.5+.5);}
vec3 rows_(vec2 w,float h,float l,float jit,float r){
	float k=floor(w.y/h);float x=w.x+hash2(vec2(k,7.))*l*5.;float i=floor(x/l);
	float a=(i+jit*(hash2(vec2(i,k))-.5))*l;float b=(i+1.+jit*(hash2(vec2(i+1.,k))-.5))*l;
	if(x<a){b=a;i-=1.;a=(i+jit*(hash2(vec2(i,k))-.5))*l;}else if(x>b){a=b;i+=1.;b=(i+1.+jit*(hash2(vec2(i+1.,k))-.5))*l;}
	return slab_(vec2(x-(a+b)*.5,w.y-(k+.5)*h),vec2((b-a)*.5,h*.5),r,hash2(vec2(i+.5,k+.3)));
}
vec3 rings_(vec2 q,float wd,float l,float fix,float r){   // stones laid around the middle, fix: every ring has the same number of them
	float rho=length(q);float i=floor(rho/wd);float n=fix>.5?fix:max(6.,round(6.2832*(i+.5)*wd/l));float t=atan(q.y,q.x)/6.2832*n+(fix>.5?0.:hash2(vec2(i,3.)));float k=floor(t);
	float hw=3.1416*(i+.5)*wd/n;vec2 p=vec2((t-k-.5)*2.*hw,(fract(rho/wd)-.5)*wd);vec3 o=slab_(p,vec2(hw,wd*.5),r,hash2(vec2(mod(k,n)+.5,i)));o.z=clamp(.5+(q.y>0.?1.:-1.)*p.y/wd,0.,1.);return o;
}
vec3 weave_(vec2 w,float s){   // three boards one way, three the other, like cloth
	vec2 c=floor(w/s);vec2 f=w/s-c;bool v=mod(c.x+c.y,2.)>.5;if(v)f=f.yx;float k=floor(f.y*3.);vec2 p=vec2((f.x-.5)*s,(fract(f.y*3.)-.5)*s/3.);vec2 hs=vec2(s*.5,s/6.);if(v){p=p.yx;hs=hs.yx;}
	return slab_(p,hs,.03,hash2(c*3.+k+(v?.4:.1)));
}
vec3 crazy_(vec2 w,float s){   // broken slabs of every shape
	vec2 q=w/s;vec2 c=floor(q);float a=9.;float b=9.;vec2 ca=c;vec2 pa=c;vec2 pb=c;
	for(int j=-1;j<2;j++)for(int i=-1;i<2;i++){vec2 g=c+vec2(float(i),float(j));vec2 o=g+.5+.8*(vec2(hash2(g),hash2(g+31.7))-.5);float d=dot(q-o,q-o);if(d<a){b=a;pb=pa;a=d;pa=o;ca=g;}else if(d<b){b=d;pb=o;}}
	return vec3(dot((pa+pb)*.5-q,normalize(pa-pb+vec2(1e-4)))*-s*.8,hash2(ca+.2),clamp(.5+(q.y-pa.y),0.,1.));
}
vec2 flagc_(float i,float k,vec2 z,float jit){return vec2((i+.5+.5*mod(k,2.)+(hash_s(vec2(i+40.,k+17.))-.5)*jit)*z.x,(k+.5+(hash_s(vec2(i+241.,k+133.))-.5)*jit*.9)*z.y);}
vec3 flag_(vec2 w,vec2 z,float jit,float rnd,vec3 hole){   // hand-laid stones: every one with its own outline, corners worn round where three of them meet
	float k0=floor(w.y/z.y);vec2 P[15];int n=0;int a=0;float best=1e9;vec2 id=vec2(0.);
	for(int y=-1;y<2;y++){float k=k0+float(y);float i0=floor(w.x/z.x-.5*mod(k,2.));for(int x=-2;x<3;x++){vec2 c=flagc_(i0+float(x),k,z,jit);if(distance(c,hole.xy)<hole.z)c=vec2(1e4);P[n]=c;vec2 d=(w-c)*vec2(z.y/z.x*1.25,1.);float q=dot(d,d);if(q<best){best=q;a=n;id=vec2(i0+float(x),k);}n++;}}
	float sum=0.;vec2 m=vec2(z.y/z.x*1.25,1.);for(int i=0;i<15;i++){if(i==a)continue;vec2 g=(P[i]-P[a])*m;float l=length(g);if(l>z.y*2.6)continue;vec2 nn=g/l;float d=dot((P[i]+P[a])*.5*m-w*m,nn);vec2 gr=nn*m;d/=length(gr*vec2(1.,1./.72));sum+=exp(-d/rnd);}   // distance to every neighbor, melted together
	return vec3(-log(max(sum,1e-9))*rnd,hash_s(id+vec2(77.,311.)),clamp(.5+(w.y-P[a].y)/z.y,0.,1.));
}
vec2 wob_(vec2 w,float k){return w+k*(vec2(grain3(vec3(w*1.7,3.)),grain3(vec3(w*1.7,11.)))-.5)+k*.35*(vec2(grain3(vec3(w*5.,6.)),grain3(vec3(w*5.,15.)))-.5);}   // nothing laid by hand is quite straight
vec3 hexa_(vec2 w,float s){
	vec2 r=vec2(1.,1.732);vec2 q=w/s;vec2 a=mod(q,r)-r*.5;vec2 b=mod(q-r*.5,r)-r*.5;vec2 g=dot(a,a)<dot(b,b)?a:b;vec2 id=q-g;vec2 e=abs(g);
	return vec3((.5-max(e.x,dot(e,normalize(r))))*s*.8,hash2(floor(id*2.+.5)),clamp(.5+g.y,0.,1.));
}
float star_(vec2 q,float r,float n,float m){float an=3.14159/n;float en=3.14159/m;vec2 acs=vec2(cos(an),sin(an));vec2 ecs=vec2(cos(en),sin(en));float bn=mod(atan(q.x,-q.y),2.*an)-an;q=length(q)*vec2(cos(bn),abs(sin(bn)));q-=r*acs;q+=ecs*clamp(-dot(q,ecs),0.,r*acs.y/ecs.y);return length(q)*sign(q.x);}
vec3 paved_(vec2 w,vec3 c,float dk,inout vec3 X){
	vec4 t=cub_(pavem,w/size+.5);float sd=(t.r-.502)*5.3;if(sd<-.3)return c;
	float sq=(t.g-.502)*5.3;vec2 dp=vec2(w.x,w.y*.5878)/px_m;vec4 n=texture(noisel,(dp+77.)/512.);float n1=texture(noisel,(dp+300.)/2100.).r;
	int K=int(pave.x+.5);vec2 q=w-pave.yz;float rho=length(q);float px=px_m*max(px_k,.6);
	if(K==1)sd+=(n1-.5)*.5;else if(K==4)sd+=(n1-.5)*.9;
	float rw=0.;float R=0.;vec3 hole=vec3(pave.yz,0.);   // the round middle ends on a whole ring, and the stones around it are laid up against it
	if(K==1){rw=length(wob_(q,.26));R=round(pave.w/.98)*.98;hole.z=R+.38;}else if(K==2){rw=length(wob_(q,.16));R=round(pave.w);hole.z=R+.42;}
	vec3 o;float two=0.;float jo=-1.;float glow=0.;float mossy=0.;float cw=.36;
	bool in_=sq>0.;
	if(K==1){o=in_?(rw<R?rings_(wob_(q,.26),.98,1.25,0.,.10):flag_(wob_(w,.16),vec2(1.75,1.25),.62,.045,hole)):flag_(wob_(w,.14),vec2(1.22,.92),.66,.045,vec3(0.));mossy=.9;two=in_&&rw<R&&mod(floor(rw/.98),3.)>1.5?1.:0.;}
	else if(K==2){o=in_?(rw<R?rings_(wob_(q,.16),1.0,1.5,0.,.07):flag_(wob_(w,.10),vec2(1.9,1.35),.46,.035,hole)):flag_(wob_(w,.10),vec2(1.5,1.0),.50,.035,vec3(0.));two=in_&&rw<R&&rw>R-1.?1.:0.;mossy=.25;}
	else if(K==3){o=in_?rings_(wob_(q,.05),1.3,1.,20.,.05):weave_(wob_(w,.05),1.5);two=in_&&mod(floor(rho/1.3),3.)>1.5?1.:0.;}
	else if(K==4){o=crazy_(w,in_?1.45:1.1);mossy=.5;}
	else if(K==5){o=in_?rings_(wob_(q,.05),1.24,1.,24.,.05):flag_(wob_(w,.08),vec2(1.7,1.15),.34,.03,vec3(0.));float s=mod(floor(atan(q.y,q.x)/6.2832*24.)+floor(rho/1.24),2.);two=in_?(rho<2.48?1.:s):0.;}
	else{o=hexa_(w,in_?1.5:1.15);if(in_){float s=star_(q,pave.w,5.,3.1);two=s<0.?1.:0.;o.x=min(o.x,abs(s)*.8);}glow=smoothstep(.93,.97,o.y);}
	if(in_&&R>0.&&rw>=R){o.x=min(o.x,(rw-R)*.8);}   // a real joint all the way around
	o.x=min(o.x,abs(sq)*.8);
	bool curb=sd<cw&&K!=4;
	if(curb){float f=fract(atan(t.a-.5,t.b-.5)/6.28318)*5.;float h=hash2(vec2(floor(f),3.));f=fract(f);jo=min(f,1.-f)*.88;o=vec3(min(min(f,1.-f)*1.1*.8,min(sd,cw-sd)*.8),h*.5+.35,.3);two=K==5||K==3?1.:two*0.;glow=0.;}
	float v=clamp(.50+(o.y-.5)*.62+(n1-.5)*.35+(n.a-.5)*.9*grit+(n.r-.5)*.25-dk*.55+(curb?.12:0.),0.,1.);
	vec3 s=RAMP(s_col,5,v*4.);if(two>.5)s=mix(s,s_two.rgb*(.72+.5*v),.72);
	float lw=max(.028,px*.75);float aw=px*.6;
	float up=(1.-smoothstep(lw,lw+px*2.2,o.x))*(1.-smoothstep(.25,.62,o.z));s=mix(s,s_col[4].rgb,up*(hq>.5?.20:.38));float lo=(1.-smoothstep(lw,lw+px*2.2,o.x))*smoothstep(.40,.75,o.z);s=mix(s,joint.rgb,lo*.28);
	vec3 gap=mix(joint.rgb,c,mossy*smoothstep(.35,.7,n1+(1.-clamp(sd*.5,0.,1.))*.3));
	s=mix(gap,s,smoothstep(lw-aw,lw+aw,o.x));
	if(glow>0.)s=mix(s,s_two.rgb,glow*(1.-smoothstep(.05,.11,abs(star_((w-floor(w/.01)*.01),.1,5.,3.))))*0.);
	float on=smoothstep(-.02,.06,sd);float bev=smoothstep(0.,.10,jo>=0.?jo:o.x);
	float hh=bev*.042+(o.y-.5)*.018*bev+((grain3(vec3(w.x*2.6,w.y*2.6,o.y*9.))-.5)*.034+(grain3(vec3(w.x*7.,w.y*7.,o.y*5.))-.5)*.010)*bev;X=mix(X,vec3(hh,(.22+.42*o.y+(grain3(vec3(w*2.1,o.y*7.))-.5)*.22)*bev,0.),on);
	{float gm=grain3(vec3(w*.9,3.));float gn=grain3(vec3(w*5.,9.));float ed_=1.-smoothstep(.02,.085,o.x+gn*.05-.025);s=mix(s,joint.rgb*1.05,ed_*smoothstep(.45,.75,gm)*.34);
	float near=1.-smoothstep(.3,2.6,sd);s=mix(s,moss_c.rgb*(.66+.5*gn),moss_c.a*ed_*smoothstep(.62-.22*near,.80-.18*near,grain3(vec3(w*.5,1.)))*.52);s*=1.+.06*(gm-.5);}   // a little dirt in the joints, moss mostly near the grass
	s*=mix(1.,.62+.38*smoothstep(0.,.16,o.x),.85*OCC);   // darker down in the joints
	float ea=px*.7;return mix(mix(c,rim.rgb,.85*smoothstep(-px*2.-ea,-px*2.+ea,sd)),s,smoothstep(-ea,ea,sd));
}
vec3 smooth_(vec2 w,float sd,vec4 m,inout vec3 X){   // soft patches instead of hard blots, and clean edges
	vec2 dp=vec2(w.x,w.y*.5878)/px_m;float o=seed*61.;
	vec2 d1=mat2(vec2(.80,.60),vec2(-.60,.80))*(dp+o);vec2 d2=mat2(vec2(.50,-.866),vec2(.866,.50))*(dp+o);   // turned, so that no straight blocks show
	float n1=texture(noisel,d1/2700.).r;float n2=texture(noisel,d2/1900.).r;float n3=texture(noisel,d2/700.).r;
	float dk=(1.-m.b)*.8;float far=cut<.5?clamp((sd-.2)/4.5,0.,1.):0.;
	float v=clamp(.47+(n1-.5)*1.15+(n2-.5)*.75+(n3-.5)*.18-dk*.62-far*.42,0.,1.);
	float rag=((texture(noisel,(d1+90.)/620.).r-.5)*.30+(texture(noisel,(d2+190.)/1500.).r-.5)*.24)*smoothstep(.0,.06,max(m.r,m.g));
	vec4 t=texture(noisel,(dp+.5+seed*37.)/512.);float fine=texture(noisel,(d1*1.9*FINE+31.)/512.).a-.5;   // the old roughness
	rag+=((t.a-.5)*.34+(t.r-.5)*.16)*grit*1.3*smoothstep(.0,.06,max(m.r,m.g));
	if(tiles>.5&&tiles<1.5)rag=0.;   // carpets have clean edges
	vec4 de=texture(deco,(dp+seed*37.)/512.);vec3 c;
	float lw=px_m*.6;float aw=px_m*.45;float hs=0.;
	if(tiles>1.5){vec2 q=vec2(w.x/2.4,w.y/.42);float r=floor(q.y);float h0=hash2(vec2(r,3.));q.x+=h0;vec2 f=fract(q);vec2 e=min(f,1.-f)*vec2(2.4,.42*.5878);float h=hash2(vec2(floor(q.x),r));
		float gr=texture(noisel,vec2(dp.x*.16+h*300.,dp.y+h*97.)/300.).a;v=.27+h*.34+(gr-.5)*(.55+.5*grit)+fine*.5*grit-dk*.5;hs=1.-smoothstep(lw-aw,lw+aw,min(e.x,e.y));}
	else if(tiles>.5){vec2 q=w/1.2;q.x+=mod(floor(q.y),2.)*.5;vec2 f=fract(q);vec2 e=min(f,1.-f)*1.2*vec2(1.,.5878);float h=hash2(floor(q));v=.34+h*.24+(n3-.5)*.35+((t.r-.5)*.9+fine*.6)*grit-dk*.5;
		v+=.09*(1.-smoothstep(px_m*1.5,px_m*2.4,f.y*1.2*.5878));hs=1.-smoothstep(lw-aw,lw+aw,min(e.x,e.y));}
	c=RAMP(g_col,5,clamp(v-hs*.30,0.,1.)*4.);
	if(tiles<.5&&grit>.01){float vo=clamp((t.r*.75+n1*.25-.5)*2.1+.46-dk*.62-far*.42+fine*.30,0.,1.);c=mix(c,HARD(g_col,5,vo*4.),grit);}
	if(tiles<.5)c=mix(c,RAMP(t_col,4,clamp(de.g/max(de.r,.02)*3.-(dk+far)*1.2,0.,3.)),de.r*(1.-smoothstep(.34,.44,m.r)));
	X=vec3(de.r*.02+(grain3(vec3(w*1.6,2.))-.5)*.05+(grain3(vec3(w*vec2(9.,4.),5.))-.5)*.005,.05+de.r*.10,0.);if(tiles>.5)X=vec3((1.-hs)*.035+(t.a-.5)*.012,.38,0.);
	float pa=m.r+rag;float aa=clamp(fwidth(pa)*.75,.002,.05);
	if(pa>.38&&m.r>.02){
		float pv=clamp(.52+(texture(noisel,(d2+377.)/1700.).r-.5)*.85+(n1-.5)*.5+(n3-.5)*.18-dk*.6,.06,.94);
		if(tiles>.5)pv=clamp(.45+(n3-.5)*.4-dk*.4,0.,1.);
		pv-=.16*(1.-smoothstep(.475,.60,pa));
		vec3 pc=RAMP(p_col,5,clamp(pv,0.,1.)*4.);
		if(grit>.01){float po=tiles>.5?.45+(t.a-.5)*.5-dk*.4:(t.a-.5)*1.9+.5-dk*.6;pc=mix(pc,HARD(p_col,5,clamp(po+fine*.30,0.,1.)*4.),grit);}
		if(tiles<.5)pc=mix(pc,RAMP(b_col,3,clamp(de.a/max(de.b,.02),0.,1.)*2.),de.b*.75*smoothstep(.55,.70,pa));
		c=mix(c,rim.rgb,edge_(.445,pa,aa)*.9);c=mix(c,pc,edge_(.472,pa,aa));if(tiles<.5)X=mix(X,vec3(de.b*.03+(grain3(vec3(w*3.,8.))-.5)*.05-.03,.06+de.b*.25,0.),edge_(.472,pa,aa));
	}
	float wa=m.g+rag*.6;float ab=clamp(fwidth(wa)*.75,.002,.05);
	if(wa>.36&&m.g>.02){
		vec2 q=vec2(dp.x+sin(dp.y*.05+time_s*.6)*5.,dp.y*2.1-time_s*7.);
		float f=texture(noisel,q/700.).r*.6+texture(noisel,vec2(dp.x+time_s*4.,dp.y*3.)/430.).a*.4;
		float wv=clamp(.22+(f-.30)*.95+(.5-clamp(wa,0.,.62))*-.5-.05*edge_(.52,wa,.02),0.,1.);
		vec3 wc=RAMP(w_col,5,wv*4.);
		float fl=texture(noisel,vec2(dp.x*.8+time_s*5.,dp.y*4.2-time_s*9.)/380.).a;wc=mix(wc,w_col[4].rgb,smoothstep(.66,.74,fl)*.55*smoothstep(.50,.56,wa));
		wc=mix(wc,w_col[4].rgb,.60*(1.-edge_(.500+.008*sin(time_s*1.6+dp.x*.05),wa,ab)));
		if(hq>.5){float deep=smoothstep(.50,.72,wa);vec2 cq=w*vec2(1.,1.)*1.9+vec2(sin(w.y*.8+time_s*.5)*.12,time_s*.10);float ca=caust(cq,time_s*.55+20.);float ca2=caust(cq*.62+7.,time_s*.42+3.);
		wc=mix(wc*1.06,wc*vec3(.62,.74,.86),deep*.65);wc+=vec3(.75,1.,.92)*(clamp(ca,0.,1.)*.60+clamp(ca2,0.,1.)*.30)*(1.-deep*.45);
		float h1=texture(noisel,(w*vec2(20.,30.)+vec2(time_s*8.,time_s*11.))/512.).a;float h2=texture(noisel,(w*vec2(28.,40.)-vec2(time_s*10.,time_s*5.))/512.).a;X=mix(X,vec3((h1+h2-1.)*.07,.1,1.),edge_(.475,wa,ab));}
		c=mix(c,rim.rgb*.8,edge_(.405,wa,ab));c=mix(c,bank.rgb,edge_(.44,wa,ab));c=mix(c,wc,edge_(.475,wa,ab));
	}
	if(pave.x>.5)c=paved_(w,c,dk,X);
	c*=1.+(texture(noisel,(d2*1.3*FINE+131.)/512.).a-.5+fine)*grit*.30*(1.-edge_(.475,m.g+rag*.6,.02)*step(.02,m.g));   // sand and dust
	if(cut>.5)c=mix(c,mix(p_col[4].rgb,c,.35),edge_(-.10,sd,px_m*.6));
	return c;
}
void fragment(){
	if(soft>.5){
		vec4 m0=cub_(mask,wpos.xz/size+.5);float s0=(.502-m0.a)*12.75;if(cut>.5&&s0>0.02)discard;
		vec3 X=vec3(0.);vec3 c0=mix(smooth_(wpos.xz,s0,m0,X),fog_col.rgb,fogf(wpos));n0=NORMAL;NORMAL=bump_(NORMAL,VERTEX,X.x);glos=X.y;wet=X.z;col_l=c0*sun_tint.rgb;col_d=c0*shade_c.rgb*.78*sun_tint.rgb;ALBEDO=vec3(1.);ROUGHNESS=1.;EMISSION=lamps_(wpos,mat3(INV_VIEW_MATRIX)*NORMAL,mat3(INV_VIEW_MATRIX)*VIEW,c0*.55,wet>.5?.24:clamp(.95-glos*.9,.34,1.),0.);
	}else{
	vec2 tx=floor(vec2(wpos.x,wpos.z*.5878)/px_m+.01);
	vec2 w=(tx+.5)*px_m;w.y/=.5878;
	vec4 m=texture(mask,w/size+.5);
	float sd=(.502-m.a)*12.75;
	if(cut>.5&&sd>0.02)discard;
	float b=bayer(tx);
	vec4 t=texture(noise,(tx+.5+seed*37.)/512.);
	float lo=texture(noisel,(tx+seed*91.)/2350.).r;
	float n=t.r*.75+lo*.25;
	float v=clamp((n-.5)*2.1+.46,0.,1.);
	float dk=(1.-m.b)*.8;
	float far=0.;
	if(cut<.5)far=clamp((sd-.2)/4.5,0.,1.);
	v=clamp(v-dk*.62-far*.42,0.,1.);
	float rag=(t.a-.5)*.34+(t.r-.5)*.16;
	float pa=m.r+rag*step(.02,m.r);
	vec3 c;int k;
	if(tiles>.5){
		float ln=0.;
		if(tiles<1.5){vec2 q=w/1.2;float s=mod(floor(q.y),2.)*.5;vec2 f=fract(vec2(q.x+s,q.y));ln=step(f.x,px_m/1.2)+step(f.y,px_m/1.2/.5878);float h=hash2(floor(vec2(q.x+s,q.y)));v=clamp(.30+h*.34+(t.r-.5)*.5-dk*.5,0.,1.);}
		else{vec2 q=vec2(w.x/2.4,w.y/.42);float r=floor(q.y);float h0=hash2(vec2(r,3.));vec2 f=vec2(fract(q.x+h0),fract(q.y));ln=step(f.x,px_m/2.4)+step(f.y,px_m/.42/.5878);float h=hash2(vec2(floor(q.x+h0),r));v=clamp(.25+h*.45+(texture(noise,vec2(tx.x*.22,tx.y)/512.).a-.5)*.5-dk*.5,0.,1.);}
		if(ln>.5)v=max(v-.38,0.);
	}
	k=idx(v,5.,b,.35);c=g_col[k].rgb;
	if(tiles<.5){float q=floor(t.g*255./60.+.5);if(q>.5&&m.r<.42){c=t_col[int(clamp(q-(dk>.3?1.:0.)-(far>.4?1.:0.),0.,3.))].rgb;}}
	if(pa>.44&&m.r>.02){
		if(pa<.475)c=rim.rgb;
		else{float pv=clamp((t.a-.5)*1.9+.5-dk*.6,0.,1.);
			if(tiles>.5){vec2 q=w/1.2;pv=clamp(.4+(t.a-.5)*.5-dk*.4,0.,1.);}
			c=p_col[idx(pv,5.,b,.3)].rgb;float q=floor(t.b*255./60.+.5);if(q>.5&&tiles<.5)c=b_col[int(q)-1].rgb;}
	}
	float wa=m.g+rag*.5*step(.02,m.g);
	if(wa>.40){
		if(wa<.44)c=rim.rgb*.8;
		else if(wa<.475)c=bank.rgb;
		else{
			vec2 q=vec2(tx.x+sin(tx.y*.06+time_s*.6)*5.,tx.y*2.2-floor(time_s*7.));
			float f=texture(noise,q/512.).r*.6+texture(noisel,vec2(tx.x+floor(time_s*4.),tx.y*3.)/330.).a*.4;
			float wv=clamp(.20+(f-.30)*1.05+(.5-clamp(wa,0.,.62))*-.5,0.,1.);
			wv-=(wa<.52?.0:.05);k=idx(wv,5.,b,.28);c=w_col[k].rgb;
			if(wa<.50)c=mix(c,w_col[4].rgb,.55);
			float gl=texture(noise,(vec2(tx.x*.5,tx.y)+vec2(11.,floor(time_s*3.)*7.))/512.).b;if(gl>.6&&f>.52)c=w_col[4].rgb;
		}
	}
	if(pave.x>.5){vec3 X=vec3(0.);c=paved_(w,c,dk,X);}
	if(cut>.5&&sd>-.10)c=mix(p_col[4].rgb,c,.35);
	c=mix(c,fog_col.rgb,fogf(wpos));
	col_l=c*sun_tint.rgb;col_d=c*shade_c.rgb*.78*sun_tint.rgb;
	ALBEDO=vec3(1.);ROUGHNESS=1.;}
}
void light(){
	if(LIGHT_IS_DIRECTIONAL){float s=soft>.5?smoothstep(.15,.85,ATTENUATION):step(.45,ATTENUATION);
		float d=dot(NORMAL,LIGHT)-dot(n0,LIGHT);vec3 c=mix(col_d*(1.+.45*d),col_l*(1.+clamp(d,-.6,.35)*1.15),s);
		if(hq>.5){vec3 h=normalize(LIGHT+VIEW);float nh=max(dot(NORMAL,h),0.);float nl=max(dot(NORMAL,LIGHT),0.);float lh=max(dot(LIGHT,h),0.);float nv=max(dot(NORMAL,VIEW),0.);float ro=wet>.5?.16:clamp(1.02-glos*.9,.42,1.);float sp=s*ggx_(nh,nl,lh,ro)*(wet>.5?.07:.34*glos);
		vec3 ev=env_(mat3(INV_VIEW_MATRIX)*reflect(-VIEW,NORMAL),ro)*(.55+.45*s)*sun_tint.rgb;c=mix(c,ev,wet>.5?fres_(.14,nv)*.9:fres_(.14,nv)*(1.-ro)*1.1*smoothstep(.08,.45,glos));
		c+=vec3(1.,.94,.80)*sp*sun_tint.rgb;}
		DIFFUSE_LIGHT+=tolin(c);}
}
