"""Converte OTF (contornos CFF) em TTF para o PDF embutir letras como TrueType."""
import sys
from fontTools.ttLib import TTFont,newTable
from fontTools.pens.cu2quPen import Cu2QuPen
from fontTools.pens.ttGlyphPen import TTGlyphPen
for a in sys.argv[1:]:
    src,dst=a.split('='); f=TTFont(src); gs=f.getGlyphSet(); o=f.getGlyphOrder(); G={}
    for n in o:
        p=TTGlyphPen(gs); gs[n].draw(Cu2QuPen(p,max_err=f['head'].unitsPerEm*.0004,reverse_direction=True)); G[n]=p.glyph()
    f['loca']=newTable('loca'); g=f['glyf']=newTable('glyf'); g.glyphOrder=o; g.glyphs=G
    if 'VORG' in f: del f['VORG']
    del f['CFF ']; g.compile(f)
    m=f['hmtx']
    for n in o:
        w,_=m[n]; m[n]=(w,getattr(G[n],'xMin',0) if G[n].numberOfContours else 0)
    x=f['maxp']; x.tableVersion=0x00010000
    for k in('maxZones','maxTwilightPoints','maxStorage','maxFunctionDefs','maxInstructionDefs','maxStackElements','maxSizeOfInstructions'): setattr(x,k,1 if k=='maxZones' else 0)
    x.maxComponentElements=max([len(q.components) for q in G.values() if hasattr(q,'components')]+[0]); x.compile(f)
    p=f['post']; p.formatType=2.0; p.extraNames=[]; p.mapping={}; p.glyphOrder=o; f.sfntVersion='\0\1\0\0'; f.save(dst); print(dst,len(o))
