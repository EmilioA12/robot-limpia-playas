"""Verifica enlaces internos del sitio generado y sus fragmentos."""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit,unquote
import sys
ROOT=Path(__file__).resolve().parents[1]/'docs'
class Scan(HTMLParser):
 def __init__(self):super().__init__();self.links=[];self.ids=set()
 def handle_starttag(self,tag,attrs):
  a=dict(attrs)
  if 'id' in a:self.ids.add(a['id'])
  for k in ('href','src'):
   if k in a:self.links.append(a[k])
scans={}
for f in ROOT.rglob('*.html'):
 s=Scan();s.feed(f.read_text(encoding='utf-8'));scans[f.resolve()]=s
errors=[];count=0
for f,s in scans.items():
 for link in s.links:
  u=urlsplit(link)
  if u.scheme or u.netloc:continue
  dest=(f.parent/unquote(u.path)).resolve() if u.path else f
  if not dest.is_file():errors.append(f'{f.name}: falta {link}')
  elif u.fragment and dest in scans and unquote(u.fragment) not in scans[dest].ids:errors.append(f'{f.name}: ancla ausente {link}')
  count+=1
print(f'{len(scans)} HTML revisados, {count} enlaces internos, {len(errors)} errores.')
for e in errors:print(e)
sys.exit(bool(errors))
