"""
Mixage du son du reel « histoire » : voix Google (une phrase = un segment, déjà générée et vérifiée par tts.py) posée à l'instant
de chaque phrase de la timeline (aucun changement de vitesse), plus bruitages et nappe (synth.cjs) ;
  - chaque segment est ramené à un niveau moyen commun ; la nappe et les bruitages baissent sous la voix (sidechain) ;
  - normalisation EBU R128 à -14 LUFS, crête vraie <= -1,5 dBTP (deux passes) ;
  - la vidéo n'est PAS ré-encodée (copie) : seul le son est ajouté.
Usage : python3 -I mix.py <dossier_de_travail> <video_muette.mp4> <sortie.mp4> [--sans-nappe | --nappe 0.5]
Le dossier de travail contient trim/<id>.wav (voix) et sfx.wav / bed.wav (synth.cjs).
"""
import wave, json, os, re, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
SFX = 0.5     # niveau des bruitages : --sfx 0.3
NAPPE = 1.0   # niveau de la nappe : --sans-nappe (0) ou --nappe 0.5
if '--sans-nappe' in sys.argv: NAPPE = 0.0; sys.argv.remove('--sans-nappe')
if '--sfx' in sys.argv:
    _i = sys.argv.index('--sfx'); SFX = float(sys.argv[_i + 1]); del sys.argv[_i:_i + 2]
if '--nappe' in sys.argv: i = sys.argv.index('--nappe'); NAPPE = float(sys.argv[i + 1]); del sys.argv[i:i + 2]
WORK, VIDEO, OUT = os.path.abspath(sys.argv[1]), os.path.abspath(sys.argv[2]), os.path.abspath(sys.argv[3])
TL = json.load(open(os.path.join(HERE, 'timeline.json'), encoding='utf-8'))
SEGS = [s for sc in TL['scenes'] for s in sc['sent']]
TOTAL = float(TL['total'])
TARGET_MEAN_DB = -21.0
os.makedirs(os.path.join(WORK, 'seg'), exist_ok=True)


def run(args):
    return subprocess.run(args, capture_output=True, text=True)


def mean_volume(path):
    r = run(['ffmpeg', '-hide_banner', '-nostats', '-i', path, '-af', 'volumedetect', '-f', 'null', '-'])
    return float(re.search(r'mean_volume:\s*(-?[\d.]+) dB', r.stderr).group(1))


def clean_tail(p):
    """Retire, en fin de phrase, un bout de son isolé (< 0,3 s après un silence) : artefact de fin de synthèse = « clic » entendu par Hari (7/12)."""
    w = wave.open(p); sr = w.getframerate(); n = w.getnframes(); ch = w.getnchannels(); sw = w.getsampwidth(); raw = w.readframes(n); w.close()
    if sw != 2: return
    import struct, math
    smp = struct.unpack('<%dh' % (len(raw) // 2), raw)[::ch]; win = int(.02 * sr)
    db = [20 * math.log10(math.sqrt(sum(x * x for x in smp[i:i + win]) / win) / 32768 + 1e-9) for i in range(0, len(smp) - win + 1, win)]
    on = [d > -38 for d in db]; runs, i = [], 0
    while i < len(on):
        if on[i]:
            j = i
            while j < len(on) and on[j]: j += 1
            runs.append((i, j)); i = j
        else: i += 1
    merged = []
    for r in runs:   # deux morceaux séparés par moins de 0,06 s = un seul son (une fenêtre de silence exact ne doit pas couper l'artefact en deux)
        if merged and (r[0] - merged[-1][1]) * .02 < .06: merged[-1] = (merged[-1][0], r[1])
        else: merged.append(r)
    runs = merged
    while len(runs) > 1 and (runs[-1][1] - runs[-1][0]) * .02 < .3 and (runs[-1][0] - runs[-2][1]) * .02 >= .12:
        runs.pop()
    if not runs: return
    # v8 : salve finale collée à la voix (≤ 0,3 s) bien plus forte que ce qui la précède (> 18 dB de saut) = artefact de synthèse : on coupe juste avant
    cut = None
    for e in range(max(4, len(db) - 15), len(db)):
        if db[e] - max(db[e - 4:e]) > 18 and db[e] > -25: cut = e; break
    if cut is not None: runs = [r for r in runs if r[0] < cut]; runs = [(runs[-1][0], cut)] if runs and runs[-1][1] > cut else runs
    if not runs: return
    end = cut * win if cut is not None else min(len(smp), (runs[-1][1] + 6) * win)
    if end < len(smp) - win:
        out = wave.open(p, 'wb'); out.setnchannels(1); out.setsampwidth(2); out.setframerate(sr); out.writeframes(struct.pack('<%dh' % end, *smp[:end])); out.close()


inputs, filters, labels = [], [], []
for i, s in enumerate(SEGS):
    src, tmp = os.path.join(WORK, 'trim', s['id'] + '.wav'), os.path.join(WORK, 'seg', s['id'] + '.wav')
    clean_tail(src)   # bout de son parasite en fin de phrase (artefact de synthèse) retiré
    dur = float(run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', src]).stdout.strip())
    # fondus courts au début et à la fin de chaque phrase : plus de « clic » de coupure (retour de Hari 7/12)
    r = run(['ffmpeg', '-y', '-loglevel', 'error', '-i', src, '-af', f'aresample=48000,afade=t=in:d=0.015,afade=t=out:st={max(0, dur - 0.09):.3f}:d=0.09', '-ac', '1', tmp])
    if r.returncode: sys.exit(r.stderr)
    gain = TARGET_MEAN_DB - mean_volume(tmp)
    ms = int(round(s['start'] * 1000))
    inputs += ['-i', tmp]
    filters.append(f'[{i}:a]volume={gain:.2f}dB,adelay={ms}|{ms}[s{i}]')
    labels.append(f'[s{i}]')
n = len(SEGS)
filters.append(''.join(labels) + f'amix=inputs={n}:normalize=0:duration=longest,apad=whole_dur={TOTAL},atrim=0:{TOTAL},asetpts=N/SR/TB[voice]')
voice_wav = os.path.join(WORK, 'voice-histoire.wav')
r = run(['ffmpeg', '-y', '-loglevel', 'error', *inputs, '-filter_complex', ';'.join(filters), '-map', '[voice]', '-ar', '48000', '-ac', '1', voice_wav])
if r.returncode: sys.exit(r.stderr)

sfx, bed = os.path.join(WORK, 'sfx.wav'), os.path.join(WORK, 'bed.wav')
mix = (
    '[0:a]pan=stereo|c0=c0|c1=c0,volume=1.0[v];'
    '[v]asplit=3[vm][vk1][vk2];'
    f'[2:a]volume={0.62 * NAPPE:.3f}[b];[b][vk1]sidechaincompress=threshold=0.015:ratio=9:attack=15:release=350:makeup=1[bd];'
    f'[1:a]volume={SFX}[x];[x][vk2]sidechaincompress=threshold=0.03:ratio=3:attack=10:release=200:makeup=1[xd];'
    '[vm][bd][xd]amix=inputs=3:normalize=0:duration=first[m]'
)
ln = 'loudnorm=I=-14:TP=-1.5:LRA=11'
common = ['-i', voice_wav, '-i', sfx, '-i', bed]
p1 = run(['ffmpeg', '-hide_banner', '-nostats', *common, '-filter_complex', mix + f';[m]{ln}:print_format=json[o]', '-map', '[o]', '-f', 'null', '-'])
js = json.loads(p1.stderr[p1.stderr.rindex('{'):p1.stderr.rindex('}') + 1])
ln2 = (f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={js['input_i']}:measured_TP={js['input_tp']}:measured_LRA={js['input_lra']}"
       f":measured_thresh={js['input_thresh']}:offset={js['target_offset']}:linear=true")
final_wav = os.path.join(WORK, 'mix-histoire.wav')
r = run(['ffmpeg', '-y', '-loglevel', 'error', *common, '-filter_complex', mix + f';[m]{ln2},aresample=48000,afade=t=out:st={TOTAL - 0.5:.3f}:d=0.5[o]', '-map', '[o]', '-ac', '2', final_wav])
if r.returncode: sys.exit(r.stderr)

os.makedirs(os.path.dirname(OUT), exist_ok=True)
r = run(['ffmpeg', '-y', '-loglevel', 'error', '-i', VIDEO, '-i', final_wav, '-map', '0:v:0', '-map', '1:a:0',
         '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-t', str(TOTAL), '-movflags', '+faststart', OUT])
if r.returncode: sys.exit(r.stderr)
print(f'{OUT} ({os.path.getsize(OUT) / 1048576:.1f} Mo) · voix : {n} segments · mesure avant normalisation : {js["input_i"]} LUFS')
