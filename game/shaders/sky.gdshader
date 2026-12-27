shader_type spatial;
render_mode unshaded, cull_disabled, shadows_disabled, ambient_light_disabled, fog_disabled, depth_draw_never;
#include "world.gdshaderinc"
uniform sampler2D tex : source_color, filter_nearest, repeat_enable;
uniform sampler2D texl : source_color, filter_linear, repeat_enable;
uniform sampler2D noisel : filter_linear, repeat_enable;
uniform vec4 void_c : source_color;
uniform vec4 void_2 : source_color;
uniform float sky=0.;       // 1 with a far view on top
uniform float hz=236.;      // row of the horizon in the picture
uniform float line_y=100.;  // screen row of the horizon
uniform vec2 scroll;        // drawn pixels
uniform float kind=0.;      // 0 plain, 1 drifting fog, 2 stars
void vertex(){POSITION=vec4(VERTEX.xy*2.,-0.99999,1.);}
void fragment(){
	vec2 p=FRAGCOORD.xy*px_k;if(soft<.5)p=floor(p);float b=bayer(p);vec3 c=void_c.rgb;
	if(kind>1.5){vec2 q=p+floor(scroll*.3);float n=texture(noisel,q/420.).r;c=mix(void_c.rgb,void_2.rgb,steps(clamp((n-.42)*3.,0.,1.),4.,b*.9)*.6);vec2 g=floor(q/11.);float h=hash2(g);if(h>.80){vec2 o=floor(vec2(fract(h*91.),fract(h*37.))*10.);float on=soft>.5?smoothstep(.95,.35,length(mod(q,11.)-o-.5)):(floor(mod(q,11.))==o?1.:0.);if(on>0.)c=mix(c,mix(vec3(.75,.8,1.),vec3(1.,.95,.75),fract(h*13.))*(.55+.45*sin(time_s*1.5+h*90.)),on);}}
	else if(kind>.5){vec2 q=p+floor(scroll*.45);float n=texture(noisel,(q*vec2(.5,1.2)+vec2(time_s*6.,0.))/300.).r*.6+texture(noisel,(q*vec2(.8,2.)+vec2(time_s*-9.,60.))/260.).a*.4;c=mix(void_c.rgb,void_2.rgb,steps(clamp((n-.36)*3.4,0.,1.),5.,b*.9));}
	if(sky>.5&&p.y<line_y+24.){ivec2 s=textureSize(tex,0);float y=hz-line_y+p.y;vec2 u=vec2(p.x+floor(scroll.x*.12)+float(s.x)*.5-480.,clamp(y,0.,float(s.y)-1.)+.5)/vec2(s);u.x+=.5/float(s.x);u.x=1.-abs(1.-mod(u.x,2.));vec3 k=soft>.5?textureLod(texl,u,0.).rgb:textureLod(tex,u,0.).rgb;if(p.y<line_y||kind<.5)c=k;else c=mix(k,c,soft>.5?smoothstep(0.,24.,p.y-line_y):(p.y-line_y)/24.>b?1.:0.);}
	ALBEDO=c;
}
