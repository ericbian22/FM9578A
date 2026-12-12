"""Build a font using individually checked pen strokes from the supplied sample.

Usage: python scripts/build-sample-handwriting.py /path/to/sample.pdf
The source PDF is kept local. Unrepresented characters retain Mynerve outlines.
"""
from pathlib import Path
import sys, math
root=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root/'.tools/font-shapes'))
import pymupdf
from shapely.geometry import LineString
from shapely.ops import unary_union
from shapely.geometry.polygon import orient
from fontTools.ttLib import TTFont
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.pens.basePen import BasePen
from shapely.geometry import Polygon

sources=[pymupdf.open(path)[0].get_drawings() for path in sys.argv[1:]]
drawings=sources[0]
# Each entry was visually checked against the sample, including multi-stroke letters.
mapping={'I':[1], 'n':[2], 't':[3,4], 'e':[6], 's':[7], 'p':[10],
 'o':[19], 'i':[23,24], 'm':[32], 'd':[55],
 'a':[403], 'c':[365], 'r':[564], 'u':[482], 'w':[487], 'h':[491],
 'P':[220], 'R':[304], 'V':[40], 'C':[342],
 '0':[167], '1':[20], '2':[409], '+':[21,22], '=':[25,26],
 '(':[27], ')':[38], '-':[31], '−':[31],
 'q':[918], 'T':[687], 'A':[144], 'F':[2502,2503,2504],
 'x':[2507,2508], 'k':[2643,2644], 'M':[475], '∫':[742],
 'δ':[118], 'μ':[378], 'σ':[408], 'ρ':[466], 'Δ':[597]}
records={char:(0,indices) for char,indices in mapping.items()}
if len(sources)>1:
    additional={'N':[1863,1864,1865], 'l':[1874], 'v':[1877], 'b':[2367],
                'g':[2515], 'f':[2472,2473], 'y':[3243], 'S':[1889], 'L':[3316],
                '3':[3341], '7':[3344], 'β':[1898], '∂':[2573],
                'z':[2059], 'Σ':[3219,3220], '∑':[3219,3220]}
    records.update({char:(1,indices) for char,indices in additional.items()})
font=TTFont(root/'assets/fonts/Mynerve-Regular.ttf')
cmap=font.getBestCmap();glyf=font['glyf']
for char,(source_index,indices) in records.items():
    drawings=sources[source_index]
    bounds=pymupdf.Rect(drawings[indices[0]]['rect'])
    for index in indices[1:]:bounds |= drawings[index]['rect']
    # Tiny source superscripts must not become heavy digits after enlargement.
    cap=bounds.height*(.085 if char.isdigit() else .10) if char.isalnum() else float('inf')
    pieces=[]
    for index in indices:
        d=drawings[index]
        for item in d['items']:
            if item[0]=='c':
                a,b,c,z=item[1:];pts=[]
                for j in range(17):
                    t=j/16;q=1-t
                    pts.append((q**3*a.x+3*q*q*t*b.x+3*q*t*t*c.x+t**3*z.x,
                                q**3*a.y+3*q*q*t*b.y+3*q*t*t*c.y+t**3*z.y))
            elif item[0]=='l':pts=[tuple(item[1]),tuple(item[2])]
            else:continue
            pieces.append(LineString(pts).buffer(min(d['width'],cap)/2,quad_segs=5))
    shape=unary_union(pieces).simplify(.008,preserve_topology=True)
    name=cmap[ord(char)];old=glyf[name];old.recalcBounds(glyf)
    x0,y0,x1,y1=shape.bounds
    sx=(old.xMax-old.xMin)/(x1-x0);sy=(old.yMax-old.yMin)/(y1-y0)
    left=old.xMin
    if char=='1':
        sx=min(sx,sy)
        left=old.xMin+((old.xMax-old.xMin)-(x1-x0)*sx)/2
    pen=TTGlyphPen(None)
    polys=[shape] if shape.geom_type=='Polygon' else list(shape.geoms)
    for poly in polys:
        # PDF has downward-positive y. Reflection reverses winding.
        poly=orient(poly,sign=1.0)
        for ring in [poly.exterior,*poly.interiors]:
            coords=list(ring.coords)[:-1]
            pts=[(round(left+(x-x0)*sx),round(old.yMax-(y-y0)*sy)) for x,y in coords]
            if len(pts)<3:continue
            pen.moveTo(pts[0])
            for point in pts[1:]:pen.lineTo(point)
            pen.closePath()
    glyf[name]=pen.glyph()
# Keep untraced digits at a consistent regular pen weight, never synthetic bold.
class Contours(BasePen):
    def __init__(self, gs): super().__init__(gs); self.rings=[]; self.points=[]
    def _moveTo(self,p): self.points=[p]
    def _lineTo(self,p): self.points.append(p)
    def _curveToOne(self,b,c,d):
        a=self._getCurrentPoint()
        for j in range(1,17):
            t=j/16;q=1-t
            self.points.append(tuple(q**3*a[k]+3*q*q*t*b[k]+3*q*t*t*c[k]+t**3*d[k] for k in (0,1)))
    def _qCurveToOne(self,b,c):
        a=self._getCurrentPoint()
        for j in range(1,17):
            t=j/16;q=1-t
            self.points.append(tuple(q*q*a[k]+2*q*t*b[k]+t*t*c[k] for k in (0,1)))
    def _closePath(self):
        if len(self.points)>2:self.rings.append(Polygon(self.points).buffer(0))
    def _endPath(self): self._closePath()
for digit in '45689':
    name=cmap[ord(digit)];pen=Contours(font.getGlyphSet());font.getGlyphSet()[name].draw(pen)
    shape=pen.rings[0]
    for ring in pen.rings[1:]:shape=shape.symmetric_difference(ring)
    thickness=2*shape.area/shape.length
    target=(shape.bounds[3]-shape.bounds[1])*.075
    shape=shape.buffer(-max(0,(thickness-target)/2),join_style=1)
    assert not shape.is_empty
    out=TTGlyphPen(None)
    for poly in ([shape] if shape.geom_type=='Polygon' else shape.geoms):
        poly=orient(poly,sign=-1)
        for ring in [poly.exterior,*poly.interiors]:
            points=[(round(x),round(y)) for x,y in list(ring.coords)[:-1]]
            out.moveTo(points[0])
            for point in points[1:]:out.lineTo(point)
            out.closePath()
    glyf[name]=out.glyph()
for record in font['name'].names:
    if record.nameID in (1,2,3,4,6,16,17):
        record.string=('Regular' if record.nameID in (2,17) else 'PersonalStudyPen').encode(record.getEncoding())
font.save(root/'assets/fonts/PersonalStudyPen.ttf')
print(f'Built font with {len(records)} verified sample characters; remaining characters use fallback outlines.')
