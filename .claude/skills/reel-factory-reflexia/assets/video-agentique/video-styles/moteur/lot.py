"""Un lot = un dossier avec textes.py (F = {film: {polo, cote, fin, t:[(clé, humeur, voix, sous-titre ou None)], gestes:{clé:[[pose, s]]}}}).
lot.py <lot> textes            contenu.json, bruits et lien vers le moteur, pour chaque film
lot.py <lot> presente <film>   travail.json du présentateur, d'après les vraies durées de voix"""
import json,os,shutil,sys
sys.dont_write_bytecode=True
M=os.path.dirname(os.path.abspath(__file__));L=os.path.abspath(sys.argv[1]);sys.path.insert(0,L)
from textes import F
propre=lambda v,s:(s or v).replace("'","’")
if sys.argv[2]=='textes':
    for f,c in F.items():
        d=f'{L}/{f}';os.makedirs(d,exist_ok=True);p=d+'/contenu.json';o=json.load(open(p)) if os.path.exists(p) else {}
        o.update(voix={k:v for k,_,v,_ in c['t']},sous={k:propre(v,s) for k,_,v,s in c['t']},fin=c.get('fin',.9));json.dump(o,open(p,'w'),ensure_ascii=False,indent=1)
        if not os.path.lexists(d+'/o'): os.symlink(os.path.relpath(M,d),d+'/o')
        shutil.copy(M+'/sons.py',d+'/sons.py')
else:
    for f in sys.argv[3:]:
        c=F[f];t={k:a for k,a,_ in json.load(open(f'{L}/{f}/tex/sons.json'))['voix']};n=len(c['t']);autre={'g':'d','d':'g'}[c['cote']];P=[]
        for i,(k,h,v,s) in enumerate(c['t']):
            q=dict(debut=t[k] if i else 0.0,humeur=h,texte=propre(v,s).replace(' ?','\u00a0?').replace(' !','\u00a0!').replace(' :','\u00a0:').replace(' ;','\u00a0;'),cote=c['cotes'][i] if 'cotes' in c else (c['cote'] if n//3>i or i>=2*n//3 else autre))
            if k in c.get('gestes',{}): q['gestes']=c['gestes'][k]
            P.append(q)
        json.dump(dict(voix='tex/voix.wav',fond='fond.mp4',polo=c['polo'],sous_titres='couleur',phrases=P),open(f'{L}/{f}/travail.json','w'),ensure_ascii=False,indent=1)
