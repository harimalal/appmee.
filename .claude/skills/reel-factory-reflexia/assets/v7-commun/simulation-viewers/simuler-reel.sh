#!/usr/bin/env bash
# Simule 100 viewers IA indépendants sur un reel et le compare à la référence n°28.
# Usage : CONTENT/REELS_COMMUN/simulation-viewers/simuler-reel.sh <reel.mp4> [nom] [plafond_usd]
# 1) affiche le coût estimé ; 2) simule (ou relit le cache si la vidéo a déjà été testée) ; 3) écrit le rapport court.
set -euo pipefail
D="$(cd "$(dirname "$0")" && pwd)"; MP4="$1"; NOM="${2:-$(basename "$MP4" .mp4)}"; MAX="${3:-3}"
: "${GOOGLE_API_KEY:?GOOGLE_API_KEY manquante}"
python3 "$D/simcache.py" estimer "$MP4"
python3 "$D/simcache.py" simuler "$MP4" --nom "$NOM" --max-usd "$MAX" --oui
python3 "$D/simcache.py" rapport "$MP4" --nom "$NOM"
