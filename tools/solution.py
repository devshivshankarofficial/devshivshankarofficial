"""A script-free animated explanation for the winning answer."""
from draw import *
ink='#141332';cream='#fff5cf';mint='#88edce';gold='#ffbe78';red='#ff828d'
css="""
@keyframes pulse{0%,20%,100%{opacity:.78}35%,78%{opacity:1}}
@keyframes dash{from{stroke-dashoffset:48}to{stroke-dashoffset:0}}
@keyframes flash{0%,55%,100%{opacity:.72}66%,92%{opacity:1}}
.flow{animation:dash .8s linear infinite}
.row{animation:pulse 5s ease-in-out infinite}
.total{animation:flash 5s ease-in-out infinite}
"""
s=rect(0,0,1250,288,ink)
for i,(label,x,c) in enumerate([('Paid',165,mint),('After JOIN',625,gold),('Reported',1080,red)]):
    s+=lettering(label,x,34,19,c,True,anchor='middle')
s+=lettering('$49',165,135,61,cream,anchor='middle')
s+='<g class="total">'+lettering('$98',1080,135,61,red,anchor='middle')+'</g>'
for i in range(2):
    y=118+96*i
    s+=f'<g class="row" style="animation-delay:{i*.46}s">'
    s+=path(f'M269 166H350V{y}H433 M817 {y}H905V166H972','none',f'class="flow" stroke="{gold}" stroke-width="5" stroke-dasharray="14 10"')
    s+=rect(435,y-36,380,72,gold)
    s+=lettering(f'Ticket 0{i+1}',461,y-15,30,ink)+lettering('$49',783,y-15,30,ink,anchor='right')
    s+='</g>'
svg('join',1250,288,'Two items double the reported amount','One payment of 49 dollars matches two items. The sum is 98 dollars.', '',css,s)
