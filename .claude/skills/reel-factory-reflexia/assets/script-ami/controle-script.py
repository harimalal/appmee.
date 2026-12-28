# Contrôle d'un script parlé : python3 -I controle-script.py contenu-oral.json [durée totale en s]
import sys,json,re
J=json.load(open(sys.argv[1]));V,D,S=J['voix'],J.get('debuts',{}),J.get('sous',{});tot=float(sys.argv[2]) if len(sys.argv)>2 else None
CPS=18.0  # débit mesuré sur les n°50, 51 et 59 (≈ 17 à 19 caractères par seconde)
K=list(V);err=[];avis=[];est=lambda k:len(V[k])/CPS
if est(K[0])>3: err.append(f'accroche trop longue : ≈ {est(K[0]):.1f} s (viser 2,5)')
if not re.search(r"\b(tu|ton|ta|tes|toi)\b|\bt['’]",V[K[0]],re.I): avis.append('accroche sans « tu »')
if not re.fullmatch(r"Commente [^ ,]+, je t['’]envoie le système à copier-coller\.",V[K[-1]]): err.append('appel : « Commente MOT, je t’envoie le système à copier-coller. »')
for a,b in zip(K,K[1:]):
    if a in D and b in D and est(a)>D[b]-D[a]+.35: avis.append(f'{a} : ≈ {est(a):.1f} s pour {D[b]-D[a]:.1f} s de place')
if tot and D.get(K[-1]) and D[K[-1]]+est(K[-1])>tot: err.append('l’appel dépasse la fin')
T=' '.join(V.values())
r=re.findall(r"\bmais\b|sauf que|le pire|surprise|par contre|pas encore|problème :|pas du tout|\bnon !",T,re.I)
if not r: err.append('aucun retournement')
elif len(r)<2: avis.append('un seul retournement repéré par les mots-clés : vérifier que le second existe')
if T.count('?')<1: avis.append('aucune question : la boucle ne se rouvre pas')
if re.search(r'et ensuite|reflex ?ia',T,re.I): err.append('« et ensuite » ou « Reflex IA » dans le texte')
if re.search(r'\d',T): avis.append('chiffres dans la voix : les écrire en lettres')
for p in re.split(r'(?<=[.!?])\s+',T):
    n=len(p.split())
    if n>24: avis.append(f'phrase de {n} mots : « {p[:50]}… »')
seuls=[p for p in re.split(r'(?<=[.!?…])\s+',T) if len(p.strip(' !?.…').split())==1]
if len(seuls)>1: avis.append('mots isolés : '+', '.join(seuls))
for k in K:
    if k not in S: err.append(k+' sans sous-titre');continue
    for s in S[k].split('/'):
        if s.count('*')%2: err.append(f'{k} : étoile non fermée « {s} »')
        for l in s.split('|'):
            if len(l.replace('*',''))>31: avis.append(f'{k} : ligne de {len(l.replace("*",""))} caractères « {l} »')
print(f'{len(K)} segments · {len(T)} caractères · ≈ {len(T)/CPS:.0f} s de parole · retournements : {", ".join(r) or "aucun"}')
for e in err: print('ERREUR',e)
for a in avis: print('avis  ',a)
print('PASSE' if not err else 'À CORRIGER');sys.exit(bool(err))
