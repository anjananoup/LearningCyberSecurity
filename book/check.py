"""Check the built site: broken links, missing anchors, unbalanced tags, leftover markdown.

    python book/check.py .
"""
import pathlib, re, sys, html.parser
root = pathlib.Path(sys.argv[1])
files = [root/'index.html'] + sorted((root/'book').glob('*.html')) + [root/'bn'/'index.html'] + sorted((root/'bn'/'book').glob('*.html'))
problems = []
class P(html.parser.HTMLParser):
    def __init__(s):
        super().__init__(); s.stack=[]; s.links=[]; s.ids=set()
    def handle_starttag(s, t, a):
        a=dict(a)
        if 'id' in a: s.ids.add(a['id'])
        if t=='a' and a.get('href'): s.links.append(a['href'])
        if t in ('div','details','section','figure','svg','table','main','nav'): s.stack.append(t)
    def handle_endtag(s, t):
        if t in ('div','details','section','figure','svg','table','main','nav'):
            if s.stack and s.stack[-1]==t: s.stack.pop()
            else: problems.append(f'{s.f}: unbalanced </{t}> stack={s.stack[-3:]}')
ids = {}
parsed = {}
for f in files:
    t = f.read_text()
    p = P(); p.f=f.name; p.feed(t)
    if p.stack: problems.append(f'{f.name}: unclosed {p.stack}')
    parsed[f]=p; ids[f.resolve()]=p.ids
    p.f=str(f.relative_to(root))
    body = re.sub(r'<pre>.*?</pre>|<code>.*?</code>|<svg.*?</svg>', '', t, flags=re.S)
    for pat in [r'\*\*', r'\|---', '<quiz>', 'QUIZHOLDER', 'markdown="1"', r'^\s*প্রশ্ন:', r'^\s*Q:', r'^#{1,4} ']:
        for m in re.finditer(pat, body, flags=re.M):
            problems.append(f'{f.name}: leftover {pat!r} near {body[max(0,m.start()-60):m.start()+40]!r}')
for f,p in parsed.items():
    for h in p.links:
        if re.match(r'https?:|mailto:', h): continue
        path, _, frag = h.partition('#')
        target = (f.parent/path).resolve() if path else f.resolve()
        if not target.exists(): problems.append(f'{f.name}: broken link {h}')
        elif frag and target in ids and frag not in ids[target]: problems.append(f'{f.name}: missing anchor {h}')
print('\n'.join(problems) or 'OK', f'({len(files)} files)')
