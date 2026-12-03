#!/usr/bin/env python3
"""PDF « images » : une page JPEG par slide PNG (usage : pdf-images.py <dossier carrousel> [sortie.pdf]).
Pourquoi : le PDF vectoriel de render.mjs affiche du rose dans certains lecteurs mobiles
(dégradés transparents mal rendus). Une image par page s'affiche partout pareil."""
import sys, glob, os
from PIL import Image
d = sys.argv[1]
out = sys.argv[2] if len(sys.argv) > 2 else os.path.join(d, 'out', 'carrousel-images.pdf')
ims = [Image.open(f).convert('RGB') for f in sorted(glob.glob(os.path.join(d, 'out', 'slide-*.png')))]
ims[0].save(out, save_all=True, append_images=ims[1:], resolution=96, quality=92)
print(out, len(ims), 'pages')
