extends RefCounted
## All enemies, minibosses and bosses. Moves are data: k shape, s body move, w warning, h strike time, r rest, m times the basic hit, p share of health.
const A1:={"k":"arc","s":"melee","w":.55,"h":.16,"r":.5,"m":1.,"rad":2.1,"ang":100}
func arc(o:={})->Dictionary:return A1.merged(o,true)
func bolt(o:={})->Dictionary:return {"k":"bolt","s":"cast","w":.6,"h":.12,"r":.5,"m":1.,"spd":7.5,"n":1,"spread":0.,"sz":.32,"col":"ffd070","rng":8.4,"min":2.6}.merged(o,true)
func circ(o:={})->Dictionary:return {"k":"circ","s":"slam","w":1.,"h":.14,"r":.6,"m":1.,"rad":2.6,"at":"you","n":1,"gap":.3,"rng":9.}.merged(o,true)
func line(o:={})->Dictionary:return {"k":"line","s":"cast","w":1.,"h":.14,"r":.6,"m":1.,"len":12.,"wid":1.6,"rng":11.}.merged(o,true)
func foe(n:String,a:int,c:String,un:bool,o:={})->Dictionary:return {"n":n,"a":a,"c":c,"u":un,"spd":4.2,"r":.55,"h":1.7,"near":1.5 if c=="melee" else 5.6,"atk":[arc()],"big":{}}.merged(o,true)
func boss(n:String,a:int,c:String,mini:bool,o:={})->Dictionary:return {"n":n,"a":a,"c":c,"u":true,"boss":not mini,"mini":mini,"spd":4.4,"r":1.2,"h":3.4,"near":2.4 if c=="melee" else 5.5,"atk":[arc({"rad":3.2,"w":.6})],"mech":[]}.merged(o,true)
func table()->Dictionary:
	return {
"briar-boar":foe("Briar Boar",1,"melee",false,{"r":.7,"h":1.4,"atk":[arc({"w":.7,"rad":2.2,"ang":95})]}),
"thorn-slinger":foe("Thorn Slinger",1,"ranged",false,{"h":1.8,"atk":[bolt({"s":"throw","w":.7,"prop":"p_thorn","spd":7.,"col":"9ccc62","bend":15.})]}),
"candle-wisp":foe("Candle Wisp",1,"magic",false,{"h":1.7,"spd":3.4,"atk":[bolt({"w":1.05,"spd":6.5,"sz":.26,"col":"ff3b30"})]}),
"goldhorn-ram":foe("Goldhorn Ram",1,"melee",true,{"r":.8,"h":1.8,"near":4.6,"atk":[{"k":"charge","s":"charge","w":.8,"h":.55,"r":.6,"m":1.,"len":7.,"wid":1.5,"rng":6.5}],"first":1.5}),
"mossback-toad":foe("Mossback Toad",1,"magic",true,{"r":.9,"h":1.7,"near":4.8,"atk":[bolt({"s":"shoot","w":.8,"spd":4.2,"sz":.55,"col":"8fd8c0"})],"regrow":.03}),
"ridge-bear":foe("Ridge Bear",2,"melee",false,{"r":.95,"h":2.2,"atk":[arc({"s":"melee","w":.6,"m":.5,"n":2,"gap":.42,"r":.55,"rad":2.6,"ang":112,"claws":22.})]}),
"crag-spitter":foe("Crag Spitter",2,"ranged",false,{"h":1.6,"atk":[bolt({"s":"shoot","w":.7,"prop":"p_rock","n":3,"spread":16.,"m":.34,"spd":7.})]}),
"fog-caller":foe("Fog Caller",2,"magic",false,{"h":2.,"atk":[bolt({"w":.8,"col":"c8d8f0","sz":.4,"fx":"haze"})]}),
"bloodmane-wolf":foe("Bloodmane Wolf",2,"melee",true,{"r":.7,"h":1.7,"spd":4.6,"near":4.4,"atk":[{"k":"leap","s":"leap","w":.6,"h":.38,"r":.35,"m":.5,"rad":1.6,"rng":6.},arc({"w":.4,"rad":2.1})],"rush":.3}),
"quillback":foe("Quillback",2,"ranged",true,{"r":.8,"h":1.5,"near":4.6,"atk":[bolt({"s":"spin","w":.8,"prop":"p_quill","n":7,"spread":84.,"spd":8.,"min":0.,"gaps":true})],"thorns":.15}),
"tungsten-golem":foe("Tungsten Golem",3,"melee",false,{"r":.95,"h":2.4,"spd":3.6,"atk":[arc({"rad":2.4}),arc({"rad":2.4}),circ({"at":"self","w":1.1,"m":2.,"rad":3.2,"s":"slam","rng":2.6})]}),
"cave-wyvern":foe("Cave Wyvern",3,"ranged",false,{"r":.8,"h":2.2,"atk":[bolt({"s":"shoot","col":"9fe0ff"}),bolt({"s":"shoot","col":"9fe0ff"}),{"k":"leap","s":"leap","w":.85,"h":.45,"r":.6,"m":2.,"rad":2.,"rng":8.}]}),
"silkweaver":foe("Silkweaver",3,"magic",false,{"r":.8,"h":1.5,"atk":[bolt({"w":.8,"spd":6.,"m":.4,"col":"e8f4ff","sz":.45,"fx":"hold","holdt":1.3}),bolt({"w":.7,"col":"70d8ff"})]}),
"boulderback":foe("Boulderback",3,"melee",true,{"r":1.,"h":1.8,"near":5.,"atk":[{"k":"charge","s":"spin","w":.9,"h":.6,"r":.5,"m":.7,"len":8.,"wid":2.,"back":true,"rng":7.}],"skin":.25}),
"twinfang-serpent":foe("Twinfang Serpent",3,"ranged",true,{"r":.7,"h":1.9,"near":3.4,"atk":[bolt({"s":"shoot","col":"b8f070","min":0.}),arc({"rad":2.6,"rng":2.6}),bolt({"s":"shoot","col":"b8f070","w":1.,"twice":true,"glow":true,"min":0.})]}),
"voidsteel-knight":foe("Voidsteel Knight",4,"melee",false,{"r":.75,"h":2.1,"atk":[arc({"rad":2.4}),{"k":"guard","s":"guard","w":.3,"h":1.5,"r":.3,"m":2.,"rng":4.}]}),
"shadow-stalker":foe("Shadow Stalker",4,"ranged",false,{"h":1.9,"atk":[bolt({"s":"throw","col":"a88cf0","prop":"p_quill"}),bolt({"s":"throw","col":"a88cf0","prop":"p_quill"}),{"k":"vanish","s":"melee","w":1.3,"h":.14,"r":.6,"m":3.,"rad":2.2,"ang":110,"rng":10.}]}),
"ghostwood-witch":foe("Ghostwood Witch",4,"magic",false,{"h":2.1,"atk":[bolt({"col":"b880ff"}),bolt({"col":"60ffb0","sz":.42,"w":.95,"fx":"curse"})]}),
"blinkshade":foe("Blinkshade",4,"ranged",true,{"h":1.9,"spd":4.8,"atk":[bolt({"col":"ff9af0","m":.4,"fx":"mark"}),bolt({"col":"ffd0ff","m":1.,"marked":2.,"spd":9.})],"phase":4}),
"soul-leech":foe("Soul Leech",4,"magic",true,{"r":.8,"h":1.4,"near":4.,"atk":[{"k":"siphon","s":"cast","w":.7,"h":2.2,"r":.6,"m":.3,"ticks":4,"brk":6.2,"rng":6.},bolt({"col":"a0f0e0"})],"drain":.5}),
"aether-sentinel":foe("Aether Sentinel",5,"melee",false,{"r":.85,"h":2.4,"atk":[arc({"rad":2.5})],"big":circ({"at":"front","s":"slam","w":1.6,"p":.25,"m":0.,"rad":3.,"rng":3.4})}),
"sunscale-drake":foe("Sunscale Drake",5,"ranged",false,{"r":.95,"h":2.,"atk":[bolt({"s":"shoot","col":"ffd23e"})],"big":{"k":"beam","s":"shoot","w":1.1,"h":1.7,"r":.6,"p":.20,"m":0.,"len":10.,"wid":1.1,"sweep":100.,"rng":8.}}),
"ember-oracle":foe("Ember Oracle",5,"magic",false,{"h":2.1,"atk":[bolt({"col":"ff8a3c"})],"big":{"k":"rings","s":"cast","w":.9,"h":.2,"r":1.4,"n":3,"gap":.75,"p":.10,"m":0.,"rad":9.,"rng":7.}}),
"glowbark-titan":foe("Glowbark Titan",5,"melee",true,{"r":1.1,"h":2.9,"atk":[arc({"rad":2.9})],"big":circ({"at":"you","s":"slam","w":1.4,"p":.30,"m":0.,"rad":2.8,"pin":.8,"rng":7.}),"barrier":true}),
"dawn-phoenix":foe("Dawn Phoenix",5,"magic",true,{"r":.9,"h":2.2,"atk":[bolt({"s":"shoot","col":"ffb040"})],"big":{"k":"leap","s":"leap","w":1.3,"h":.45,"r":.7,"p":.30,"m":0.,"rad":2.6,"rng":9.},"rebirth":.3}),
"starmetal-colossus":foe("Starmetal Colossus",6,"melee",false,{"r":1.05,"h":2.7,"atk":[arc({"rad":2.8})],"big":circ({"at":"self","s":"slam","w":1.7,"p":.40,"m":0.,"rad":4.2,"pull":3.,"rng":7.})}),
"comet-archer":foe("Comet Archer",6,"ranged",false,{"h":2.,"atk":[bolt({"s":"shoot","prop":"p_arrow","spd":9.})],"big":circ({"at":"you","s":"shoot","w":1.1,"p":.10,"m":0.,"rad":1.9,"n":5,"gap":.42,"rng":9.,"star":true})}),
"nebula-seer":foe("Nebula Seer",6,"magic",false,{"h":2.1,"atk":[bolt({"col":"e080ff"})],"big":{"k":"collapse","s":"cast","w":6.,"h":.2,"r":.8,"p":.50,"m":0.,"hits":3,"rng":9.}}),
"supernova-hawk":foe("Supernova Hawk",6,"ranged",true,{"r":.9,"h":2.2,"atk":[bolt({"s":"shoot","col":"fff0b0"})],"big":{"k":"safe","s":"roar","w":2.2,"h":.2,"r":.8,"p":.50,"m":0.,"rad":2.2,"rng":9.},"fuse":.20}),
"starscale-wyrm":foe("Starscale Wyrm",6,"magic",true,{"r":1.,"h":2.4,"atk":[bolt({"s":"shoot","col":"a9b0f6"})],"big":circ({"at":"track","s":"roar","w":1.3,"p":.20,"m":0.,"rad":2.,"n":3,"gap":.8,"rng":9.,"star":true}),"rising":.10}),
# ---- minibosses and bosses
"old-briarback":boss("Old Briarback",1,"melee",true,{"r":1.5,"h":2.6,"atk":[arc({"rad":3.2,"ang":110,"w":.65}),{"k":"charge","s":"charge","w":.9,"h":.6,"r":.7,"m":1.,"len":9.,"wid":2.4,"rng":9.,"min":3.5}],"mech":["rootring"]}),
"thistle-queen":boss("The Thistle Queen",1,"ranged",true,{"r":.9,"h":3.,"atk":[bolt({"s":"shoot","prop":"p_thorn","n":3,"spread":26.,"w":.65,"m":.7,"rng":11.}),bolt({"s":"shoot","prop":"p_thorn","n":1,"w":.5,"spd":10.,"rng":11.})],"mech":["thornline"]}),
"hollow-stag":boss("The Hollow Stag",1,"magic",false,{"r":1.4,"h":4.,"near":5.,"atk":[bolt({"s":"cast","n":3,"spread":30.,"col":"9fe06a","m":.6,"rng":12.,"patch":"poison"}),{"k":"charge","s":"charge","w":.9,"h":.6,"r":.6,"m":1.,"len":10.,"wid":2.2,"rng":9.,"min":3.}],"mech":["ringline"]}),
"cragjaw":boss("Cragjaw",2,"ranged",true,{"r":1.5,"h":2.8,"atk":[bolt({"s":"shoot","prop":"p_rock","n":3,"spread":24.,"m":.6,"rng":12.}),arc({"rad":3.2,"rng":3.4})],"mech":["rocks"]}),
"mist-widow":boss("The Mist Widow",2,"magic",true,{"r":.9,"h":3.2,"atk":[bolt({"col":"d8e8ff","n":2,"spread":18.,"m":.7,"rng":11.}),bolt({"col":"d8e8ff","spd":5.,"sz":.6,"rng":11.})],"mech":["fog"]}),
"gravelmane":boss("Gravelmane, the Ridge King",2,"melee",false,{"r":1.7,"h":3.4,"atk":[arc({"rad":3.6,"ang":120}),{"k":"leap","s":"leap","w":.8,"h":.45,"r":.6,"m":1.,"rad":2.8,"rng":11.,"min":4.,"after":"ice"}],"mech":["fogrocks"]}),
"loom-mother":boss("The Loom Mother",3,"magic",true,{"r":1.6,"h":3.,"atk":[bolt({"col":"e8f4ff","n":3,"spread":34.,"m":.7,"rng":12.}),circ({"at":"you","s":"cast","w":1.,"rad":2.2,"rng":12.}),bolt({"col":"e8f4ff","spd":6.,"sz":.5,"m":.5,"fx":"hold","holdt":.7,"rng":12.})],"tough":1.6,"mech":["threads","tether"]}),
"tungsten-warden":boss("The Tungsten Warden",3,"melee",true,{"tough":1.4,"r":1.4,"h":3.8,"spd":3.8,"atk":[arc({"rad":3.6,"ang":120,"w":.7}),circ({"at":"front","s":"slam","w":.95,"rad":2.8,"rng":4.6})],"mech":["wave"]}),
"skyrend":boss("Skyrend, the Great Wyvern",3,"ranged",false,{"r":1.8,"h":4.2,"atk":[bolt({"s":"shoot","n":3,"spread":26.,"col":"ff8a3c","sz":.42,"m":.6,"rng":13.,"patch":"fire"}),{"k":"leap","s":"leap","w":.9,"h":.5,"r":.7,"m":1.,"rad":2.8,"rng":13.,"min":4.,"after":"fire"}],"mech":["sky"]}),
"captain-nullblade":boss("Captain Nullblade",4,"melee",true,{"r":.9,"h":2.6,"spd":4.8,"yield":true,"atk":[arc({"rad":3.,"ang":110,"w":.5}),arc({"rad":3.,"ang":110,"w":.45,"n":2,"gap":.35,"m":.6}),{"k":"charge","s":"charge","w":.7,"h":.4,"r":.5,"m":1.,"len":8.,"wid":1.8,"rng":9.,"min":3.}],"mech":["riposte"]}),
"pale-hunter":boss("The Pale Hunter",4,"ranged",true,{"r":.9,"h":3.,"atk":[bolt({"s":"shoot","prop":"p_arrow","spd":10.,"rng":13.}),bolt({"s":"shoot","prop":"p_arrow","spd":9.,"n":3,"spread":22.,"m":.7,"rng":13.})],"mech":["copies"]}),
"void-regent":boss("Alden, the Void Regent",4,"magic",false,{"r":1.,"h":3.4,"atk":[bolt({"col":"b880ff","n":3,"spread":30.,"m":.7,"rng":13.}),circ({"at":"you","s":"cast","w":1.,"rad":2.2,"m":.8,"rng":13.,"jump":true}),line({"rng":13.})],"mech":["falsecopies"]}),
"sunspear":boss("Sunspear",5,"ranged",true,{"tough":1.4,"r":1.,"h":3.2,"atk":[bolt({"s":"throw","col":"ffe08a","spd":10.,"rng":13.}),line({"s":"throw","w":.9,"wid":1.3,"rng":13.})],"mech":["beam"]}),
"emberweaver":boss("The Emberweaver",5,"magic",true,{"tough":1.4,"r":1.,"h":3.2,"atk":[bolt({"col":"ff8a3c","n":3,"spread":30.,"m":.7,"rng":13.}),circ({"at":"you","s":"cast","w":1.,"rad":2.4,"rng":13.})],"mech":["closing"]}),
"solmarch":boss("Solmarch, the Aether Giant",5,"melee",false,{"r":1.8,"h":4.6,"spd":3.8,"atk":[arc({"rad":4.,"ang":120,"w":.7}),circ({"at":"front","s":"slam","w":1.,"rad":3.2,"rng":5.4})],"mech":["beamclose"]}),
"star-eater":boss("The Star Eater",6,"magic",true,{"r":1.5,"h":3.2,"atk":[bolt({"col":"e080ff","n":3,"spread":30.,"m":.7,"rng":13.}),circ({"at":"you","s":"cast","w":.95,"rad":2.4,"rng":13.,"star":true})],"mech":["blackstar"]}),
"fallen-titan":boss("The Fallen Titan",6,"melee",true,{"r":1.6,"h":4.4,"spd":3.8,"atk":[arc({"rad":3.8,"ang":120,"w":.7}),circ({"at":"front","s":"slam","w":.95,"rad":3.,"rng":5.})],"mech":["shield"]}),
"himothy":boss("Himothy, the Last Star",6,"ranged",false,{"r":1.8,"h":4.6,"atk":[bolt({"col":"fff6c0","n":5,"spread":56.,"m":.6,"rng":14.}),circ({"at":"you","s":"cast","w":.95,"rad":2.2,"n":3,"gap":.4,"m":.8,"rng":14.,"star":true}),line({"w":.95,"wid":1.8,"len":16.,"rng":14.})],"mech":["starhole"]}),
}
