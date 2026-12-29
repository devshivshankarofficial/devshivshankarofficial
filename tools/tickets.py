from draw import *
import random

def ticket(sql):
    ink='#192040' if sql else '#2d1939'
    shadow='#2a938c' if sql else '#d25b47'
    mid='#71cebd' if sql else '#ffa25f'
    bright='#bbfbe1' if sql else '#ffe59d'
    ids='counterrow' if sql else 'quantumcart'
    label='Counterrow' if sql else 'QuantumCart'
    route='02   SQL Testing' if sql else '01   Checkout'
    stack='Python  /  SQLite' if sql else 'Rust  /  Axum  /  PostgreSQL'
    w=840;h=252
    shape='M16 0H684V9H692V16H708V9H716V0H824V8H832V16H840V108H826V116H818V136H826V144H840V236H832V244H824V252H716V243H708V236H692V243H684V252H16V244H8V236H0V144H14V136H22V116H14V108H0V16H8V8H16Z'
    defs=gradient('paper',bright,mid,True)+f'<clipPath id="frame"><path d="{shape}"/></clipPath>'
    art=path(shape,shadow)+f'<g clip-path="url(#frame)" transform="translate(0 -6)">'+path(shape,'url(#paper)')
    art+=rect(701,0,146,252,'#fff2d2','opacity=".45"')
    art+=path('M700 20V242','none',f'stroke="{ink}" stroke-dasharray="11 9" stroke-width="4"')
    r=random.Random(2)
    d=''
    for i in range(38,214,8):
        for j in range(36,179,8):
            if r.random()>.8:d+=f'M{i} {j}h3v3h-3Z'
    art+=path(d,shadow,'opacity=".34"')
    art+=lettering(route,224,43,17,ink,True,1.4)
    art+=lettering(label,224,90,50,ink)
    art+=lettering(stack,224,186,22,ink)
    art+=path('M741 41H788V88H776V62L742 96L733 87L767 53H741Z',ink)
    for y in [120,125,133,137,146,156,161,172,182,189,198,203,211]:
        art+=rect(735,y,57,r.choice([2,3,4,6]),ink)
    if not sql:
        # A packed parcel floating over a live conveyor
        art+=rect(59,191,127,9,shadow)
        art+=rect(51,175,144,21,ink)+rect(56,171,134,29,ink)
        art+=rect(57,178,132,15,'#575074')
        for x in range(63,189,24):
            art+=rect(x,180,12,11,ink)+rect(x,180,7,6,'#a6a6d9','class="bearing"')
        art+='<g class="parcel">'+sprite("""
        .........kkk.........
        .......kkwwwkk.......
        .....kkwwwwgggkk.....
        ...kkwwwbbggggggkk...
        .kkwwwbbggggggggggkk.
        kwwwbbgggggggggggggrk
        kkoowwwgggggggrrrrkks
        kokkoooowwgrrrrkkrrrk
        koookkooggggrkkrrrrrk
        koooottkkggkkrrmrrrsk
        kgooottookkkrrmmrrrsk
        kgoootooookrmmmmrrrsk
        kgooooooookrmmmrrrssk
        kgooooooookrmmrrrrssk
        kgowwwooookrmmrrrrssk
        .kkowwwooOkrrrrrsskk.
        ...kkowoookrrrsskk...
        .....kkOOOkrrskk.....
        .......kkOksskk......
        .........kkk.........
        """,{'k':ink,'w':'#fff8d9','g':'#ffc85a','o':'#ff953a','O':'#fc682f','b':'#c57546','r':'#d64a2d','s':'#ab3441','t':'#ab4a3d','m':'#ffbe50'},60,38,6)+'</g>'
    else:
        # A database stack and a moving magnifier
        art+=rect(64,194,114,8,shadow)
        for j in (2,1,0):
            art+=f'<g transform="translate(0 {j*43})">'
            art+=path('M55 51H68V44H82V38H146V44H160V51H171V94H160V100H146V106H82V100H68V94H55Z',ink)
            art+=path('M62 58H164V87H157V93H143V99H85V93H71V87H62Z','#6160c7')
            art+=rect(72,60,14,31,'#969fff')+rect(100,85,8,8,'#73ffcf',f'style="animation:status 3s steps(1) -{j}s infinite"')
            art+=path('M62 62H72V69H86V75H143V69H157V62H164V51H62Z',ink)
            art+=path('M64 55H73V50H86V44H142V50H156V55H162V60H151V64H140V68H89V64H76V60H64Z','#aaaafe')
            art+=rect(89,46,38,6,'#ebe9ff')+'</g>'
        art+='<g class="lens">'+sprite("""
        ....kkkkkk........
        ...kwwwwwwk.......
        ..kwkwbbbok.......
        .kwkbbbwbbok......
        kwwbbbwbbbbok.....
        kwbbwwbbbbbok.....
        kwbwwbbbbbbok.....
        kwbbbbbbbbbok.....
        kwbbbbbbbbbOk.....
        kokbbbbbbbkok.....
        .kokbbbbbkokk.....
        ..koooooookrkk....
        ...kkkkkkkkrrkk...
        ..........kkrrkk..
        ...........kkrrkk.
        ............kkrrkk
        .............kkkk.
        ..............kk..
        """,{'k':ink,'w':'#ffffff','b':'#75dbff','o':'#ffc440','O':'#ee682d','r':'#ed6d39'},106,110,5)+'</g>'
    art+='<g class="spark">'+path('M49 42H56V54H67V61H56V72H49V61H38V54H49ZM183 81H190V91H198V98H190V108H183V98H174V91H183Z','#fffef0')+'</g></g>'
    css="""
    @keyframes search{0%,100%{transform:translate(0,0)}32%{transform:translate(-29px,-28px)}63%{transform:translate(0,-47px)}}
    @keyframes bob{0%,100%{transform:translateY(6px)}50%{transform:translateY(-4px)}}
    @keyframes blink{0%,80%,100%{opacity:.18}90%{opacity:1}}
    @keyframes status{0%,50%{opacity:1}70%,100%{opacity:.15}}
    .lens{animation:search 6s ease-in-out infinite}
    .parcel{animation:bob 3s ease-in-out infinite}
    .bearing{animation:status 1.7s infinite}
    .spark{animation:blink 3.7s ease-in-out infinite}
    """
    svg(ids,w,h,label,stack,defs,css,art)

if __name__=='__main__':
    ticket(False)
    ticket(True)
