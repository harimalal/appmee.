import json,subprocess,os
FPS=30
plans=json.load(open('plans.json'));os.makedirs('seg',exist_ok=True);lst=[]
for p in plans:
    i=f"{p['n']:02d}";n=int(round(p['d']*FPS))
    z=f"1+0.07*on/{n}" if p['n']%2 else f"1.07-0.07*on/{n}"
    fc=(f"[0:v]scale=2160:3840:force_original_aspect_ratio=increase:flags=lanczos,crop=2160:3840,"
        f"zoompan=z='{z}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={n}:s=1080x1920:fps={FPS}[bg];"
        f"[1:v]format=rgba,fade=t=in:st={0 if p['n']==1 else 0.12}:d=0.18:alpha=1[t];[bg][t]overlay=0:0:shortest=1,format=yuv420p[v]")
    out=f"seg/{i}.mp4"
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i',f"../plans/{p['src']}.jpg",'-loop','1','-framerate',str(FPS),'-i',f"text/{i}.png",
        '-filter_complex',fc,'-map','[v]','-frames:v',str(n),'-c:v','libx264','-crf','21','-preset','medium',out],check=True)
    lst.append(f"file '{out}'")
open('list.txt','w').write('\n'.join(lst))
subprocess.run(['ffmpeg','-y','-loglevel','error','-f','concat','-i','list.txt','-c','copy','-movflags','+faststart','animatique.mp4'],check=True)
