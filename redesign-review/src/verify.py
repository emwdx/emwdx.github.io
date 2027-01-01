"""Offline link and media audit. Run after build.py."""
import csv,json
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit,unquote

root=Path(__file__).resolve().parents[1]
site=root/'preview'
stories=json.loads((root/'src/stories.json').read_text())
class Audit(HTMLParser):
    def __init__(self,path):
        super().__init__()
        self.ids=set()
        self.urls=[]
        self.headings=[]
        self.feed(path.read_text())
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if 'id' in a:
            assert a['id'] not in self.ids,(page,a)
            self.ids.add(a['id'])
        if tag=='img':assert a.get('alt')
        if tag in ('h1','h2','h3'):self.headings.append(tag)
        for prop in ['href','src']:
            if prop in a:self.urls.append((a[prop],a.get('alt','')))

pages={}
for page in sorted(site.glob('*/*.html')):
    pages[page]=Audit(page)
    assert pages[page].headings.count('h1')==1,page
    assert 'mailto:' not in page.read_text()
    assert '{media' not in page.read_text()
assert len(pages)==3*(len(stories)+13)+3,len(pages)
rows=[]
for page,audit in pages.items():
    for url,alt in audit.urls:
        u=urlsplit(url)
        if u.scheme:
            assert u.scheme=='https',url
        else:
            target=(page.parent/unquote(u.path)).resolve() if u.path else page
            assert target.is_relative_to(site) and target.is_file(),(url,page)
            if u.fragment:assert unquote(u.fragment) in pages[target].ids,(url,page)
        rows.append((str(page.relative_to(site)),url,alt))
    if page.name=='index.html':
        assert all(p['id'] in audit.ids for p in stories)
        assert page.read_text().count('I tinker with things')==1
with (root/'review/links.csv').open('w') as f:
    writer=csv.writer(f)
    writer.writerow(['Page','URL','Image alternative'])
    writer.writerows(rows)
with (root/'review/media.csv').open('w') as f:
    writer=csv.writer(f)
    writer.writerow(['Asset','Bytes'])
    for path in sorted((site/'assets').iterdir()):
        writer.writerow([path.name,path.stat().st_size])
print(len(pages),'pages;',len(rows),'references;',len(set(r[1] for r in rows if r[1].startswith('https:'))),'external URLs inventoried')

