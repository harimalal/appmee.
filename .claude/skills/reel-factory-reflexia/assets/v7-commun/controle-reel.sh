#!/bin/bash
# Barrière qualité d'un reel : controle-reel.sh fichier.mp4  → code de sortie 0 = passe, 1 = échec
# Contrôles automatiques : format, durée, volume, images figées, coupure brutale du son.
# À faire en plus (humain/relecture) : planche d'images, transcription par phrase ≥ 0,9, pas de « Reflex IA » en scène, faits chiffrés sourcés.
f="$1"; ok=0
[ -f "$f" ] || { echo "fichier introuvable"; exit 1; }
size=$(ffprobe -v error -select_streams v:0 -show_entries stream=width,height -of csv=p=0 "$f")
dur=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$f")
lufs=$(ffmpeg -nostats -i "$f" -af ebur128 -f null - 2>&1 | grep -A1 Integrated | tail -1 | awk '{print $2}')
frz=$(ffmpeg -v error -i "$f" -vf freezedetect=n=-60dB:d=1.5 -f null - 2>&1 | grep -c freeze_start)
frz3=$(ffmpeg -v error -t 3 -i "$f" -vf freezedetect=n=-60dB:d=0.5 -f null - 2>&1 | grep -c freeze_start)
echo "format $size | durée ${dur}s | volume ${lufs} LUFS | gels $frz (3 premières s : $frz3)"
[ "$size" = "1080,1920" ] || { echo "ÉCHEC format"; ok=1; }
python3 -c "import sys; sys.exit(0 if float('$dur')<=90.0 else 1)" || { echo "ÉCHEC durée > 90 s"; ok=1; }
python3 -c "import sys; sys.exit(0 if abs(float('$lufs')+14)<=0.5 else 1)" || { echo "ÉCHEC volume hors −14 ±0,5"; ok=1; }
[ "$frz" = "0" ] && [ "$frz3" = "0" ] || { echo "ÉCHEC image figée"; ok=1; }
python3 "$(dirname "$0")/chute.py" "$f" || { echo "ÉCHEC coupure brutale du son"; ok=1; }
[ $ok = 0 ] && echo "PASSE" || echo "ÉCHEC"
exit $ok
