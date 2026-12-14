#!/usr/bin/env bash
# Usage : analyse-video.sh <lien|fichier.mp4> [dossier-sortie]
# Télécharge (yt-dlp) si lien, puis : images toutes les 3 s, images aux changements de plan, planche, audio, transcript (Gemini).
# Clé GOOGLE_API_KEY lue dans l'environnement, jamais affichée.
set -euo pipefail
SRC="$1"; OUT="${2:-/tmp/analyse-$(date +%H%M%S)}"; mkdir -p "$OUT"
if [[ "$SRC" =~ ^https?:// ]]; then
  yt-dlp -q --no-warnings -f 'bv*+ba/b' --merge-output-format mp4 -o "$OUT/video.%(ext)s" --write-info-json "$SRC" || { echo "ECHEC téléchargement (connexion exigée ou blocage)"; exit 2; }
  VID="$OUT/video.mp4"
else VID="$SRC"; fi
DUR=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$VID")
echo "durée: $DUR s"
mkdir -p "$OUT/s3" "$OUT/plans"
ffmpeg -v error -y -i "$VID" -vf "fps=1/3,scale=360:-1" "$OUT/s3/f%03d.jpg"
ffmpeg -v error -y -i "$VID" -vf "select='gt(scene,0.3)',scale=360:-1" -vsync vfr "$OUT/plans/p%03d.jpg" || true
ffmpeg -v error -y -ss 0 -t 3 -i "$VID" -vf "fps=2,scale=360:-1" "$OUT/hook-%02d.jpg"
ffmpeg -v error -y -i "$VID" -vn -ac 1 -ar 16000 "$OUT/audio.wav"
ls "$OUT/s3"/*.jpg | head -40 | xargs -I{} echo {} >/dev/null
ffmpeg -v error -y -pattern_type glob -i "$OUT/s3/f*.jpg" -filter_complex "tile=8x0" -frames:v 1 "$OUT/planche-3s.jpg" 2>/dev/null || true
python3 - "$OUT" <<'PY'
import os,sys,json,base64,subprocess
out=sys.argv[1]; key=os.environ.get('GOOGLE_API_KEY')
if not key: print('pas de GOOGLE_API_KEY : transcript non fait'); sys.exit(0)
body={'contents':[{'parts':[{'text':"Transcris exactement ce qui est dit (langue d'origine), avec l'horodatage [mm:ss] à chaque phrase. Réponds uniquement par la transcription."},{'inlineData':{'mimeType':'audio/wav','data':base64.b64encode(open(out+'/audio.wav','rb').read()).decode()}}]}]}
json.dump(body,open(out+'/req.json','w'))
cfg=os.popen("grep -m1 asr_model "+os.path.dirname(os.path.abspath(__file__ if '__file__' in globals() else '.'))+"/tts-sadachbia.py 2>/dev/null").read()
model=os.environ.get('ASR_MODEL','gemini-3.5-flash')
r=subprocess.run(['curl','-s','-H','Content-Type: application/json','-H','x-goog-api-key: '+key,'--data','@'+out+'/req.json','https://generativelanguage.googleapis.com/v1beta/models/'+model+':generateContent'],capture_output=True,text=True)
os.remove(out+'/req.json')
try: t=json.loads(r.stdout)['candidates'][0]['content']['parts'][0]['text']
except Exception: print('transcript KO'); sys.exit(0)
open(out+'/transcript.txt','w').write(t); print('transcript:',out+'/transcript.txt')
PY
echo "sortie: $OUT"
