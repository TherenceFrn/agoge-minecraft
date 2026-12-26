import json,zipfile,io
from pathlib import Path
from collections import Counter
from PIL import Image
M=Path.home()/'.minecraft';A=M/'resourcepacks/Agoge/assets/minecraft'
J=zipfile.ZipFile(M/'versions/26.3/26.3.jar');names=set(J.namelist())
src=lambda f:J.read('assets/minecraft/'+f)
img=lambda f:Image.open(io.BytesIO(src(f'textures/{f}.png'))).convert('RGBA')
js=lambda f:json.loads(src(f+'.json'))
def put(f,o):
    p=A/f;p.parent.mkdir(parents=True,exist_ok=True)
    o.save(p) if isinstance(o,Image.Image) else p.write_text(json.dumps(o,indent=1))
def tex(f,o):
    put(f'textures/{f}.png',o);m=f'textures/{f}.png.mcmeta'
    if 'assets/minecraft/'+m in names:(A/m).write_bytes(src(m))
sheet=[]
# 1. cultures mures : losange dore lumineux au-dessus du plant
d=Image.new('RGBA',(16,16));G,W,B=(255,190,30,255),(255,240,150,255),(120,70,0,255)
for y,row in enumerate(("..B..",".BGB.","BGWGB",".BGB.","..B..")):
    for x,c in enumerate(row):
        if c!='.':d.putpixel((x,y),{'B':B,'G':G,'W':W}[c])
put('textures/block/agoge_mature.png',d);sheet.append(d)
crop=js('models/block/crop')
def plane(a,b,f1,f2):
    f={"uv":[0,0,5,5],"texture":"#mark"}
    return {"from":a,"to":b,"shade_direction_override":"up","light_emission":12,"faces":{f1:f,f2:f}}
marks=[plane([6,16,8],[10,20,8],'north','south'),plane([8,16,6],[8,20,10],'east','west')]
for n in('wheat_stage7','carrots_stage3','potatoes_stage3','beetroots_stage3','nether_wart_stage2'):
    m=js(f'models/block/{n}');assert m['parent'].split(':')[-1]=='block/crop',(n,m)
    m['textures']['mark']='minecraft:block/agoge_mature';m['elements']=crop['elements']+marks;put(f'models/block/{n}.json',m)
# 2. minerais : contour colore
C=dict(coal=(35,35,35),copper=(235,120,70),diamond=(70,235,230),emerald=(30,225,90),gold=(255,215,40),iron=(230,175,140),lapis=(45,90,235),redstone=(255,30,30))
ore={p+k+'_ore':c for k,c in C.items() for p in('','deepslate_')}
ore|={'nether_gold_ore':C['gold'],'nether_quartz_ore':(255,250,240),'gilded_blackstone':C['gold'],'ancient_debris_side':(255,130,60),'ancient_debris_top':(255,130,60)}
for n,c in ore.items():
    i=img('block/'+n);assert i.size==(16,16),n
    for x in range(16):
        for y in range(16):
            if x in(0,15) or y in(0,15):i.putpixel((x,y),tuple(round(.2*a+.8*b) for a,b in zip(i.getpixel((x,y)),c))+(255,))
    tex('block/'+n,i);sheet.append(i)
# 3. citrouille sans masque
tex('misc/pumpkinblur',Image.new('RGBA',img('misc/pumpkinblur').size))
# 4. puissance de la redstone
F={k:v.split() for k,v in {'0':'111 101 101 101 111','1':'010 110 010 010 111','2':'111 001 111 100 111','3':'111 001 111 001 111','4':'101 101 111 001 001','5':'111 100 111 001 111','6':'111 100 111 101 111','7':'111 001 001 001 001','8':'111 101 111 101 111','9':'111 101 111 001 111'}.items()}
wire=js('blockstates/redstone_wire')
for p in range(16):
    s=str(p);w=4*len(s)-1;x0=(16-w)//2;px={(x0+4*k+x,5+y) for k,ch in enumerate(s) for y,r in enumerate(F[ch]) for x,b in enumerate(r) if b=='1'}
    i=Image.new('RGBA',(16,16))
    for x,y in px:
        for dx in(-1,0,1):
            for dy in(-1,0,1):i.putpixel((x+dx,y+dy),(20,0,0,255))
    for q in px:i.putpixel(q,(255,255,255,255) if p else (150,150,150,255))
    put(f'textures/block/agoge_power_{p}.png',i);sheet.append(i)
    t=f'minecraft:block/agoge_power_{p}'
    put(f'models/block/agoge_power_{p}.json',{"ambientocclusion":False,"textures":{"particle":"minecraft:block/redstone_dust_dot","n":t},"elements":[{"from":[0,.4,0],"to":[16,.4,16],"shade_direction_override":"up","light_emission":10,"faces":{"up":{"uv":[0,0,16,16],"texture":"#n"}}}]})
    wire['multipart'].append({"when":{"power":s},"apply":{"model":t}})
put('blockstates/redstone_wire.json',wire)
# 5. totem plus petit et plus bas, a la premiere personne seulement
t=js('models/item/totem_of_undying');t['display']={"firstperson_righthand":{"rotation":[0,-90,25],"translation":[1.13,.4,1.13],"scale":[.45]*3}}
put('models/item/totem_of_undying.json',t)
# 6. givre a 35 %
i=img('misc/powder_snow_outline');i.putalpha(i.getchannel('A').point(lambda a:round(a*.35)));tex('misc/powder_snow_outline',i)
# 7. sons a 35 % ; l'alerte et le tir du Ghast restent a plein volume
idx=json.load(open(M/'assets/indexes/34.json'))['objects']['minecraft/sounds.json']['hash']
S=json.load(open(M/f'assets/objects/{idx[:2]}/{idx}'));out={}
for k in('block.portal.ambient','block.portal.travel','block.portal.trigger','entity.ghast.ambient','entity.ghast.hurt','entity.ghast.death','entity.ghast.scream','weather.rain','weather.rain.above'):
    e=dict(S[k],replace=True);e['sounds']=[dict(x,volume=round(x.get('volume',1)*.35,3)) for x in({'name':x} if isinstance(x,str) else x for x in e['sounds'])];out[k]=e
put('sounds.json',out)
# 8. verre : interieur uni, bord conserve
for f in sorted(n for n in names if n.startswith('assets/minecraft/textures/block/') and n.endswith('glass.png')):
    n=f.split('/')[-1][:-4];i=img('block/'+n);assert i.size==(16,16),n
    inn=Counter(i.getpixel((x,y)) for x in range(1,15) for y in range(1,15)).most_common(1)[0][0]
    if n=='glass':assert inn[3]==0,inn
    i.paste(inn,(1,1,15,15));tex('block/'+n,i);sheet.append(i)
# controle : chaque texture et modele cite existe
def ok(kind,r):
    r=r.split(':')[-1];e='.png' if kind=='textures' else '.json';f=f'{kind}/{r}{e}'
    assert (A/f).exists() or 'assets/minecraft/'+f in names or r.startswith('builtin/'),f
for p in A.rglob('*.json'):
    m=json.loads(p.read_text())
    if 'models' in p.parts:
        if 'parent' in m:ok('models',m['parent'])
        for v in m.get('textures',{}).values():
            v=v['sprite'] if isinstance(v,dict) else v
            if not v.startswith('#'):ok('textures',v)
for x in wire['multipart']:ok('models',x['apply']['model'])
s=Image.new('RGBA',(12*70,((len(sheet)+11)//12)*70),(110,140,110,255))
for k,i in enumerate(sheet):
    i=i.resize((64,64),0);s.paste(i,(k%12*70,k//12*70),i)
s.save('sheet.png');print('fichiers',sum(p.is_file() for p in A.rglob('*')),'refs OK')
