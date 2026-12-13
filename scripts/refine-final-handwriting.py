"""Restore sampled Latin-letter proportions without changing advances or content."""
from pathlib import Path
import ast,sys,json
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'.tools/font-shapes'))
import pymupdf
from shapely.geometry import LineString
from shapely.ops import unary_union
from shapely.geometry.polygon import orient
from fontTools.ttLib import TTFont
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.pens.transformPen import TransformPen

root=Path(__file__).resolve().parents[1]
tree=ast.parse((root/'scripts/build-sample-handwriting.py').read_text(encoding='utf8'))
maps={}
for node in ast.walk(tree):
    if isinstance(node,ast.Assign):
        for target in node.targets:
            if isinstance(target,ast.Name) and target.id in ('mapping','additional'):
                maps[target.id]=ast.literal_eval(node.value)
sources=[pymupdf.open(p)[0].get_drawings() for p in sys.argv[1:]]
assert len(sources)==2,'Provide both original handwriting samples'
font=TTFont(root/'assets/fonts/PersonalStudyPen.ttf');cmap=font.getBestCmap();glyf=font['glyf']
report=[]
for source,group in zip(sources,('mapping','additional')):
    for char,indices in maps[group].items():
        if not char.isascii() or not char.isalpha():continue
        bounds=pymupdf.Rect(source[indices[0]]['rect'])
        for index in indices[1:]:bounds|=source[index]['rect']
        name=cmap[ord(char)];old=glyf[name];old.recalcBounds(glyf)
        width=old.xMax-old.xMin;height=old.yMax-old.yMin
        ratio=(bounds.width/bounds.height)/(width/height)
        # Bound large changes so adjacent letters never touch or become ambiguous.
        scale=max(.75,min(1.25,ratio))
        advance=font['hmtx'][name][0]
        scale=min(scale,(advance-35)/width)
        center=(old.xMin+old.xMax)/2
        tx=center*(1-scale)
        pen=TTGlyphPen(font.getGlyphSet())
        font.getGlyphSet()[name].draw(TransformPen(pen,(scale,0,0,1,tx,0)))
        glyf[name]=pen.glyph();glyf[name].recalcBounds(glyf)
        font['hmtx'][name]=(advance,glyf[name].xMin)
        report.append({'letter':char,'width_factor':round(scale,4),'sample_ratio':round(bounds.width/bounds.height,4)})
for record in font['name'].names:
    if record.nameID in (1,2,3,4,6,16,17):
        record.string=('Regular' if record.nameID in (2,17) else 'PersonalFinalPen').encode(record.getEncoding())
font.save(root/'assets/fonts/PersonalFinalPen.ttf')
# Genuine alternate n/e/a/r from "Nonlinear" in the second sample heading.
for char,index in {'n':1869,'e':1870,'a':1871,'r':1872}.items():
    d=sources[1][index];pieces=[]
    for item in d['items']:
        if item[0]=='c':
            a,b,c,z=item[1:];points=[]
            for j in range(25):
                t=j/24;q=1-t
                points.append((q**3*a.x+3*q*q*t*b.x+3*q*t*t*c.x+t**3*z.x,q**3*a.y+3*q*q*t*b.y+3*q*t*t*c.y+t**3*z.y))
        elif item[0]=='l':points=[tuple(item[1]),tuple(item[2])]
        else:continue
        pieces.append(LineString(points).buffer(min(d['width'],d['rect'].height*.085)/2,quad_segs=6))
    shape=unary_union(pieces).simplify(.005,preserve_topology=True)
    name=cmap[ord(char)];old=glyf[name];old.recalcBounds(glyf)
    x0,y0,x1,y1=shape.bounds;sy=(old.yMax-old.yMin)/(y1-y0)
    sx=min(sy,(font['hmtx'][name][0]-35)/(x1-x0))
    left=(old.xMin+old.xMax-(x1-x0)*sx)/2
    pen=TTGlyphPen(None)
    for poly in ([shape] if shape.geom_type=='Polygon' else shape.geoms):
        poly=orient(poly,sign=1)
        for ring in [poly.exterior,*poly.interiors]:
            pts=[(round(left+(x-x0)*sx),round(old.yMax-(y-y0)*sy)) for x,y in list(ring.coords)[:-1]]
            pen.moveTo(pts[0])
            for point in pts[1:]:pen.lineTo(point)
            pen.closePath()
    glyf[name]=pen.glyph();glyf[name].recalcBounds(glyf)
    font['hmtx'][name]=(font['hmtx'][name][0],glyf[name].xMin)
for record in font['name'].names:
    if record.nameID in (1,3,4,6,16):record.string='PersonalFinalAlternate'.encode(record.getEncoding())
font.save(root/'assets/fonts/PersonalFinalAlternate.ttf')
(root/'test-results/final-letter-proportions.json').write_text(json.dumps(report,indent=2),encoding='utf8')
print('Refined',len(report),'sampled letters; all advance widths unchanged.')
