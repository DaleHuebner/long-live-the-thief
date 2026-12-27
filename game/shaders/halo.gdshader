shader_type spatial;
render_mode unshaded, blend_add, cull_disabled, shadows_disabled, ambient_light_disabled, fog_disabled, depth_draw_never;
#include "world.gdshaderinc"
// the light around a candle wisp: a big soft flame that always faces the camera, or (flat) its light on the ground
uniform vec4 col : source_color=vec4(.3,.7,1.,1.);
uniform float flat_=0.;
uniform float gone=0.;
uniform float k=1.;
void vertex(){if(flat_<.5){float s=length(MODEL_MATRIX[0].xyz);MODELVIEW_MATRIX=VIEW_MATRIX*mat4(INV_VIEW_MATRIX[0]*s,INV_VIEW_MATRIX[1]*s,INV_VIEW_MATRIX[2]*s,MODEL_MATRIX[3]+INV_VIEW_MATRIX[2]*.25);}}
void fragment(){
	vec2 p=(UV-.5)*2.;float v=clamp(1.-length(p),0.,1.);v*=v*(.92+.08*sin(time_s*9.)*sin(time_s*5.3));float w=0.;
	if(flat_<.5){v*=.75;float y=-p.y+.12;   // up is plus. the flame: round below, a licking tip above
		float sway=.05*sin(time_s*8.+y*9.)*clamp(y*3.,0.,1.);float h=y>0.?y/.62:-y/.17;float wd=.20*sqrt(max(1.-h*h,0.))*(y>0.?1.-.55*h:1.);
		float f=smoothstep(0.,.055,wd-abs(p.x+sway));v+=f*.55;w=smoothstep(0.,.07,wd*.5-abs(p.x+sway))*step(y,.34)*.8;}
	v=steps(v,7.,bayer(FRAGCOORD.xy)*.95);ALBEDO=(col.rgb*v+vec3(w))*k*(1.-gone);
}
