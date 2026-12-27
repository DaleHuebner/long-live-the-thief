shader_type spatial;
render_mode unshaded, blend_mul, cull_disabled, depth_test_disabled, depth_draw_never, shadows_disabled, ambient_light_disabled, fog_disabled;
// over the whole picture: soft shade where things meet (ambient occlusion), and light that spills out of whatever shines
uniform sampler2D dep : hint_depth_texture, filter_nearest, repeat_disable;
uniform float occ=.5;uniform float px=.02;
void vertex(){POSITION=vec4(VERTEX.xy*2.,0.,1.);}
float zz(vec2 u,mat4 I){float d=texture(dep,u).r;
	#if CURRENT_RENDERER == RENDERER_COMPATIBILITY
	vec3 n=vec3(u,d)*2.-1.;
	#else
	vec3 n=vec3(u*2.-1.,d);
	#endif
	vec4 v=I*vec4(n,1.);return v.z/v.w;}
void fragment(){
	vec2 u=SCREEN_UV;vec3 c=vec3(1.);vec2 p=1./VIEWPORT_SIZE;
	float z=zz(u,INV_PROJECTION_MATRIX);vec2 e=p*2.;float a1=zz(u+vec2(e.x,0.),INV_PROJECTION_MATRIX)-z;float a2=z-zz(u-vec2(e.x,0.),INV_PROJECTION_MATRIX);float b1=zz(u+vec2(0.,e.y),INV_PROJECTION_MATRIX)-z;float b2=z-zz(u-vec2(0.,e.y),INV_PROJECTION_MATRIX);
	vec2 gr=vec2(abs(a1)<abs(a2)?a1:a2,abs(b1)<abs(b2)?b1:b2)*.5;gr=clamp(gr,vec2(-2.*px),vec2(2.*px));
	float sl=1.376*px;   // how much the flat ground rises per point upward, seen from the camera
	float a=0.;float j=fract(52.98*fract(dot(floor(FRAGCOORD.xy),vec2(.0671,.00584))))*6.283;
	for(int i=0;i<20;i++){float fi=float(i)+.5;float r=sqrt(fi/20.)*.62/px;float t=fi*2.399+j;vec2 o=vec2(cos(t),sin(t))*r;
		float dz=zz(u+o*p,INV_PROJECTION_MATRIX)-z;float want=dot(o,gr);dz-=want;
		a+=smoothstep(.06,.34,dz)*(1.-smoothstep(.7,1.5,dz));}
	a/=20.;c*=mix(vec3(1.),vec3(.40,.38,.55),clamp(a*1.55,0.,.85)*occ);
	ALBEDO=c;
}
