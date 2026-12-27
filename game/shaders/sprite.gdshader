shader_type spatial;
render_mode world_vertex_coords, unshaded, cull_disabled, shadows_disabled, ambient_light_disabled, fog_disabled;
#include "world.gdshaderinc"
uniform sampler2D tex : source_color, filter_linear, repeat_disable;
uniform float see=1.;
uniform float shake=0.;
uniform vec4 glow : source_color=vec4(0.);
varying vec3 wpos;varying float basez;
void vertex(){   // COLOR.r sway amount, UV2: base x and z
	float t=time_s*1.3+UV2.x*.35+UV2.y*.2;
	float sw=sin(t)*COLOR.r*.055+shake*sin(time_s*60.)*COLOR.r*.06;VERTEX.x+=soft>.5?sw:floor(sw/px_m+.5)*px_m;
	wpos=VERTEX;basez=UV2.y;
	vec3 b=vec3(VERTEX.x,0.,UV2.y);VERTEX.y+=b.y;
}
void fragment(){
	vec4 c;if(soft>.5)c=cub_(tex,UV);else{ivec2 g=ivec2(floor(UV*vec2(textureSize(tex,0))*.5))*2;c=(texelFetch(tex,g,0)+texelFetch(tex,g+ivec2(1,0),0)+texelFetch(tex,g+ivec2(0,1),0)+texelFetch(tex,g+ivec2(1),0))*.25;}
	c.rgb/=max(c.a,.01);
	if(c.a<.5)discard;
	if(soft>.5&&grit>.01){vec2 e=1.6/vec2(textureSize(tex,0));vec4 a=texture(tex,UV+e)+texture(tex,UV-e)+texture(tex,UV+vec2(e.x,-e.y))+texture(tex,UV+vec2(-e.x,e.y));   // crisper leaves and cracks
		vec3 k=(c.rgb-a.rgb/max(a.a,.01))*grit;c.rgb=max(c.rgb+min(k,vec3(0.))*1.9+max(k,vec3(0.))*.9,c.rgb*.4);}
	if(hq>.5&&soft>.5){vec2 e=1./vec2(textureSize(tex,0));vec2 su=vec2(-.62,-.78);vec4 a=texture(tex,UV+su*e*2.2);vec4 b=texture(tex,UV-su*e*2.2);float la=dot(a.rgb,vec3(.33));float lb=dot(b.rgb,vec3(.33));   // leaves lit from the upper left
		float a1=texture(tex,UV+su*e*7.).a;float a2=texture(tex,UV+su*e*15.).a;float a3=texture(tex,UV+su*e*26.).a;float lf=smoothstep(.0,.10,max(c.g,c.r)-c.b)*step(.0,c.g-c.r*.8);
		c.rgb*=1.+clamp((lb-la)*.7,-.10,.10);float th=(1.-a1)*.5+(1.-a2)*.3+(1.-a3)*.2;c.rgb+=c.rgb*vec3(.27,.27,.04)*th*lf;c.rgb*=1.-.10*(1.-th)*(1.-smoothstep(.15,.5,dot(c.rgb,vec3(.33))));}   // the sun shines through the thin rim of a crown
	if(see>.5&&hide_k>.02&&basez>hero_pos.z+.35){
		float up=(wpos.y*.809-wpos.z*.5878)-(hero_pos.y*.809-hero_pos.z*.5878)-.75;vec2 d=vec2(wpos.x-hero_pos.x,up);
		float q=length(d*vec2(1.,.8));if(hole(q,FRAGCOORD.xy))discard;
	}
	ALBEDO=mix(mix(c.rgb*sun_tint.rgb,fog_col.rgb,fogf(vec3(wpos.x,0.,basez))),glow.rgb,glow.a);
}
