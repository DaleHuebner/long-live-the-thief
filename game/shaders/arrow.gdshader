shader_type spatial;
// arrows on the ground, in front of attacks that move
render_mode unshaded, cull_disabled, shadows_disabled, ambient_light_disabled, fog_disabled, depth_draw_never;
instance uniform float al=1.;
varying vec3 c;
void vertex(){c=COLOR.rgb;}
void fragment(){ALBEDO=pow(c,vec3(2.2));ALPHA=al*.92;}
