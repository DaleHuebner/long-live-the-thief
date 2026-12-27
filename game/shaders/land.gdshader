shader_type canvas_item;
render_mode unshaded;
// the big map: the painted land, with moving water, clouds and lights. What you have not reached yet is gray and under clouds
uniform sampler2D map : filter_linear_mipmap, repeat_disable;
uniform sampler2D mask : filter_linear, repeat_disable;     // three under each other: areas 1 2 3, areas 4 5 6, water and lights
uniform sampler2D cloud : filter_linear_mipmap, repeat_enable;
uniform vec4 view=vec4(0.,0.,1.,1.);                         // what is shown: corner and size
uniform vec3 known1;uniform vec3 known2;                     // 1 for areas you have reached
uniform vec3 lit1;uniform vec3 lit2;                         // the area that is picked
uniform float only=0.;                                       // 1: the others step back
uniform vec4 mist[18];uniform int mists=0;                   // places that keep their secret: middle, size
uniform float t=0.;
vec3 part(vec2 q,float i){return texture(mask,vec2(q.x,(i+clamp(q.y,.004,.996))/3.)).rgb;}
void fragment(){
	vec2 u=view.xy+UV*view.zw;vec2 q=clamp(u,vec2(.002),vec2(.998));vec3 a=part(q,0.);vec3 b=part(q,1.);vec3 w=part(q,2.);vec2 far=max(-u,u-1.);float off=smoothstep(0.,.012,max(far.x,far.y));w=mix(w,vec3(1.,0.,0.),off);
	q+=w.r*vec2(sin(u.y*160.+t*1.7),cos(u.x*150.+t*1.3))*.0007;vec3 c=mix(texture(map,q).rgb,vec3(.050,.155,.270),off);
	float kn=clamp(dot(a,known1)+dot(b,known2),0.,1.);float pick=clamp(dot(a,lit1)+dot(b,lit2),0.,1.);
	float s=texture(cloud,u*vec2(5.,3.2)+vec2(t*.013,t*.006)).r-texture(cloud,u*vec2(6.,4.)+vec2(-t*.011,t*.009)).g;
	float s2=texture(cloud,u*vec2(2.1,1.4)+vec2(-t*.010,t*.004)).g;c+=vec3(.20,.46,.55)*w.r*(1.-smoothstep(.0,.11,abs(s)))*.34*smoothstep(.35,.75,s2);
	float h=fract(sin(dot(floor(u*vec2(60.,39.)),vec2(12.99,78.23)))*43758.5);float fl=.5+.5*sin(t*(3.+3.*h)+h*40.)*sin(t*1.9+h*17.);c+=(c*.55+vec3(.12,.09,.04))*w.g*fl;
	float n=texture(cloud,u*vec2(1.5,.98)+vec2(t*.0060,t*.0021)).r;float n2=texture(cloud,(u-vec2(.012,-.03))*vec2(1.5,.98)+vec2(t*.0060,t*.0021)).r;
	c*=1.-.26*smoothstep(.56,.80,n2);c=mix(c,vec3(.93,.95,1.),.34*smoothstep(.60,.90,n));
	c*=1.+.22*pick*(1.-only);c=mix(c,c*vec3(.42,.42,.50),only*(1.-pick)*(1.-.6*w.r));
	float d=texture(cloud,u*vec2(2.6,1.7)+vec2(-t*.009,t*.003)).r*.6+texture(cloud,u*vec2(4.6,3.)+vec2(t*.012,-t*.004)).g*.4;
	float g=dot(c,vec3(.3,.55,.15));vec3 f=mix(vec3(g)*vec3(.70,.73,.82),vec3(.46,.48,.55)*(.55+.95*d),.50+.42*smoothstep(.34,.66,d));c=mix(c,f,(1.-kn)*(1.-w.r));
	for(int i=0;i<mists;i++){vec2 o=(u-mist[i].xy)*vec2(1.,.65);float r=length(o)/mist[i].z;if(r<1.7){float an=.5*t+r*2.5;vec2 sw=mat2(vec2(cos(an*.3),sin(an*.3)),vec2(-sin(an*.3),cos(an*.3)))*o;
		float e=texture(cloud,sw*9.+mist[i].xy*3.).r;float k=1.-smoothstep(.62,1.12,r+(e-.5)*.75);c=mix(c,mix(vec3(.13,.11,.19),vec3(.44,.42,.56),e*e*1.3),k*.985*kn);}}
	COLOR=vec4(c,1.);
}
