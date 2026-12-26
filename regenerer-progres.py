"""Regenere les progres du datapack (1 niveau offert). Usage : python3 regenerer-progres.py 26.3"""
import json,shutil,sys,zipfile
from pathlib import Path
v=sys.argv[1];J=zipfile.ZipFile(Path.home()/f'.minecraft/versions/{v}/{v}.jar');b='data/minecraft/advancement/'
out=Path(__file__).parent/'datapack/data/minecraft/advancement';res={}
for n in J.namelist():
    if n.startswith(b) and n.endswith('.json'):
        a=json.loads(J.read(n))
        if 'display' in a and 'parent' in a:
            assert 'function' not in a.setdefault('rewards',{}),n
            a['rewards']['function']='agoge:niveau';res[n[len(b):]]=json.dumps(a)
assert len(res)>100,len(res)
shutil.rmtree(out,ignore_errors=True)
for f,t in res.items():
    p=out/f;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(t)
print(len(res),'progres')
