import json,zipfile,io,re
from pathlib import Path
from PIL import Image
M=Path.home()/'.minecraft';A=M/'resourcepacks/Agoge/assets/minecraft'
J=zipfile.ZipFile(M/'versions/26.3/26.3.jar');names=set(J.namelist());b='assets/minecraft/'
src=lambda f:J.read(b+f);js=lambda f:json.loads(src(f+'.json'))
img=lambda f:Image.open(io.BytesIO(src(f'textures/{f}.png'))).convert('RGBA')
short=lambda r:r.split(':')[-1]
def put(f,o):
    p=A/f;p.parent.mkdir(parents=True,exist_ok=True)
    o.save(p) if isinstance(o,Image.Image) else p.write_text(json.dumps(o,indent=1))
sheet=[]
def glyph(i,x0,y0,rows,col):
    px={(x0+x,y0+y) for y,r in enumerate(rows) for x,c in enumerate(r) if c=='#'}
    for x,y in px:
        for dx in(-1,0,1):
            for dy in(-1,0,1):
                q=(x+dx,y+dy)
                if q not in px and 0<=q[0]<16 and 0<=q[1]<16:i.putpixel(q,(40,0,0,255))
    for q in px:i.putpixel(q,col)
# 1. outils usures a 90 % : point d'exclamation rouge
w=Image.new('RGBA',(16,16));glyph(w,12,5,('##','##','##','..','##'),(255,45,45,255));put('textures/item/agoge_worn.png',w)
tools=[n[len(b)+6:-5] for n in sorted(names) if re.fullmatch(b+r'items/\w+_(pickaxe|axe|shovel|hoe|sword)\.json|'+b+r'items/(shears|brush|flint_and_steel|mace)\.json',n)]
done=[]
for t in tools:
    it=js(f'items/{t}');m=it['model']
    if m['type']!='minecraft:model':continue
    mod=js('models/'+short(m['model']))
    if set(mod.get('textures',{}))!={'layer0'}:continue
    put(f'models/item/agoge_worn_{t}.json',{"parent":m['model'],"textures":{"layer0":mod['textures']['layer0'],"layer1":"minecraft:item/agoge_worn"}})
    it['model']={"type":"minecraft:range_dispatch","property":"minecraft:damage","normalize":True,"entries":[{"threshold":.9,"model":{"type":"minecraft:model","model":f"minecraft:item/agoge_worn_{t}"}}],"fallback":m}
    put(f'items/{t}.json',it);done.append(t)
print(len(done),'outils ; ignores :',set(tools)-set(done))
i=img('item/diamond_pickaxe');i.alpha_composite(w);sheet.append(i)
# 2. blocs infestes : petite croix violette, sur ces blocs seulement
for n in sorted(names):
    if not re.match(b+'blockstates/infested_',n):continue
    s=json.loads(J.read(n))
    for v in s['variants'].values():
        for e in(v if isinstance(v,list) else [v]):
            k=short(e['model']).split('/')[-1];m=js(f'models/block/{k}');T={}
            for key,r in m['textures'].items():
                r=short(r);x=r.split('/')[-1];i=img(r);assert i.size==(16,16)
                if not (A/f'textures/block/agoge_infested_{x}.png').exists():sheet.append(i)
                for q in((6,6),(9,6),(7,7),(8,7),(7,8),(8,8),(6,9),(9,9)):i.putpixel(q,(170,60,210,255))
                put(f'textures/block/agoge_infested_{x}.png',i);T[key]=f'minecraft:block/agoge_infested_{x}'
            put(f'models/block/agoge_infested_{k}.json',{"parent":m['parent'],"textures":T});e['model']=f'minecraft:block/agoge_infested_{k}'
    put(n[len(b):],s)
# 3. ruches pleines : cadre dore sur la face avant et losange au-dessus
cube=js('models/block/cube')['elements'];marks=[json.loads(json.dumps(e)) for e in json.loads((A/'models/block/wheat_stage7.json').read_text())['elements'][-2:]]
for e in marks:e['from'][1]+=1;e['to'][1]+=1
for h in('beehive','bee_nest'):
    i=img(f'block/{h}_front_honey');assert i.size==(16,16)
    for x in range(16):
        for y in range(16):
            if x in(0,15) or y in(0,15):i.putpixel((x,y),(255,190,30,255))
    put(f'textures/block/{h}_front_honey.png',i);sheet.append(i)
    m=js(f'models/block/{h}_honey');m['textures']['mark']='minecraft:block/agoge_mature';m['elements']=cube+marks;put(f'models/block/{h}_honey.json',m)
# 4. herbes : meme dessin, descendu
def lower(top,bot,k):
    s=Image.new('RGBA',(16,32));
    if top:s.paste(img('block/'+top),(0,0))
    s.paste(img('block/'+bot),(0,16));o=Image.new('RGBA',(16,32));o.paste(s.crop((0,0,16,32-k)),(0,k))
    if top:put(f'textures/block/{top}.png',o.crop((0,0,16,16)))
    r=o.crop((0,16,16,32));put(f'textures/block/{bot}.png',r);sheet.append(img('block/'+bot));sheet.append(r)
lower(None,'short_grass',7);lower(None,'fern',7);lower('tall_grass_top','tall_grass_bottom',14);lower('large_fern_top','large_fern_bottom',14)
# 5. pluie et neige a 40 %
for n in('rain','snow'):
    i=img('environment/'+n);i.putalpha(i.getchannel('A').point(lambda a:round(a*.4)));put(f'textures/environment/{n}.png',i)
# controle des references
def ok(k,r):
    r=short(r);f=f"{k}/{r}{'.png' if k=='textures' else '.json'}";assert (A/f).exists() or b+f in names,f
def walk(o):
    if isinstance(o,dict):
        for k,v in o.items():
            if k=='model' and isinstance(v,str):ok('models',v)
            walk(v)
    elif isinstance(o,list):[walk(v) for v in o]
for p in A.rglob('*.json'):
    m=json.loads(p.read_text())
    if p.parts[-2] in('blockstates','items'):walk(m)
    elif 'models' in p.parts:
        if 'parent' in m:ok('models',m['parent'])
        for v in m.get('textures',{}).values():
            v=v['sprite'] if isinstance(v,dict) else v
            if v[0]!='#':ok('textures',v)
s=Image.new('RGBA',(9*70,((len(sheet)+8)//9)*70),(110,140,110,255))
for k,i in enumerate(sheet):i=i.resize((64,64),0);s.paste(i,(k%9*70,k//9*70),i)
s.save('sheet3.png');print('refs OK',len(sheet))
