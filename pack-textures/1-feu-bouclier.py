import json,zipfile,io
from pathlib import Path
from PIL import Image
H=Path.home();P=H/'.minecraft/resourcepacks/Agoge';A=P/'assets/minecraft'
assert not P.exists()
J=zipfile.ZipFile(H/'.minecraft/versions/26.3/26.3.jar');src=lambda f:J.read('assets/minecraft/'+f)
FIRE,SHIELD=7,4.5   # pixels sur 16 ; unites de modele
(A/'textures/block').mkdir(parents=True);(A/'models/item').mkdir(parents=True)
prev=Image.new('RGBA',(4*130,130),(90,130,180,255))
for n,name in enumerate(('fire_0','fire_1')):
    im=Image.open(io.BytesIO(src(f'textures/block/{name}.png'))).convert('RGBA')
    out=Image.new('RGBA',im.size,(0,0,0,0))
    for y in range(0,im.height,16):
        out.paste(im.crop((0,y,16,y+16-FIRE)),(0,y+FIRE))
    out.save(A/f'textures/block/{name}.png')
    (A/f'textures/block/{name}.png.mcmeta').write_bytes(src(f'textures/block/{name}.png.mcmeta'))
    for k,i in enumerate((im,out)):
        t=i.crop((0,0,16,16)).resize((128,128),0);prev.paste(t,((2*n+k)*130,0),t)
    assert im.getchannel('A').getextrema()[0]==0
    assert all(out.crop((0,y,16,y+FIRE)).getchannel('A').getextrema()[1]==0 for y in range(0,512,16))
prev.save('fire_preview.png')
for name in('shield','shield_blocking'):
    m=json.loads(src(f'models/item/{name}.json'))
    for h in('firstperson_righthand','firstperson_lefthand'):
        m['display'][h]['translation'][1]-=SHIELD;print(name,h,m['display'][h]['translation'])
    (A/f'models/item/{name}.json').write_text(json.dumps(m,indent=2))
Image.open(H/'Images/pp.jpg').convert('RGB').resize((128,128),1).save(P/'pack.png')
(P/'pack.mcmeta').write_text(json.dumps({"pack":{"min_format":97,"max_format":97,"description":[{"text":"Agoge","color":"gold","bold":True},{"text":" - Pack PvP\n","color":"gray","bold":False},{"text":"Low Fire + Low Shield","color":"red"}]}},indent=2,ensure_ascii=False))
