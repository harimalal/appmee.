# SCRIPT — Reel n°11 « Le match » (quel outil vidéo IA prendre)
Concept demandé par Hari (28/11/2026) : partir d'un comparatif, sans les notes, en format « si tu veux ça → prends ça », sans explication ; outils à gauche (logo + nom), grille de besoins à droite, le logo vole dans sa case ; puis par métier, puis les red flags.
Fichier : `out/reel-match.mp4` → `CONTENT/REELS_INSTAGRAM/reel-instagram-reflexia-11.mp4` · couverture « Le match » / « Si tu veux ça → prends ça » · sans musique, bruitages bas · 1080×1920 · 30 i/s · **45,2 s** · −14,1 LUFS · fond bleu-noir reflet.
Voix : Gemini TTS, Charon, `gemini-3.1-flash-tts-preview`, tempo 1,16 (8 appels facturés : 7 phrases + reprise de la phrase des pièges, « Lumen5 » écrit « Lumen cinq » pour la voix).

## Source unique
`src/content/blog/compare_2026-08-07_video-ia-generation-montage-2026.md` (« HeyGen, CapCut ou Descript : quel outil vidéo IA choisir ? »).
| Partie | Bloc de l'article | Matchs (1er outil cité ; 2e entre parenthèses, non montré) |
|---|---|---|
| Si tu veux… | « 6 usages incontournables » | Formation → Synthesia (HeyGen) · Pub → Runway ML (InVideo AI) · Vidéos courtes → CapCut (Pictory) · Podcast → Descript (CapCut) · Traduire tes vidéos (doublage multilingue) → HeyGen (Synthesia) · Article en vidéo (repurposing blog/webinaire) → Pictory (Lumen5) |
| Selon ton métier | « Recommandations par profil » | Créateur solo réseaux → CapCut · Équipe formation / L&D → Synthesia · Marque multilingue → HeyGen · Motion designer / pub → Runway ML · Podcaster → Descript · Marketeur pressé → InVideo AI (Pictory) |
| Pièges | « Red flags à éviter » | InVideo AI → crédits mangés (« piège à crédits ») · Synthesia → cher (« cher pour ce que c'est ») · Lumen5 → techno datée · Runway ML → vidéos ratées (« fiabilité inégale », générations jugées inutilisables) |
Notes /20, prix et étoiles du comparatif : volontairement non montrés.

## Texte lu
1. Tu veux faire des vidéos avec l'IA, mais tu ne sais pas quel outil prendre ? Voilà le match !
2. Une formation ? Synthesia. Une pub ? Runway. Des vidéos courtes ? CapCut. Un podcast ? Descript. Traduire tes vidéos ? HeyGen. Un article en vidéo ? Pictory.
3. Et selon ton métier.
4. Créateur solo ? CapCut. Équipe formation ? Synthesia. Marque multilingue ? HeyGen. Motion designer ? Runway. Podcaster ? Descript. Marketeur pressé ? InVideo.
5. Et attention aux pièges.
6. InVideo mange tes crédits. Synthesia coûte cher. Lumen5 a vieilli. Et Runway rate parfois ses vidéos.
7. Tu veux le match pour tes outils ? Commente « match », et je t'envoie le comparatif !

## Mise en scène
Colonne des 8 outils à gauche (pastille + nom ; ceux de la partie en cours à pleine opacité, la ligne de l'outil nommé s'allume en jaune). Grille de cases à droite : la case apparaît à la question, la pastille de l'outil vole en arc depuis la colonne **au moment où son nom est dit** (instants relevés sur les silences de la voix, `ffmpeg silencedetect`), la case passe au vert et le nom s'inscrit. Pièges : 4 cases à bord rouge, le logo arrive, la case tremble, croix rouge. CTA « match ».

## Limites
- **Logos : pastilles à l'initiale aux couleurs choisies par nous, pas les vrais logos.** Les sites des éditeurs et le service d'icônes de Google sont bloqués depuis le bac à sable ; la récupération via ElevenLabs demande une autorisation que je n'ai pas pu obtenir pendant la production. Dès l'autorisation donnée, je remplace les pastilles par les vrais logos (aucune nouvelle voix).
- Simplification : chaque besoin garde le 1er outil cité ; le 2e est listé ci-dessus.
- Les red flags sont résumés en deux ou trois mots.
- Transcription du mixage : 0,974 (« InVideo » parfois entendu « une vidéo » par la transcription automatique).

## Contrôles
`qa.cjs` vert (« 5 » autorisé : nom de marque Lumen5) · chevauchements 0 sur 452 instants · 45,2 s · −14,1 LUFS · freezedetect 0 · transcription 0,974.
