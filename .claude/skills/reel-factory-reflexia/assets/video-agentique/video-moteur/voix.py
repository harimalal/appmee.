"""Voix d'un contenu : une seule prise Sadachbia, coupée par temps, vérifiée par transcription.
python3 -I voix.py contenu.json      (GOOGLE_API_KEY lue dans l'environnement, jamais affichée ; 1 appel payant tant que le texte ne change pas)
Écrit <contenu>-voix/<id>.wav et <contenu>.durees.json, que rendre.cjs lit tout seul : les images se calent sur la voix."""
import json, os, sys, shutil, subprocess, wave
F = os.path.abspath(sys.argv[1]); C = json.load(open(F)); BASE = F[:-5]; ICI = os.path.dirname(os.path.abspath(__file__))
if not C.get('voix'): sys.exit('pas de « voix » dans ce contenu : modèle muet, rien à faire')
D = BASE + '-voix'; os.makedirs(D + '/audio', exist_ok=True)
racine = ICI
while racine != '/' and not os.path.exists(os.path.join(racine, 'CONTENT/REELS_COMMUN/tts-sadachbia.py')): racine = os.path.dirname(racine)
src = next((p for p in (os.path.join(ICI, 'tts-sadachbia.py'), os.path.join(racine, 'CONTENT/REELS_COMMUN/tts-sadachbia.py')) if os.path.exists(p)), None)
if not src: sys.exit('tts-sadachbia.py introuvable')
shutil.copy(src, D + '/tts.py')
json.dump({'model': 'gemini-3.8-flash-tts', 'voice': C.get('voix_nom', 'Sadachbia'), 'asr_model': 'gemini-3.5-flash', 'une_prise': True, 'force_end': C.get('force_end', {}),
           'style': C.get('voix_style', "Dis ce texte comme une personne enjouée et complice qui montre une trouvaille à un ami : vive, souriante, articulée : "),
           'scenes': [{'id': k, 'sentences': [{'id': k, 'voice': v, 'cap': v}]} for k, v in C['voix'].items()]}, open(D + '/story.json', 'w'), ensure_ascii=False, indent=1)
if subprocess.run([sys.executable, '-I', D + '/tts.py', D + '/work']).returncode: sys.exit(1)
dur = {}
for k in C['voix']:
    s = f'{D}/work/trim/{k}.wav'; shutil.copy(s, f'{D}/{k}.wav'); w = wave.open(s); dur[k] = round(w.getnframes() / w.getframerate(), 3); w.close()
json.dump(dur, open(BASE + '.durees.json', 'w'), indent=1); rap = json.load(open(D + '/audio/voice-report.json')); ko = [r for r in rap if r['similarite'] < .85]
for r in ko: print('À VÉRIFIER', r['id'], '| attendu :', r['attendu'], '| entendu :', r['entendu'])
if ko: print('Coupe mal placée : ajoute "force_end": {"<id de la phrase d’avant>": <seconde>} dans le contenu, puis relance (aucun nouvel appel de voix).')
print('durées', dur, '· total', round(sum(dur.values()), 1), 's')
