"""The animated foreground is all SVG. No runtime fonts, scripts, or remote image dependencies."""
import base64, random
from draw import *

INK = '#131335'
GOLD = '#ffdc83'
CREAM = '#fffada'
def coach(day, end):
    s = ''
    # Car body, couplers, and bogies. Three pixels per unit on the finished artwork.
    s += rect(0,11,96,4,INK)+rect(1,3,92,13,INK)
    s += rect(3,2,87,1,INK)+rect(3,3,87,1,'#ffe6bd')
    s += rect(4,1,21,1,'#302448')+rect(55,1,15,1,'#302448')
    s += rect(2,4,90,10,'#ef5139')+rect(1,5,92,7,'#481e3e')
    s += rect(2,12,90,1,'#ffc67d')+rect(2,14,90,1,'#9e2945')
    for p in [6,73]:
        s+=rect(p,16,14,2,INK)+rect(p+2,16,9,1,'#65416d')
    for k in range(12 if end else 13):
        x=4+k*7
        if k in (1,7):
            s+=rect(x-1,4,7,11,'#a42737')+rect(x,5,5,6,INK)+rect(x+1,6,3,4,'#ffdf8b')
            continue
        s+=rect(x,6,5,5,'#9de4fe' if day else '#ffad51')
        s+=rect(x,6,5,3,'#e5f9ff' if day else '#ffef9f')
        if k in (0,3,4,8,11):
            s+=rect(x+1,8,2,2,'#673253')+rect(x,10,4,1,'#382144')
        if k==5:
            s+=rect(x,6,5,4,'#b97265')
    if end:
        s+=path('M83 2H89V3H91V4H93V6H95V15H93V16H83Z',INK)
        s+=path('M83 3H89V4H91V5H93V7H94V14H83Z','#fa4933')
        s+=path('M86 5H91V6H93V7H94V10H86Z','#391f43')
        s+=rect(87,5,4,1,'#7bb8ec')+rect(88,6,2,1,'#7bb8ec')
        s+=rect(83,12,10,1,'#ffe9a6')
        s+=rect(92,11,3,2,'#fffbdb')
    return s

def station(day):
    name='morning' if day else 'station'
    base64_art=base64.b64encode((SOURCE/(name+'.webp')).read_bytes()).decode()
    art=f'<image width="2172" height="724" xlink:href="data:image/webp;base64,{base64_art}"/>'
    text=lettering('Shiv Shankar Dev',97,169,99,'url(#cream)',extra='id="name"')
    defs=gradient('cream','#fffef3','#ffe9b9')+gradient('glint','#fff6cf','#ffc3b5',True)+text
    defs+='<radialGradient id="halo"><stop stop-color="#fffbdc"/><stop offset=".3" stop-color="#ffbc50" stop-opacity=".75"/><stop offset="1" stop-color="#ff7670" stop-opacity="0"/></radialGradient>'
    defs+='<radialGradient id="clear"><stop stop-color="#62ffd5"/><stop offset="1" stop-color="#03f8da" stop-opacity="0"/></radialGradient>'
    defs+='<linearGradient id="streak"><stop stop-color="#fff"/><stop offset="1" stop-color="#e4d2ff" stop-opacity="0"/></linearGradient>'
    defs+=path('M-3 -17H3V-6H6V-3H17V3H6V6H3V17H-3V6H-6V3H-17V-3H-6V-6H-3Z',CREAM,'id="star"')
    defs+='<g id="car">'+coach(day,False)+'</g><g id="cab">'+coach(day,True)+'</g>'
    # Keep the moving train behind the near railing.
    bars=([1689,1721,1772,1814,1879,1908] if day else [1683,1719,1768,1814,1861,1888])
    defs+='<clipPath id="track">'+rect(0,484,1667,91,'white')
    for i in range(0,len(bars),2):defs+=rect(bars[i],528,bars[i+1]-bars[i],47,'white')
    defs+='</clipPath>'
    css="""
    @keyframes depart {from {transform:translateX(-1180px)} to {transform:translateX(2330px)}}
    .train{transform:translateX(85px);animation:depart 13s linear -4.75s infinite}
    @keyframes clear {0%,6%,94%,100%{opacity:0}9%,89%{opacity:1}}
    .go{opacity:0;animation:clear 13s -4.75s infinite}
    @keyframes glow{0%,100%{opacity:.18}50%{opacity:.92}}
    @keyframes sparkle {0%,32%,63%,100%{opacity:.04;transform:scale(.25)}48%{opacity:1;transform:scale(1)}}
    @keyframes shower {0%,72%{opacity:0;transform:translate(0,0)}74%{opacity:.92}84%,100%{transform:translate(-490px,204px);opacity:0}}
    .meteor {opacity:0;animation:shower 9s linear -6.7s infinite}
    @keyframes heart {0%,36%,64%,100%{opacity:0;transform:translateY(30px)}42%,56%{opacity:1;transform:translateY(-18px)}63%{transform:translateY(-32px);opacity:0}}
    .heart {opacity:0;animation:heart 13s -4.75s ease-out infinite}
    @keyframes wings{0%,100%{transform:scaleY(1)}50%{transform:scaleY(-.6)}}
    @keyframes glide{from{transform:translateX(-200px)}to{transform:translateX(1880px)}}
    @keyframes drift{0%{opacity:0;transform:translate(0,0)}25%,77%{opacity:1}100%{opacity:0;transform:translate(210px,-168px)}}
    @keyframes wink{0%,70%,100%{opacity:.14}80%{opacity:.94}}
    @keyframes caret {0%,48%{opacity:1}49%,100%{opacity:.16}}
    """
    rng=random.Random(66)
    if not day:
        for x,y in [(397,46),(65,71),(898,69),(1047,54),(1240,31),(1136,117),(1373,54),(1622,39),(1701,161),(1067,335),(625,386),(149,361),(76,270),(736,72)]:
            art+=f'<g transform="translate({x} {y})"><g style="animation:sparkle {rng.randrange(3,7)}s ease-in-out -{rng.random()*6:.2f}s infinite">'+put('star')+'</g></g>'
        for x,y,t in [(1250,19,6.7),(1450,16,6.33),(754,5,2.4)]:
            art+=f'<g transform="translate({x} {y})"><g class="meteor" style="animation-delay:-{t}s"><g transform="rotate(-22.6)"><path d="M0 -4L260 -1V1L0 4Z" fill="url(#streak)"/><circle r="6" fill="#fffad4"/></g></g></g>'
        for i in range(25):
            x=rng.randint(25,376);y=rng.randint(512,555)
            art+=rect(x,y,rng.randint(8,36),3,'#ffe095',f'style="animation:wink 4s -{i*.33}s infinite"')
        for x,y in [(1845,33),(1818,257),(1993,650),(2062,297),(1406,178)]+[(73+166*k,618) for k in range(10)]:
            art+=f'<circle cx="{x}" cy="{y}" r="{22 if y<180 or y==618 else 59}" fill="url(#halo)" style="animation:glow {rng.randint(2,5)}s ease -{rng.random()*3:.2f}s infinite"/>'
        for i in range(95):
            x=rng.randrange(398,1648);y=rng.randrange(640,722) if i%2 else rng.randrange(464,549)
            art+=rect(x,y,6,8,rng.choice(['#ffd48c','#ff9787','#86faff']),f'style="animation:wink {rng.randint(4,11)}s ease -{rng.random()*9:.2f}s infinite"')
    else:
        art+='<g style="animation:glide 34s linear -15s infinite">'
        for i,(x,y) in enumerate([(0,76),(77,93),(130,119),(138,58),(208,88)]):
            art+=f'<g transform="translate({x} {y})"><g style="animation:wings 1s ease-in-out -{i*.13}s infinite">'+path('M-21 -10H-11V-7H-4V-3H4V-7H11V-10H21V-6H12V-3H7V1H3V4H-3V1H-7V-3H-12V-6H-21Z','#ffffff')+'</g></g>'
        art+='</g>'
        for i in range(21):
            x=rng.randint(20,433);y=rng.randint(515,564)
            art+=f'<g transform="translate({x} {y}) scale(.6)"><g style="animation:sparkle 3s ease-in-out -{i*.7}s infinite">'+put('star')+'</g></g>'
    art+='<g clip-path="url(#track)"><g class="train"><g transform="translate(0 520) scale(3)">'
    art+=put('cab',more='transform="translate(96 0) scale(-1 1)"')+put('car',96)+put('car',192)+put('cab',288)
    art+='<circle cx="382" cy="12" r="14" fill="url(#halo)"/><circle cx="382" cy="12" r="2" fill="white"/></g></g>'
    art+=path('M0 561H1900V563H0ZM0 568H1900V570H0Z','#171339','opacity=".83"')
    for x in range(10,1900,68):art+=rect(x,556,4,21,INK)
    art+='</g>'
    x=1910 if day else 1877
    art+=f'<g transform="translate({x} 290)" class="go"><circle r="16" fill="#281b36"/><circle cy="39" r="47" fill="url(#clear)"/><circle cy="39" r="14" fill="#10ffd4"/><circle cy="39" r="6" fill="#eaffbf"/></g>'
    art+='<g class="heart">'+sprite("""
    ..kkk...kkk..
    .krrrkkkrrrk.
    krwwrrrrrrrrk
    krwrrrrrrrrrk
    krrrrrrrrrrrk
    .krrrrrrrrpk.
    ..krrrrrrpk..
    ...krrrrpk...
    ....krrpk....
    .....kpk.....
    ......k......
    """,{'r':'#ff5a62','k':'#4c1636','p':'#cd1f51','w':'#ffecc9'},1724,244,4)+'</g>'
    for i in range(30):
        x=rng.randrange(1320,2150) if i%3 else rng.randrange(10,1330)
        y=rng.randrange(392,760) if x>1350 else rng.randrange(612,790)
        z=rng.randint(4,9)
        art+=f'<g style="animation:drift {rng.randint(4,9)}s linear -{i*.47:.2f}s infinite;opacity:0">'+rect(x,y,z,z,GOLD if not day else '#fffac9')+rect(x+z,y-2,z*.6,z*.7,'#fd8a76')+'</g>'
    # Title treatment. A terminal and a blinking input cursor.
    shadow='#14255b' if day else '#191749'
    art+='<g stroke-linejoin="round">'
    art+=put('name',0,11,f'stroke="{shadow}" stroke-width="75"')
    art+=put('name',0,6,'stroke="#d57754" stroke-width="24"')+put('name')
    top = '#162458' if day else '#ffdb8f'
    art+=path('M99 84h10v6h7v7h7v10h-7v7h-7v6H99v-10h6v-5h6v-6h-6v-5h-6Z',top)
    art+=rect(127,112,26,8,top,'style="animation:caret 1.3s steps(1) infinite"')
    art+=lettering('Backend developer',169,87,30,top,True,3)
    # Language symbols
    a='#152255' if day else '#fff3dc'
    for x,lbl in [(98,'Rust'),(320,'Python'),(610,'TypeScript')]:
        art+=lettering(lbl,x+68,323,34,a)
    art+=sprite("""
    ..r.......r..
    r.r.......r.r
    rr..rrrrr..rr
    .rrrrrrrrrrr.
    ..rrkrrrkrr..
    .rrrkrrrkrrr.
    rrrrrrrrrrrrr
    r.r.r...r.r.r
    ..r.r...r.r..
    """,{'r':'#ff8253' if not day else '#ec4331','k':INK},98,323,4)
    art+=sprite("""
    ...bbbbb...
    ..bwbbbbb..
    ..bbbbbbb..
    .....bbbb..
    bbbbbbbbb.y
    bbbbbbbb.yy
    bbb.....yyy
    bb.yyyyyyyy
    b.yyyyyyyyy
    ..yyyy.....
    ..yyyyyyy..
    ..yyyyywy..
    ...yyyyy...
    """,{'b':'#5cdffc' if not day else '#214ca8','w':'white','y':'#ffdb58'},320,315,4)
    art+=rect(610,316,47,47,'#3888fb' if not day else '#1550b1')
    art+=lettering('TS',620,333,21,'white')
    art+='</g>'
    svg(name,2172,724,'Shiv Shankar Dev · Backend developer','Rust, Python, TypeScript. A black cat watches a train cross the city.',defs,css,art)

if __name__=='__main__':
    station(False)
    station(True)
