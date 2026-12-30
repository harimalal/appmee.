#!/bin/bash
# bash atelier.sh <lot> nouveau <film> <style>    dossier du film, avec le film modèle du style à réécrire
# bash atelier.sh <lot> textes                    contenu.json de chaque film, d'après <lot>/textes.py
# bash atelier.sh <lot> planche <film> sortie.jpg t1 t2 …   images sans présentateur (env LIM = délai max, COL, LARG)
# bash atelier.sh <lot> rendre [films…]           fond, bruits, voix, présentateur, contrôle (env NP = navigateurs, J = dossier des journaux)
# bash atelier.sh <lot> vue <film> sortie.jpg t1 t2 …       images de la vidéo finie, présentateur compris
M=$(cd "$(dirname "$0")" && pwd); R=$(cd "$M/../.." && pwd); L=$(cd "$1" && pwd) || exit 1; c=$2; shift 2; cd "$L" || exit 1
case $c in
nouveau) S="$M/../modeles"; [ -d "$S/$2" ] || { echo "styles : $(cd "$S" && ls -d */ | tr -d / | tr '\n' ' ')"; exit 1; }; [ -e "$1/film.html" ] && { echo "$1 existe déjà"; exit 1; }
  mkdir -p "$1" && cp -r "$S/$2/." "$1/"; [ -f textes.py ] || cp "$S/textes.py" textes.py; [ -e "$1/o" ] || ln -s "$(realpath --relative-to="$1" "$M")" "$1/o"; cp "$M/sons.py" "$1/"; echo "$1 prêt : réécrire textes.py, puis film.html";;
textes) python3 "$M/lot.py" "$L" textes;;
planche) f=$1; o=$2; shift 2; timeout ${LIM:-110} node "$R/video-libre/rendre.cjs" $f planche "$o" --t "$@" --col ${COL:-6} --l ${LARG:-330} 2>&1 | tail -8;;
vue) f=$1; o=$2; shift 2; T=$(mktemp -d); i=0; for t in "$@"; do i=$((i+1)); ffmpeg -v error -y -ss $t -i $f/$f.mp4 -frames:v 1 -vf scale=${LARG:-330}:-1 $T/$(printf %03d $i).jpg </dev/null; done; montage $(i=0; for t in "$@"; do i=$((i+1)); echo -label $t $T/$(printf %03d $i).jpg; done) -tile ${COL:-6}x -geometry +8+8 -background '#777' "$o"; echo "$o";;
rendre) J=${J:-/tmp}; for f in ${@:-$(ls -d [0-9s]*-*/ | tr -d /)}; do
  [ $f/fond.ok -nt $f/film.html ] && [ $f/fond.ok -nt $f/contenu.durees.json ] || { NP=${NP:-4} node "$R/video-libre/rendre.cjs" $f video $f/fond.mp4 > $J/r-$f.log 2>&1 && touch $f/fond.ok || { echo "ÉCHEC fond $f"; continue; }; }
  wait; ( python3 "$M/lot.py" "$L" presente $f && python3 "$R/presentateur-reflexia/scripts/presentateur.py" $f/travail.json $f/$f.mp4 && bash "$R/../../CONTENT/REELS_COMMUN/controle-reel.sh" $f/$f.mp4 | tee $f/controle.txt ) >> $J/r-$f.log 2>&1 &
 done; wait; grep -HE 'PASSE|ÉCHEC|repli|CORRIGER|Error' $J/r-*.log | sed 's#.*/##';;
*) sed -n 2,6p "$0";;
esac
