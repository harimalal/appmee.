"""Échantillons du catalogue : la même phrase pour chaque voix, sans consigne de jeu, pour comparer les timbres.
Usage : python3 generer.py          fait les échantillons qui manquent dans echantillons/ (GOOGLE_API_KEY, quelques centimes)
Ajouter une voix : une ligne dans VOIX (et dans CATALOGUE.md), puis relancer."""
import glob, os, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, f'{ICI}/../.claude/skills/video-dessin-anime/scripts')
import gem, voix

PHRASE = "Quelle excuse je vais encore pouvoir trouver ? Pas ce soir, merci. Jeudi midi, je déjeune avec vous."
# rang dans le catalogue -> voix Gemini
VOIX = {'H01': 'Zubenelgenubi', 'H02': 'Charon', 'H03': 'Sadachbia', 'H04': 'Achird', 'H05': 'Umbriel', 'H06': 'Algieba',
        'H07': 'Puck', 'H08': 'Orus', 'H09': 'Iapetus', 'H10': 'Enceladus', 'H11': 'Algenib', 'H12': 'Fenrir',
        'F01': 'Autonoe', 'F02': 'Kore', 'F03': 'Aoede', 'F04': 'Sulafat', 'F05': 'Gacrux', 'F06': 'Leda',
        'F07': 'Zephyr', 'F08': 'Vindemiatrix', 'F09': 'Despina'}

def un(item):
    rang, nom = item
    sortie = f'{ICI}/echantillons/{rang}-{nom}.mp3'
    if not os.path.exists(sortie):
        with tempfile.TemporaryDirectory() as t:
            gem.tts(PHRASE, nom, f'{t}/a.wav')
            hz = voix.hauteur(f'{t}/a.wav')
            subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', f'{t}/a.wav', '-af', 'loudnorm=I=-16', '-ar', '44100', '-b:a', '96k', sortie], check=True)
        print(f'{rang} {nom} {hz:.0f} Hz', flush=True)

if __name__ == '__main__':
    os.makedirs(f'{ICI}/echantillons', exist_ok=True)
    with ThreadPoolExecutor(3) as ex: list(ex.map(un, VOIX.items()))
    print(len(glob.glob(f'{ICI}/echantillons/*.mp3')), '/', len(VOIX), 'échantillons')
