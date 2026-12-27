shader_type canvas_item;
// the finish over the whole picture: a little more depth, cool shade and warm light, never on the menus
uniform vec4 cool : source_color=vec4(.42,.50,.72,1.);uniform vec4 warm : source_color=vec4(1.,.90,.70,1.);uniform float k=1.;uniform vec4 night=vec4(1.);   // the tint of the hour: a picture with its own shader does not get it by itself
void fragment(){vec3 c=texture(TEXTURE,UV).rgb;vec3 o=c;float l=dot(c,vec3(.30,.59,.11));
	c=mix(c,c*c*(3.-2.*c),.20);c=mix(vec3(dot(c,vec3(.30,.59,.11))),c,1.07);
	c*=mix(vec3(1.),cool.rgb/dot(cool.rgb,vec3(.30,.59,.11)),(1.-smoothstep(.0,.55,l))*.16);c*=mix(vec3(1.),warm.rgb/dot(warm.rgb,vec3(.30,.59,.11)),smoothstep(.40,.95,l)*.16);
	c=mix(c,1.-(1.-c)*(1.-c*.10),.5);COLOR=vec4(mix(o,c,k)*night.rgb,1.);}
