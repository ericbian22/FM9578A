"""Build repeatable handwritten alternates; preserve Unicode and advance widths.

Derived from Mynerve (SIL OFL). Only outlines and font names change.
"""
from pathlib import Path
from fontTools.ttLib import TTFont
import math, random

root = Path(__file__).resolve().parents[1]
source = root / 'assets/fonts/Mynerve-Regular.ttf'
for variant in range(1, 6):
    font = TTFont(source)
    rng = random.Random(957800 + variant)
    upm = font['head'].unitsPerEm
    for name in font.getGlyphOrder():
        glyph = font['glyf'][name]
        if glyph.isComposite() or glyph.numberOfContours <= 0:
            continue
        coordinates = glyph.coordinates
        phase = rng.uniform(0, 2 * math.pi)
        slant = rng.uniform(-.025, .025)
        ax, ay = rng.uniform(.003, .008)*upm, rng.uniform(.002, .005)*upm
        for i, (x, y) in enumerate(coordinates):
            # A smooth displacement preserves connected strokes and counters.
            dx = slant*y + ax*math.sin(2*math.pi*y/upm + phase)
            dy = ay*math.sin(2*math.pi*x/upm + phase)
            coordinates[i] = (round(x+dx), round(y+dy))
    family = f'StudyPen{variant}'
    for record in font['name'].names:
        if record.nameID in (1, 2, 3, 4, 6, 16, 17):
            value = 'Regular' if record.nameID in (2, 17) else family
            record.string = value.encode(record.getEncoding())
    font.save(root / f'assets/fonts/{family}.ttf')
print('Built five OFL handwriting alternates with unchanged character maps and advances.')
