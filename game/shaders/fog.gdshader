shader_type canvas_item;
uniform float k=0.;uniform vec2 at=vec2(480.,270.);uniform float px=2.;uniform float hole=170.;uniform float t=0.;uniform vec4 col : source_color=vec4(.80,.85,.90,1.);
uniform sampler2D noise : filter_linear, repeat_enable;
global uniform float soft;
const float BY[16]=float[16](0.,8.,2.,10.,12.,4.,14.,6.,3.,11.,1.,9.,15.,7.,13.,5.);
void fragment(){vec2 p=FRAGCOORD.xy/px;if(soft<.5)p=floor(p);ivec2 i=ivec2(mod(p,4.));float b=(BY[i.y*4+i.x]+.5)/16.;float d=length((p-at)*vec2(1.,1.35));float n=texture(noise,p/420.+vec2(t*.012,t*.004)).r-.5;float a=clamp((d-hole+n*90.)/70.,0.,1.)*k*.97;if(soft<.5)a=floor(a*6.+b)/6.;COLOR=vec4(col.rgb+n*.12,a);}
