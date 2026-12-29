"""Small shared SVG vocabulary. Convert the two OFL pixel faces to paths for GitHub."""
from html import escape
from pathlib import Path
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'assets'
SOURCE = ROOT / 'source'
fonts = [TTFont(next(SOURCE.glob(f'{prefix}*.ttf'))) for prefix in ('jersey', 'silk')]

def lettering(words,x,y,h,fill,small=False,spacing=0,anchor='left',extra=''):
    face = fonts[small]
    scale = h / (625 if small else 750)
    dx = 0
    cmap = face.getBestCmap()
    glyphs = face.getGlyphSet()
    pen = SVGPathPen(glyphs)
    for char in words:
        g = glyphs[cmap[ord(char)]]
        g.draw(TransformPen(pen,(1,0,0,-1,round(dx),0)))
        dx += g.width + spacing / scale
    w = dx * scale - spacing
    x -= {'left':0,'right':w,'middle':w/2}[anchor]
    return f'<path transform="translate({x:g} {y+h:g}) scale({scale:.7g})" fill="{fill}" {extra} d="{pen.getCommands()}"/>'

def rect(x,y,w,h,c,more=''):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}" {more}/>'

def path(d,c,more=''):
    return f'<path fill="{c}" d="{d}" {more}/>'

def put(ident,x=0,y=0,more=''):
    return f'<use xlink:href="#{ident}" x="{x}" y="{y}" {more}/>'

def sprite(pattern,palette,x=0,y=0,size=1):
    src = pattern.strip().split()
    paths = {}
    for i,row in enumerate(src):
        for j,z in enumerate(row):
            if z in palette:
                paths[z] = paths.get(z,'')+f'M{j} {i}h1v1h-1Z'
    return f'<g transform="translate({x} {y}) scale({size})">' + ''.join(path(v,palette[k]) for k,v in paths.items()) + '</g>'

def gradient(name,a,b,horizontal=False):
    axis = 'x2="1" y2="0"' if horizontal else 'x2="0" y2="1"'
    return f'<linearGradient id="{name}" {axis}><stop stop-color="{a}"/><stop offset="1" stop-color="{b}"/></linearGradient>'

def svg(name,w,h,title,desc,defs,style,body):
    doc=f'''<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-labelledby="t d">
<title id="t">{escape(title)}</title><desc id="d">{escape(desc)}</desc>
<defs>{defs}</defs>
<style>{style.strip()}
@media (prefers-reduced-motion: reduce) {{ * {{ animation: none !important; }} }}
</style>
{body}
</svg>'''
    (OUT/f'{name}.svg').write_text(doc)
