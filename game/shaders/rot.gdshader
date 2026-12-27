shader_type spatial;
render_mode unshaded, cull_disabled, shadows_disabled, ambient_light_disabled, fog_disabled, depth_draw_never;
#include "world.gdshaderinc"
// ground that has died: black earth with cracks that glow a sick green, ragged at the edge
uniform sampler2D map : filter_linear;uniform float glow=0.;
varying vec3 w_;
float n2(vec2 p){vec2 i=floor(p);vec2 f=fract(p);f=f*f*(3.-2.*f);return mix(mix(hash2(i),hash2(i+vec2(1,0)),f.x),mix(hash2(i+vec2(0,1)),hash2(i+vec2(1,1)),f.x),f.y);}
void vertex(){w_=(MODEL_MATRIX*vec4(VERTEX,1.)).xyz;}
void fragment(){
	float v=texture(map,UV).r;if(v<.02)discard;
	float n=n2(w_.xz*2.1)*.6+n2(w_.xz*5.3)*.4;float a=smoothstep(.30,.52,v*1.15-n*.42);
	float cr=abs(n2(w_.xz*1.7+4.)-.5)+abs(n2(w_.xz*3.9)-.5)*.35;float vein=1.-smoothstep(.02,.085,cr);
	float edge=a*(1.-smoothstep(.52,.80,v*1.15-n*.42));float p=.65+.35*sin(time_s*2.2+w_.x*1.3+w_.z);
	vec3 c=mix(vec3(.075,.062,.055),vec3(.16,.13,.09),n);c=mix(c,vec3(.52,.86,.22),vein*(.62*p+.3*min(glow,1.)));c=mix(c,vec3(.42,.66,.18),edge*.42);c+=vec3(.25,.45,.08)*min(glow,1.)*(.35+.35*sin(time_s*18.))*n;
	ALBEDO=c;ALPHA=a*.93;
}
