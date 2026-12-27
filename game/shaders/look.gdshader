shader_type spatial;
render_mode unshaded, cull_disabled, shadows_disabled, ambient_light_disabled, fog_disabled;
#include "world.gdshaderinc"
// roots, thorns, stones, silk and shards that come out of the ground. COLOR.a says how much a point shines by itself
uniform float g=0.;uniform float gone=0.;
varying vec3 n_;varying vec4 c_;varying float up;
void vertex(){
	float d=INSTANCE_CUSTOM.x;float s=INSTANCE_CUSTOM.y;float u=clamp((g*1.5-d)/max(1.5-d-.35,.2),0.,1.);
	VERTEX.x+=sin(VERTEX.y*4.+s*20.)*.05*(1.-u);VERTEX.y=VERTEX.y*u-.02;VERTEX.xz*=mix(.35,1.,u);
	up=VERTEX.y;n_=normalize((MODEL_MATRIX*vec4(NORMAL,0.)).xyz);c_=vec4(pow(COLOR.rgb,vec3(.86)),COLOR.a);
}
void fragment(){
	if(gone>.001&&dith(FRAGCOORD.xy)<gone)discard;
	float l=smoothstep(-.25,.75,dot(normalize(n_)*(dot(n_,vec3(0.,.6,.8))<0.?-1.:1.),normalize(vec3(-.45,.8,.45))));
	vec3 lit=c_.rgb*mix(shade_tint.rgb*.62,sun_tint.rgb*1.04,l);lit*=mix(.62,1.,clamp(up*3.,0.,1.));
	ALBEDO=mix(lit,c_.rgb*(.95+.25*l),c_.a);ALPHA=1.;
}
