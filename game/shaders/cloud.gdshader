shader_type spatial;
render_mode unshaded,shadows_disabled,ambient_light_disabled,fog_disabled;
// one ball of a big round cloud: three clean tones from above, glowing at the bottom while it is hot
uniform float heat=1.;
uniform float gone=0.;
varying vec3 n;
float dith(vec2 p){return fract(52.9829189*fract(dot(floor(p),vec2(.06711056,.00583715))));}
void vertex(){n=normalize((MODEL_MATRIX*vec4(NORMAL,0.)).xyz);}
void fragment(){
	if(gone>0.&&dith(FRAGCOORD.xy/2.)<gone)discard;
	float up=n.y*.75+n.x*-.25+n.z*.25;
	vec3 c=up>.45?vec3(.93,.80,.66):up>.0?vec3(.74,.55,.45):vec3(.50,.34,.34);
	vec3 h=up<-.15?vec3(1.,.95,.62):up<.25?vec3(1.,.70,.22):up<.62?vec3(.98,.42,.14):vec3(.80,.27,.14);
	c=mix(c,h,smoothstep(0.,1.,heat));
	ALBEDO=pow(c,vec3(2.2));
}
