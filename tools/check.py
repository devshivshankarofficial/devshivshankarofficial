"""Check the profile assets, published day/week totals, and the SQL puzzle."""
import re
import sqlite3
from xml.etree import ElementTree as ET
from pathlib import Path
from calendar_data import load

base=Path(__file__).resolve().parents[1]
doc=(base/'README.md').read_text()
for rel in re.findall(r'(?:srcset|src|href)="([^"]+)"',doc):
    if not rel.startswith('https://'):
        assert (base/rel).is_file(),rel
for file in (base/'assets').glob('*.svg'):
    tree=ET.parse(file)
    ids=[e.get('id') for e in tree.iter() if e.get('id')]
    assert len(ids)==len(set(ids)),file
    for item in tree.iter():
        assert not item.tag.endswith(('script','foreignObject'))
        url=item.get('{http://www.w3.org/1999/xlink}href')
        if url:
            assert url.startswith('data:image/webp;base64,') or url[1:] in ids,file
    assert 'prefers-reduced-motion' in file.read_text(),file

rows=load()
summary=(base/'SKYLINE.md').read_text()
totals=[int(c.replace(',','')) for c in re.findall(r'^\| [^|]+ \| ([0-9,]+) \|',summary,re.M)]
assert totals == [sum(c for _,c in rows[i:i+7]) for i in range(0,len(rows),7)]
assert f"{sum(totals):,} contributions" in (base/'assets'/'skyline.svg').read_text()
sql=doc.split('```sql\n',1)[-1].split('```')[0]
db=sqlite3.connect(':memory:')
db.executescript("""
CREATE TABLE payments (id INTEGER PRIMARY KEY, order_id INTEGER, state TEXT, cents INTEGER);
CREATE TABLE items (id INTEGER PRIMARY KEY, order_id INTEGER);
INSERT INTO payments VALUES (1,1,'captured',4900);
INSERT INTO items VALUES (1,1),(2,1);
""")
assert db.execute(sql).fetchall()==[(1,9800)]
assert db.execute(sql.replace('JOIN items','JOIN (SELECT DISTINCT order_id FROM items)')).fetchall()==[(1,4900)]
print(f'{len(rows)} calendar days, {len(totals)} weeks, {sum(totals)} contributions. SVG and SQLite checks passed.')
