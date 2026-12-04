from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit, unquote
ROOT=Path(__file__).resolve().parents[1]/'docs'
class Check(HTMLParser):
    def __init__(self): super().__init__(); self.links=[]; self.ids=[]; self.h1=0; self.robots=False; self.names=[]; self.labels=[]
    def handle_starttag(self, tag, attrs):
        a=dict(attrs)
        if 'id' in a:self.ids.append(a['id'])
        if tag=='label' and 'for' in a:self.labels.append(a['for'])
        if tag=='h1':self.h1+=1
        if tag=='meta' and a.get('name')=='robots' and 'noindex' in a.get('content',''):self.robots=True
        if tag in ('input','select','textarea') and 'name' in a:self.names.append(a['name'])
        for key in ('href','src'):
            if key in a:self.links.append(a[key])
files=list(ROOT.rglob('*.html')); total=0; errors=[]
for f in files:
    p=Check();p.feed(f.read_text(encoding='utf-8'))
    if not p.robots:errors.append(f'{f}: missing noindex')
    if f.parent!=ROOT and p.h1!=1:errors.append(f'{f}: expected one h1')
    if len(p.ids)!=len(set(p.ids)):errors.append(f'{f}: duplicate ids')
    if any(x not in p.ids for x in p.labels):errors.append(f'{f}: broken label')
    if p.names:errors.append(f'{f}: unexpected form field names')
    for url in p.links:
        u=urlsplit(url)
        if u.scheme or u.netloc:continue
        total+=1; target=(f.parent/unquote(u.path)).resolve() if u.path else f
        if not target.is_file() or not target.is_relative_to(ROOT):errors.append(f'{f}: missing {url}')
        elif u.fragment:
            q=Check();q.feed(target.read_text());
            if u.fragment not in q.ids:errors.append(f'{f}: missing anchor {url}')
if errors:raise SystemExit('\n'.join(errors))
print(f'PASS: {len(files)} HTML files; {total} internal resource/anchor references; noindex, headings, labels, IDs and demo form field safety.')
