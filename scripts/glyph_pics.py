import fontforge # type: ignore
import sys
import os
import shutil

font = fontforge.open(sys.argv[1])
dir = sys.argv[2] if len(sys.argv) >= 3 else font.fontname
os.makedirs(dir, exist_ok=True)
shutil.rmtree(dir)
os.makedirs(dir)

for g in font.glyphs():
	if g.unicode == -1: continue
	g.export(f'{dir}/{hex(g.unicode)[2:].rjust(4, "0")}.png')
