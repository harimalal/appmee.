import asyncio, json, os, subprocess, edge_tts
V={'Léa':('fr-FR-VivienneMultilingualNeural','+2%','+0Hz'),'pensee':('fr-FR-VivienneMultilingualNeural','-8%','-2Hz'),
   'Sofia':('fr-CH-ArianeNeural','+0%','+0Hz'),'Marc':('fr-FR-HenriNeural','+5%','+0Hz'),'Karim':('fr-FR-RemyMultilingualNeural','+3%','+0Hz')}
# (plan, voix, texte lu, sous-titres)
L=[
(1,'pensee',"Mardi, quatorze heures douze. Une journée ordinaire.",["Mardi, 14 h 12.","Une journée ordinaire."]),
(2,'pensee',"Vu d'ici, je travaille. Comme tout le monde.",["Vu d'ici, je travaille.","Comme tout le monde."]),
(3,'pensee',"Oh non… ça recommence.",["Oh non… ça recommence."]),
(4,'pensee',"Comme un poing qui se referme.",["Comme un poing qui se referme."]),
(5,'Sofia',"Tu as l'air fatiguée, toi.",["Tu as l'air fatiguée, toi."]),
(6,'Léa',"Ça va, merci !",["Ça va, merci !"]),
(7,'pensee',"Fatiguée… si c'était que ça.",["Fatiguée… si c'était que ça."]),
(8,'Marc',"Tu peux me finir ça pour seize heures ?",["Tu peux me finir ça pour 16 h ?"]),
(9,'Léa',"Oui, bien sûr !",["Oui, bien sûr !"]),
(10,'pensee',"Tenir jusqu'à seize heures. Une minute à la fois.",["Tenir jusqu'à 16 h.","Une minute à la fois."]),
(11,'pensee',"Mon kit de poche. Personne ne sait qu'il existe.",["Mon kit de poche.","Personne ne sait qu'il existe."]),
(12,'Karim',"Encore une pause ?",["Encore une pause ?"]),
(13,'Léa',"Cinq minutes !",["Cinq minutes !"]),
(14,'pensee',"Marcher droit. Ne rien montrer.",["Marcher droit.","Ne rien montrer."]),
(15,'pensee',"Ici, personne ne regarde. Je peux respirer.",["Ici, personne ne regarde.","Je peux respirer."]),
(16,'pensee',"Et si je le disais, tout simplement ?",["Et si je le disais,","tout simplement ?"]),
(17,'Léa',"J'ai besoin de dix minutes. Je reprends à quinze heures.",["J'ai besoin de dix minutes.","Je reprends à 15 h."]),
(18,'Marc',"Pas de souci. Prends-les.",["Pas de souci.","Prends-les."]),
(19,'pensee',"C'était juste une phrase à dire.",["C'était juste une phrase à dire."]),
(20,'Léa',"La douleur n'a pas besoin d'être visible, pour être réelle.",["La douleur n'a pas besoin d'être visible","pour être réelle."]),
(21,'pensee',"Douleur au travail : que faire sur le moment ? Le carrousel complet est en lien en bio.",["Le carrousel complet : lien en bio."]),
]
async def one(n,who,text,subs):
    voice,rate,pitch=V[who]; words=[]
    c=edge_tts.Communicate(text,voice,rate=rate,pitch=pitch,proxy=os.environ.get('HTTPS_PROXY'),boundary='WordBoundary')
    with open(f'voix/{n:02d}.mp3','wb') as f:
        async for ch in c.stream():
            if ch['type']=='audio': f.write(ch['data'])
            elif ch['type']=='WordBoundary': words.append([ch['offset']/1e7,ch['duration']/1e7,ch['text']])
    return {'n':n,'who':who,'subs':subs,'words':words}
async def main():
    out=[]
    for l in L: out.append(await one(*l))
    for o in out:
        subprocess.run(['ffmpeg','-y','-loglevel','error','-i',f"voix/{o['n']:02d}.mp3",'-ac','1','-ar','48000',f"voix/{o['n']:02d}.wav"],check=True)
    json.dump(out,open('voix.json','w'),ensure_ascii=False,indent=1)
    for o in out: print(o['n'],o['who'],len(o['words']),round(o['words'][-1][0]+o['words'][-1][1],2) if o['words'] else 'AUCUN')
asyncio.run(main())
