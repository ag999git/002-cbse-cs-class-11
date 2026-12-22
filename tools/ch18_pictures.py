"""Chapter 18 online pictures (7 Dec 2026; online plan O-E): the full-colour pictures for the pages.
  c18-col-cake.png            the cake and its recipe, three panels in ink and watercolour (OpenAI, on the approved
                              character sheet; captions by program): made by the chapter's tools/cake_panels_v3.py
  c18-col-three-rights.png    Figure 18.1 (one product page, three rights), drawn by program in colour
  c18-col-credit.png          Figure 18.2 (credit and permission, the four cases)
  c18-col-two-paths.png       Figure 18.5 of book v8 (a changed program under the GPL and under Apache)
  c18-may-i-use.png, c18-credit-line.png   book v8's Figure 18.3 and the credit line (no number), as printed
The printed figures are already drawn in colour (blue, green, orange); here they are copied at their 300 dpi size.
Run from the repository root:  python tools/ch18_pictures.py"""
import shutil
import sys
from pathlib import Path

from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent))
from ch18_common import CH, IMG, ok  # noqa: E402

PAIRS = [('c18-col-cake-v3.png', 'c18-col-cake.png'), ('c18-three-rights-v1.png', 'c18-col-three-rights.png'),
         ('c18-credit-permission-v5.png', 'c18-col-credit.png'), ('c18-two-paths-v1.png', 'c18-col-two-paths.png'),
         # v5 (7 Dec): Figure 18.2 with "Allowed"; the three memory pictures for the Remember-it page
         ('c18-mem-60-20-10-v5.png', 'c18-col-mem-60-20-10.png'),
         ('c18-mem-software-grid-v5.png', 'c18-col-mem-software-grid.png'),
         ('c18-mem-cc-grid-v5.png', 'c18-col-mem-cc-grid.png'),
         # 22 Dec (book v8, online plan ch18-online-plan-v8-1.md, O-B): Figure 18.3 and the credit line, line drawings
         ('c18-may-i-use-v7-2.png', 'c18-may-i-use.png'), ('c18-credit-line-v7-2.png', 'c18-credit-line.png')]
for src, dst in PAIRS:
    s = CH / 'images' / src
    ok(s.exists(), f'missing {s}')
    shutil.copy(s, IMG / dst)
    im = Image.open(IMG / dst)
    ok(im.width >= (800 if '-mem-' in dst else 1500) and im.mode in ('RGB', 'RGBA'), f'{dst}: {im.size} {im.mode}')
    print('copied', dst, im.size)
