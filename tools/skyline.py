"""Draw one tower per week and build the accessible alternative from the same CSV."""
import random
from math import sqrt
from draw import *
from calendar_data import load, URL, USER

rows=load()
weeks=[rows[i:i+7] for i in range(0,len(rows),7)]
total=sum(n for d,n in rows)
active=sum(n>0 for d,n in rows)
counts=[sum(n for d,n in week) for week in weeks]
begin=rows[0][0].strftime('%d %b %Y')
end=rows[-1][0].strftime('%d %b %Y')
width=32*len(weeks)
peak=max(counts) or 1
R=random.Random(37)
pick=R.choice
rand=R.randint

def table():
    f=f'''# Contribution skyline

[![Animated contribution skyline](assets/skyline.svg)](README.md)

**{total:,} contributions** on **{active} active days** from {begin} to {end}, as shown on [my public GitHub calendar]({URL}).

Each tower represents one Sunday–Saturday week, from left to right. The final week ends on the snapshot date. Empty weeks leave a gap. Building heights use a square-root scale so quieter weeks are visible. Roof lights, windows and the distant city are decorative.

[Daily counts](source/calendar.csv) · [Back to my profile](README.md)

| Week starting | Contributions | Active days |
|:--|--:|--:|
'''
    for week,n in zip(weeks,counts):
        f+=f"| {week[0][0].strftime('%d %b %Y')} | {n:,} | {sum(c>0 for d,c in week)} |\n"
    (ROOT/'SKYLINE.md').write_text(f)

def cat():
    # Hand-drawn pixel poses share a head and torso, with a four-frame gallop.
    defs=''
    for k in range(4):
        tail=['M12 12H8V11H5V9H3V6H1V10H3V12H6V13H9V14H12Z',
              'M12 11H7V9H4V8H1V10H3V11H5V12H8V13H12Z',
              'M12 11H5V12H3V11H0V13H2V14H7V13H12Z',
              'M12 11H7V10H3V9H1V11H3V12H6V13H12Z'][k]
        feet=['M10 15H7V17H5V19H9V18H11V17H14V15ZM18 15V17H21V19H25V17H23V16H21V15Z',
              'M11 15H10V19H14V18H12V15ZM18 15V19H22V18H20V15Z',
              'M11 15H14V17H17V19H13V18H11ZM18 15V16H16V18H19V17H21V15Z',
              'M10 15V18H8V19H12V17H14V15ZM19 15V18H23V17H21V15Z'][k]
        body=sprite("""
        ............k......k..
        ............kk....kk..
        ............krk..krk..
        ............kkkkkkkk..
        ...........kkkkkkkkkk.
        ...........kkkykkkkyk.
        ...........kkkykkkkyk.
        ............kkkkkkkkk.
        ............rrrrrrr...
        ......kkkkkkrrrrrr....
        ....kkkkkkkkkkkrk.....
        ...kkkkkkkkkkkkkk.....
        ...kkkkkkkkkkkkkk.....
        ...kbbbkkkkkkkkkk.....
        ....kkkkkkkkkkkk......
        """,{'k':'#100c25','b':'#392347','y':'#ffe27e','r':'#ff3537'},7,1)
        scarf=['M19 9H13V8H9V7H6V9H8V10H12V11H19Z','M19 9H14V8H10V9H5V11H12V10H16V11H19Z',
               'M19 9H12V10H7V12H13V11H19Z','M19 9H14V8H11V7H8V8H6V10H12V11H19Z'][k]
        defs+=f'<g id="cat{k}">'+path(tail+feet,'#100c25')+body+path(scarf,'#fc323d')+'</g>'
    return defs

def scene():
    defs=cat()+'<radialGradient id="aura"><stop stop-color="#ffb44e" stop-opacity=".95"/><stop offset="1" stop-color="#f79472" stop-opacity="0"/></radialGradient>'
    defs+='<linearGradient id="sky" x2="0" y2="1"><stop stop-color="#101438"/><stop offset=".37" stop-color="#473890"/><stop offset=".64" stop-color="#df6891"/><stop offset=".82" stop-color="#ffad70"/></linearGradient>'
    defs+='<radialGradient id="haze"><stop stop-color="#ffce7e"/><stop offset="1" stop-color="#ed5975" stop-opacity="0"/></radialGradient>'
    defs+=gradient('sun','#fff2ad','#ff8568')
    defs+=gradient('tower','#302661','#17113c')
    defs+=gradient('slate','#1a285b','#0b1232')
    defs+=gradient('rose','#4a2b63','#1e143d')
    defs+=path('M-3 -9H3V-3H9V3H3V9H-3V3H-9V-3H-3Z','#ffefb1','id="spark"')
    defs+=sprite("""
    .....g.....
    .....g.....
    ....gyg....
    ....gwg....
    ..ggwwwgg..
    ggywwwwwygg
    ..ggwwwgg..
    ....gwg....
    ....gyg....
    .....g.....
    .....g.....
    """,{'g':'#ffa02c','y':'#ffef80','w':'#fffee3'},-22,-22,4).replace('<g ','<g id="coin" ')
    css="""
    @keyframes shine{0%,100%{opacity:.35}50%{opacity:1}}
    @keyframes blink{0%,100%{opacity:.2}50%{opacity:1}}
    @keyframes feet{0%,24.999%{opacity:1}25%,100%{opacity:0}}
    .pose{opacity:0;animation:feet .44s steps(1,end) infinite}
    @keyframes rise{0%,100%{transform:translateY(3px)}50%{transform:translateY(-4px)}}
    .gem{animation:rise 1.8s ease-in-out infinite}
    @keyframes lift{0%,100%{transform:translateY(0);opacity:0}40%{opacity:.92}90%{transform:translateY(-102px);opacity:0}}
    .mote{opacity:0;animation:lift 6s linear infinite}
    @media (prefers-reduced-motion:reduce){.still{opacity:1}}
    """
    img=rect(0,0,width,410,'url(#sky)')
    sx=round(width*.802)
    img+=f'<ellipse cx="{sx}" cy="252" rx="430" ry="244" fill="url(#haze)"/>'
    for i in range(118):
        x=rand(2,width-2); y=rand(7,191)
        if y<96 and (x<565 or x>width-450): continue
        extra=f'style="animation:shine {rand(3,6)}s ease-in-out -{i*.35:.1f}s infinite"'
        img+=put('spark',x,y,extra) if i%12==1 else rect(x,y,pick([2,3,4]),3,pick(['#ffd1b2','#b588fe','#fff4d6']),extra)
    img+=f'<circle fill="url(#sun)" cx="{sx}" cy="250" r="89"/>'
    for i in range(38):
        x=rand(0,width); y=rand(139,268)
        img+='<g opacity=".44">'
        for j in range(3):
            img+=rect(x+rand(-42,41),y+4*j,rand(25,140),4,'#f797a5' if y>181 else '#a95ca6')
        img+='</g>'
    for layer,col in enumerate(['#975494','#603f83']):
        p='';windows=''
        for x in range(-5,width,13):
            y=rand(210+layer*29,285+layer*12)
            w=rand(12,28)
            p+=f'M{x} 324V{y}h{w}V324Z'
            if rand(0,1):
                p+=f'M{x+6} {y}v-9h9v9ZM{x+9} {y}v-16h2v16Z'
            for j in range(4):
                windows+=f'M{x+rand(0,11)} {rand(y+3,314)}h4v4h-4Z'
        img+=path(p,col)+path(windows,'#ffbbbb','opacity=".52"')
    # Equal baselines and identical width for every week. Exclude roof hardware from the height encoding.
    for i,v in enumerate(counts):
        x=i*32+2
        if not v:continue
        height=round(199*sqrt(v/peak))
        top=324-height
        light=pick(['#f6a2af','#fbb474','#62d6de','#c4a5fc'])
        img+=f'<g><title>{weeks[i][0][0].isoformat()} · {v} contributions</title>'
        img+=rect(x,top,28,height,pick(['url(#slate)','url(#tower)','url(#rose)']))
        img+=rect(x+23,top,5,height,'#120d32','opacity=".58"')
        img+=rect(x,top,28,3,light)+rect(x,top+3,2,height-3,'#db638c')
        if height>59:
            img+=rect(x+7,top-8,15,8,'#281d4d')+rect(x+7,top-8,15,2,light)
            if i%3==1 or v==peak:
                img+=rect(x+14,top-24,3,20,'#161132')+rect(x+12,top-25,7,5,'#ff7472','style="animation:blink 2s infinite"')
        win=''
        for j in range(top+9,320,10):
            for k in (5,12,19):
                b=rand(1,10)
                if b<4: continue
                if b==10:win+=f'M{x+k} {j}h4v5h-4Z'
                else:img+=rect(x+k,j,4,5,light if b>=8 else pick(['#704884','#6f519a','#ffda87','#414984']))
        img+=path(win,'#ffecaa',f'style="animation:blink {rand(2,7)}s ease-in-out -{i*.42:.2f}s infinite"')+'</g>'
    # Ledge, lit guardrail and abbreviated month ticks.
    img+=rect(0,324,width,84,'#110e2a')+rect(0,324,width,5,'#f89892')+rect(0,331,width,5,'#6b436b')
    for x in range(0,width,32):img+=rect(x,325,3,11,'#382047')
    months=[(i,week[0][0]) for i,week in enumerate(weeks) if week[0][0].day<=7]
    for i,date in months:
        x=min(width-42,max(42,i*32+21))
        img+=lettering(date.strftime('%b'),x,361,18,'#f9dfcf',True,anchor='middle')
    img+=lettering(f'{total:,} contributions',42,40,39,'#ffefd1')
    img+=lettering(f'{active} active days',width-42,49,21,'#ffc591',True,anchor='right')
    for j in range(28):
        x=rand(0,width)
        img+=rect(x,rand(281,320),4,4,'#fff794',f'class="mote" style="animation-delay:-{j*.83:.1f}s"')
    # The runner and disappearing stars share a clock so they line up on every lap.
    span=width+220
    css+=f'@keyframes run{{from{{transform:translateX(-110px)}}to{{transform:translateX({width+110}px)}}}}'
    jumps=''
    for j,at in enumerate([.1875,.5,.8125]):
        x=round(span*at-110)
        y=229
        t=at*100
        css+=f'''@keyframes collect{j}{{0%,{t-1}%{{opacity:1;transform:scale(1)}}{t}%{{opacity:1;transform:scale(1.45)}}{t+1.5}%,{t+10}%{{opacity:0;transform:translateY(-27px) scale(.6)}}{t+13}%,100%{{opacity:1;transform:scale(1)}}}}'''
        img+=f'<g transform="translate({x} {y})"><g style="animation:collect{j} 16s linear -5s infinite"><g class="gem">'+put('coin')+'</g></g></g>'
        jumps+=f'''{t-3.2}%{{transform:translateY(0);animation-timing-function:cubic-bezier(.33,.66,.67,1)}}{t}%{{transform:translateY(-57px);animation-timing-function:cubic-bezier(.33,0,.67,.33)}}{t+3.2}%{{transform:translateY(0)}}'''
    css+='@keyframes jump{0%,100%{transform:translateY(0)}'+jumps+'}'
    img+='<g style="transform:translateX(450px);animation:run 16s linear -5s infinite"><g style="animation:jump 16s linear -5s infinite"><g transform="translate(-58 246) scale(4)"><ellipse cx="17" cy="10" rx="25" ry="15" fill="url(#aura)"/>'
    for i in range(4):
        img+=f'<g class="pose {"still" if i==0 else ""}" style="animation-delay:-{(4-i)*.11:.2f}s">'+put('cat'+str(i))+'</g>'
    img+='</g></g></g>'
    svg('skyline',width,408,f'{total:,} contributions on {active} days',f'Public GitHub calendar, {begin} to {end}. Each building is one week. A cat collects stars.',defs,css,img)

if __name__=='__main__':
    table()
    scene()
