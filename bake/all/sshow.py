from PIL import Image
E_=['briar-boar','ridge-bear','silkweaver','shadow-stalker','sunscale-drake','comet-archer'];C=[('melee','sword'),('ranged','bow'),('magic','wand'),('ranged','slingshot'),('magic','tome'),('melee','sword')]
S=Image.new('RGB',(1290,920))
for i in range(6):
    b=Image.open(f'out/scene-{i+1}.png').convert('RGB');h=Image.open(f'out/hero-{C[i][0]}-{i+1}-{C[i][1]}.png');e=Image.open(f'/mnt/project-files/design/enemy-sprites/game-size/{E_[i]}.png');b.paste(h,(190,258-h.height),h);b.paste(e,(380,250-e.height),e);S.paste(b,(i%2*645,i//2*305))
S.save('out/scenes.png')
