shader_type canvas_item;
// the finish over the whole picture: a little more depth, cool shade and warm light, never on the menus
uniform vec4 cool : source_color=vec4(.42,.50,.72,1.);uniform vec4 warm : source_color=vec4(1.,.90,.70,1.);uniform float k=1.;uniform vec4 night=vec4(1.);   // the tint of the hour: a picture with its own shader does not get it by itself
uniform float aa=0.;
float lu(vec3 c){return dot(c,vec3(.30,.59,.11));}
vec3 fx(sampler2D s,vec2 u,vec2 p){   // smooths steps along edges, leaves flat parts alone
	vec3 m=texture(s,u).rgb;if(aa<.5)return m;float M=lu(m);float a=lu(texture(s,u+p*vec2(-.5,-.5)).rgb);float b=lu(texture(s,u+p*vec2(.5,-.5)).rgb);float c=lu(texture(s,u+p*vec2(-.5,.5)).rgb);float d=lu(texture(s,u+p*vec2(.5,.5)).rgb);
	float lo=min(M,min(min(a,b),min(c,d)));float hi=max(M,max(max(a,b),max(c,d)));if(hi-lo<max(.035,hi*.09))return m;
	vec2 g=vec2(-((a+b)-(c+d)),(a+c)-(b+d));float r=max((a+b+c+d)*.03,.008);g=clamp(g/(min(abs(g.x),abs(g.y))+r),vec2(-8.),vec2(8.))*p;
	vec3 A=.5*(texture(s,u+g*(1./3.-.5)).rgb+texture(s,u+g*(2./3.-.5)).rgb);vec3 B=A*.5+.25*(texture(s,u-g*.5).rgb+texture(s,u+g*.5).rgb);float L=lu(B);return L<lo||L>hi?A:B;}
void fragment(){vec3 c=fx(TEXTURE,UV,TEXTURE_PIXEL_SIZE);vec3 o=c;float l=dot(c,vec3(.30,.59,.11));
	c=mix(c,c*c*(3.-2.*c),.20);c=mix(vec3(dot(c,vec3(.30,.59,.11))),c,1.07);
	c*=mix(vec3(1.),cool.rgb/dot(cool.rgb,vec3(.30,.59,.11)),(1.-smoothstep(.0,.55,l))*.16);c*=mix(vec3(1.),warm.rgb/dot(warm.rgb,vec3(.30,.59,.11)),smoothstep(.40,.95,l)*.16);
	c=mix(c,1.-(1.-c)*(1.-c*.10),.5);COLOR=vec4(mix(o,c,k)*night.rgb,1.);}
