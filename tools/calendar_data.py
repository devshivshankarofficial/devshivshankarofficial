"""Fetch just the user's publicly displayed contribution counts. Fail closed on format changes."""
from datetime import date, timedelta
from html.parser import HTMLParser
from pathlib import Path
import re
from urllib.request import Request, urlopen

USER='devshivshankarofficial'
URL=f'https://github.com/users/{USER}/contributions'
FILE=Path(__file__).resolve().parents[1]/'source'/'calendar.csv'

class Calendar(HTMLParser):
    def __init__(self):
        super().__init__()
        self.days={}
        self.counts={}
        self.key=None
    def handle_starttag(self,name,attrs):
        a=dict(attrs)
        if name=='td' and 'data-date' in a:
            self.days[a['id']]=date.fromisoformat(a['data-date'])
        if name=='tool-tip':
            self.key=a.get('for')
    def handle_data(self,s):
        if self.key:
            match=re.match(r'(No|[\d,]+) contributions? on ',s.strip())
            if match:
                n=match[1]
                self.counts[self.key]=0 if n=='No' else int(n.replace(',',''))
    def handle_endtag(self,name):
        if name=='tool-tip':
            self.key=None

def checked(rows):
    if not 365<=len(rows)<=372 or rows[0][0].weekday()!=6:
        raise ValueError('Unexpected GitHub year. Keeping the previous edition.')
    for i,(d,n) in enumerate(rows):
        if d != rows[0][0]+timedelta(days=i) or n<0:
            raise ValueError('Missing date or invalid count.')
    return rows

def parsed(s):
    parser=Calendar()
    parser.feed(s)
    days=checked(sorted((d,parser.counts[key]) for key,d in parser.days.items()))
    total=re.search(r'([0-9,]+)\s+contributions?\s+in the last year',s)
    if not total or int(total[1].replace(',',''))!=sum(n for d,n in days):
        raise ValueError('Header and daily counts disagree.')
    return days

def save(rows):
    FILE.write_text('date,contributions\n'+''.join(f'{d},{n}\n' for d,n in rows))

def load():
    return checked([(date.fromisoformat(row[0]),int(row[1])) for line in FILE.read_text().splitlines()[1:] if (row:=line.split(','))])

if __name__=='__main__':
    req=Request(URL,headers={'User-Agent':f'{USER}/profile-calendar','Accept-Language':'en-US'})
    with urlopen(req,timeout=30) as result:
        rows=parsed(result.read().decode('utf8'))
    if FILE.exists() and rows[-1][0]<load()[-1][0]:
        raise ValueError('Calendar is older than the current snapshot.')
    save(rows)
