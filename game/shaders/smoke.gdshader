shader_type spatial;
render_mode unshaded,shadows_disabled,ambient_light_disabled,fog_disabled;
// one ball of the smoke that hides a ranged dash: three clean tones, lit from above, and holes that eat it up at the end
varying vec3 n;varying vec3 o;varying flat vec4 k;   // k: how far gone, seed, lighter or darker
float h3(vec3 p){return fract(sin(dot(p,vec3(12.99,78.23,37.72)))*43758.55);}
float n3(vec3 p){vec3 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);
	return mix(mix(mix(h3(i),h3(i+vec3(1,0,0)),f.x),mix(h3(i+vec3(0,1,0)),h3(i+vec3(1,1,0)),f.x),f.y),mix(mix(h3(i+vec3(0,0,1)),h3(i+vec3(1,0,1)),f.x),mix(h3(i+vec3(0,1,1)),h3(i+vec3(1,1,1)),f.x),f.y),f.z);}
void vertex(){k=INSTANCE_CUSTOM;o=NORMAL*1.7+k.y*40.;VERTEX+=NORMAL*(n3(o)-.5)*.38;n=normalize((MODEL_MATRIX*vec4(NORMAL,0.)).xyz);}
void fragment(){
	if(k.x>0.&&n3(o*1.5+7.)<k.x*1.1)discard;
	float up=n.y*.75-n.x*.25+n.z*.25+(n3(o*1.3)-.5)*.35+k.z;
	vec3 c=up>.52?vec3(.93,.92,.97):up>.08?vec3(.76,.74,.82):vec3(.56,.53,.64);
	ALBEDO=pow(c,vec3(2.2));
}
