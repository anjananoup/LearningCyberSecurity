"""Build the Bangla cybersecurity learning site.

    pip install markdown
    python book/build.py

Chapters: book/src/NN-slug.md, deep-dive topics: book/src/topics/N-slug.md,
glossary: book/src/glossary.md.
Output: book/*.html (chapters, topics, glossary, quiz) and the home page ../index.html.
"""
import html
import pathlib
import re

import markdown

here = pathlib.Path(__file__).parent
root = here.parent
bn = str.maketrans('0123456789', '০১২৩৪৫৬৭৮৯')
SITE = 'নাজমা খালার সাইবার পাঠশালা'
REPO = 'https://github.com/anjananoup/LearningCyberSecurity'
DESC = 'বাংলায় গল্পে গল্পে সাইবার নিরাপত্তা শেখো, একদম শুরু থেকে'

parts = {
    1: ('প্রথম ভাগ', 'ভিত্তি'),
    4: ('দ্বিতীয় ভাগ', 'নেটওয়ার্ক'),
    6: ('তৃতীয় ভাগ', 'ক্রিপ্টোগ্রাফি'),
    8: ('চতুর্থ ভাগ', 'যন্ত্র আর অ্যাপ'),
    12: ('পঞ্চম ভাগ', 'প্রতিরক্ষা'),
    15: ('ষষ্ঠ ভাগ', 'আক্রমণকারীর চোখে আর সামনের পথ'),
}


def num(n):
    return str(n).translate(bn)


def read(f):
    meta, body = f.read_text(encoding='utf-8').split('\n---\n', 1)
    m = {}
    for line in meta.strip().splitlines():
        k, v = line.split(':', 1)
        m[k.strip()] = v.strip()
    m['body'] = body
    return m


chapters, topics = [], []
for f in sorted((here / 'src').glob('[0-9][0-9]-*.md')):
    p = read(f)
    p['n'] = int(f.name[:2])
    p['slug'] = 'index' if p['n'] == 0 else f.stem
    p['kind'] = 'chapter'
    chapters.append(p)
for f in sorted((here / 'src' / 'topics').glob('*.md'), key=lambda f: int(f.name.split('-')[0])):
    p = read(f)
    p['n'] = int(f.name.split('-')[0])
    p['slug'] = 't-' + f.stem
    p['kind'] = 'topic'
    p['from'] = [int(x) for x in p.get('from', '').split(',') if x.strip()]
    topics.append(p)
by_num = {c['n']: c for c in chapters}
core = [c for c in chapters if c['n'] > 0]


# ---------- quiz ----------
def inline(text):
    """Escape plain quiz text, keep `code`."""
    parts_ = re.split(r'(`[^`]+`)', text)
    return ''.join(f'<code>{html.escape(x[1:-1])}</code>' if x.startswith('`') and x.endswith('`') and len(x) > 1 else html.escape(x) for x in parts_)


def parse_quiz(block):
    qs = []
    for chunk in re.split(r'\n\s*\n', block.strip()):
        q = {'opts': [], 'why': ''}
        for line in chunk.strip().splitlines():
            line = line.strip()
            if line.startswith('প্রশ্ন:'):
                q['q'] = line[len('প্রশ্ন:'):].strip()
            elif line.startswith('+ ') or line.startswith('- '):
                q['opts'].append((line[0] == '+', line[2:].strip()))
            elif line.startswith('ব্যাখ্যা:'):
                q['why'] = line[len('ব্যাখ্যা:'):].strip()
            elif line:
                if q['why']:
                    q['why'] += ' ' + line
                elif 'q' in q and not q['opts']:
                    q['q'] += ' ' + line
                else:
                    raise ValueError(f'unexpected quiz line: {line!r}')
        if 'q' not in q:
            continue
        if sum(ok for ok, _ in q['opts']) != 1 or not 2 <= len(q['opts']) <= 5:
            raise ValueError(f'quiz question needs exactly one + : {q["q"]!r}')
        qs.append(q)
    return qs


def quiz_html(qs, start=1):
    out = []
    for i, q in enumerate(qs, start):
        opts = ''.join(f'<button type="button" data-ok="{1 if ok else 0}">{inline(t)}</button>' for ok, t in q['opts'])
        why = f'<p class="why" hidden><b>ব্যাখ্যা:</b> {inline(q["why"])}</p>' if q['why'] else ''
        out.append(f'<div class="q"><p class="qt"><b>{num(i)}.</b> {inline(q["q"])}</p><div class="opts">{opts}</div>{why}</div>')
    return ''.join(out)


QUIZ_RE = re.compile(r'<quiz>(.*?)</quiz>', re.S)
all_quizzes = []  # (page, questions)


def md(text, page=None):
    holders = []

    def stash(m):
        qs = parse_quiz(m.group(1))
        if page is not None:
            all_quizzes.append((page, qs))
        holders.append('<section class="quiz"><h2 id="quiz">ছোট্ট কুইজ: নিজেকে যাচাই করো</h2>'
                       '<p class="quiz-note">উত্তরে চাপ দাও। সঙ্গে সঙ্গে দেখবে ঠিক হলো কিনা, আর কেন।</p>'
                       + quiz_html(qs) + '<p class="score" hidden></p></section>')
        return f'\n\nQUIZHOLDER{len(holders) - 1}X\n\n'
    text = QUIZ_RE.sub(stash, text)
    # hidden answers: let markdown inside <details> render
    text = re.sub(r'<details>(?=\s*<summary>)', '<details markdown="1">', text)
    out = markdown.markdown(text, extensions=['md_in_html', 'tables', 'fenced_code', 'toc'])
    for i, h in enumerate(holders):
        out = out.replace(f'<p>QUIZHOLDER{i}X</p>', h)
    return out


# ---------- layout ----------
def nav(cur, chp=''):
    out = []
    for c in chapters:
        if c['n'] in parts:
            out.append(f'<li class="part">{parts[c["n"]][0]} · {parts[c["n"]][1]}</li>')
        label = '' if c['n'] == 0 else num(c['n'])
        aria = ' aria-current="page"' if c is cur else ''
        out.append(f'<li><a data-page="{c["slug"]}" href="{chp}{c["slug"]}.html"{aria}><b>{label}</b><span>{html.escape(c["short"])}</span></a></li>')
    out.append('<li class="part deep">গভীরে যাও · বিস্তারিত শাখা</li>')
    for t in topics:
        aria = ' aria-current="page"' if t is cur else ''
        out.append(f'<li><a data-page="{t["slug"]}" href="{chp}{t["slug"]}.html"{aria}><b>◆</b><span>{html.escape(t["short"])}</span></a></li>')
    return '\n'.join(out)


SCRIPT = r'''
<script>
(function(){
  var KEY='lcs-done';
  var BN=function(s){return String(s).replace(/\d/g,function(d){return '০১২৩৪৫৬৭৮৯'[d]})};
  function load(){try{return JSON.parse(localStorage.getItem(KEY)||'[]')}catch(e){return []}}
  function save(a){try{localStorage.setItem(KEY,JSON.stringify(a))}catch(e){}}
  function paint(){
    var done=load();
    document.querySelectorAll('[data-page]').forEach(function(a){
      a.classList.toggle('done',done.indexOf(a.dataset.page)>=0)});
    var b=document.getElementById('done-btn');
    if(b){var on=done.indexOf(b.dataset.slug)>=0;
      b.textContent=on?'✓ পড়া শেষ (আবার না-পড়া করতে চাপো)':'এই পাতা পড়া শেষ ✓';
      b.classList.toggle('on',on)}
    var bar=document.getElementById('prog-bar');
    if(bar){var total=+bar.dataset.total,n=done.filter(function(s){return /^\d\d-/.test(s)}).length;
      bar.style.width=Math.round(100*n/total)+'%';
      document.getElementById('prog-text').textContent=BN(n+' / '+total)+' অধ্যায় শেষ';
      var next=document.querySelector('[data-chapter]:not(.done)');
      var go=document.getElementById('continue');
      if(go&&next){go.href=next.getAttribute('href');go.querySelector('span').textContent=next.dataset.title;}
      if(go&&!next){go.querySelector('span').textContent='সব অধ্যায় শেষ! এবার শাখাগুলো ঘুরে দেখো';go.href='#deep';}
    }
  }
  var b=document.getElementById('done-btn');
  if(b)b.onclick=function(){var d=load(),i=d.indexOf(b.dataset.slug);
    if(i>=0)d.splice(i,1);else d.push(b.dataset.slug);save(d);paint();};
  paint();
  // quizzes
  document.querySelectorAll('.quiz').forEach(function(sec){
    var qs=sec.querySelectorAll('.q'),score=sec.querySelector('.score');
    qs.forEach(function(q){
      q.querySelectorAll('button').forEach(function(btn){
        btn.addEventListener('click',function(){
          if(q.classList.contains('answered'))return;
          q.classList.add('answered');
          var right=btn.dataset.ok==='1';
          q.classList.add(right?'right':'wrong');
          btn.classList.add(right?'yes':'no');
          q.querySelectorAll('button').forEach(function(o){o.disabled=true;if(o.dataset.ok==='1')o.classList.add('yes')});
          var w=q.querySelector('.why');if(w)w.hidden=false;
          var answered=sec.querySelectorAll('.q.answered').length;
          if(score&&answered===qs.length){
            var r=sec.querySelectorAll('.q.right').length;
            score.hidden=false;
            score.textContent=BN(qs.length)+'টির মধ্যে '+BN(r)+'টি ঠিক। '+(r===qs.length?'দারুণ! পুরো নম্বর।':(r>=qs.length/2?'ভালো হয়েছে। ভুলগুলোর ব্যাখ্যা আরেকবার পড়ে নাও।':'চিন্তা নেই, অধ্যায়টা আরেকবার চোখ বুলিয়ে আবার চেষ্টা করো।'));
          }
        });
      });
    });
  });
  // glossary search
  var gs=document.getElementById('gsearch');
  if(gs)gs.addEventListener('input',function(){
    var v=gs.value.trim().toLowerCase(),shown=0;
    document.querySelectorAll('.term').forEach(function(t){
      var on=!v||t.textContent.toLowerCase().indexOf(v)>=0;t.hidden=!on;if(on)shown++});
    document.getElementById('gcount').textContent=BN(shown)+'টি শব্দ';
  });
  var side=document.querySelector('nav.side');
  document.querySelectorAll('nav.side a').forEach(function(a){a.addEventListener('click',function(){side&&side.classList.remove('open')})});
})();
</script>'''


def page(p, body, prefix='', chp='', home='../index.html'):
    title = re.sub('<[^>]+>', '', p['title'])
    return f'''<!doctype html><html lang="bn"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)} · {SITE}</title><meta name="description" content="{DESC}">
<link rel="stylesheet" href="{prefix}style.css"></head>
<body><div class="menu"><button onclick="document.querySelector('nav.side').classList.toggle('open')" aria-label="অধ্যায়ের তালিকা">☰ অধ্যায়</button><a href="{home}"><b>{SITE}</b></a></div>
<div class="layout"><nav class="side" aria-label="অধ্যায়"><a class="brand" href="{home}">নাজমা খালার <span>সাইবার</span> পাঠশালা</a><small>গল্পে গল্পে সাইবার নিরাপত্তা</small><ol>{nav(p, chp)}</ol>
<p class="side-links"><a href="{home}">⌂ মূল পাতা</a><a href="{chp}glossary.html">📚 শব্দের মানে</a><a href="{chp}quiz.html">✏️ সব কুইজ এক জায়গায়</a><a href="{REPO}">GitHub</a></p></nav>
<main>{body}</main></div>{SCRIPT}
</body></html>'''


def deep_box(n):
    rel = [t for t in topics if n in t['from']]
    if not rel:
        return ''
    items = ''.join(f'<a class="deep-card" data-page="{t["slug"]}" href="{t["slug"]}.html"><b>{t["short"]}</b><small>{t["subtitle"]}</small></a>' for t in rel)
    return f'<section class="deep-box"><h2 id="deeper">আরও গভীরে যাও</h2><p>এই অধ্যায়ের ধারণাগুলো নিয়ে বিস্তারিত শাখা:</p><div class="deep-grid">{items}</div></section>'


def link(q, label, cls=''):
    return f'<a class="{cls}" href="{q["slug"]}.html"><small>{label}</small>{q["short"]}</a>'


for p in chapters + topics:
    body = md(p['body'], p)
    if p['kind'] == 'chapter':
        i = chapters.index(p)
        prev = chapters[i - 1] if i else None
        nxt = chapters[i + 1] if i + 1 < len(chapters) else (topics[0] if topics else None)
        head = '' if p.get('cover') else f'<div class="kicker">অধ্যায় {num(p["n"])}</div><h1>{p["title"]}</h1><p class="subtitle">{p["subtitle"]}</p>'
        extra = deep_box(p['n'])
    else:
        i = topics.index(p)
        prev = topics[i - 1] if i else chapters[-1]
        nxt = topics[i + 1] if i + 1 < len(topics) else None
        back = ' · '.join(f'<a href="{by_num[n]["slug"]}.html">অধ্যায় {num(n)}: {by_num[n]["short"]}</a>' for n in p['from'])
        head = f'<div class="kicker">গভীরে যাও · শাখা {num(p["n"])}</div><h1>{p["title"]}</h1><p class="subtitle">{p["subtitle"]}</p><p class="backlinks">যুক্ত অধ্যায়: {back}</p>'
        extra = ''
    done = '' if p.get('cover') else f'<div class="done-row"><button id="done-btn" data-slug="{p["slug"]}" type="button">এই পাতা পড়া শেষ ✓</button></div>'
    pager = '<div class="pager">' + (link(prev, '← আগে') if prev else '<span></span>') + (link(nxt, 'পরে →', 'next') if nxt else '<span></span>') + '</div>'
    (here / f'{p["slug"]}.html').write_text(page(p, head + body + extra + done + pager), encoding='utf-8')

# ---------- glossary ----------
terms = []
gtext = (here / 'src' / 'glossary.md').read_text(encoding='utf-8')
for chunk in re.split(r'\n\s*\n', gtext.strip()):
    lines = chunk.strip().splitlines()
    if not lines or not lines[0].startswith('### '):
        continue
    f = [x.strip() for x in lines[0][4:].split('|')]
    bn_name, en_name = f[0], f[1] if len(f) > 1 else f[0]
    refs = [int(x) for x in (f[2] if len(f) > 2 else '').split(',') if x.strip().isdigit() and int(x) in by_num]
    terms.append((bn_name, en_name, refs, ' '.join(l.strip() for l in lines[1:])))
cards = []
for bn_name, en_name, refs, text in terms:
    tid = 'g-' + re.sub(r'[^a-z0-9]+', '-', en_name.lower()).strip('-')
    name = f'{html.escape(bn_name)}' + ('' if bn_name == en_name else f' <small>{html.escape(en_name)}</small>')
    r = ''
    if refs:
        r = '<p class="refs">দেখো: ' + ' · '.join(f'<a href="{by_num[n]["slug"]}.html">অধ্যায় {num(n)}</a>' for n in refs) + '</p>'
    cards.append(f'<div class="term" id="{tid}"><h3>{name}</h3><p>{inline(text)}</p>{r}</div>')
gbody = f'''<div class="kicker">সহায়িকা</div><h1>শব্দের মানে</h1><p class="subtitle">{num(len(terms))}টি সাইবার নিরাপত্তার পরিভাষা, সহজ বাংলায়</p>
<p>কোনো শব্দে আটকে গেলে এখানে খোঁজো। বাংলা বা ইংরেজি, যেকোনোটা লিখলেই চলবে।</p>
<div class="gsearch"><input id="gsearch" type="search" placeholder="খোঁজো: ফিশিং, firewall, হ্যাশ..." aria-label="শব্দ খোঁজো"><small id="gcount">{num(len(terms))}টি শব্দ</small></div>
<div class="terms">{"".join(cards)}</div>'''
(here / 'glossary.html').write_text(page({'title': 'শব্দের মানে', 'short': 'শব্দের মানে'}, gbody), encoding='utf-8')

# ---------- all quizzes ----------
qsecs = []
total_q = 0
for p, qs in all_quizzes:
    total_q += len(qs)
    label = f'অধ্যায় {num(p["n"])}' if p['kind'] == 'chapter' else f'শাখা {num(p["n"])}'
    qsecs.append(f'<section class="quiz"><h2 id="q-{p["slug"]}">{label}: <a href="{p["slug"]}.html">{p["short"]}</a></h2>' + quiz_html(qs) + '<p class="score" hidden></p></section>')
qbody = f'''<div class="kicker">অনুশীলন</div><h1>সব কুইজ এক জায়গায়</h1><p class="subtitle">{num(total_q)}টি প্রশ্ন, প্রতিটার সঙ্গে ব্যাখ্যা</p>
<p>প্রতিটা অধ্যায় আর শাখার শেষে যে কুইজ আছে, সবগুলো এখানে একসঙ্গে। পরীক্ষার আগে ঝালিয়ে নিতে বা কোন অধ্যায় আবার পড়া দরকার বুঝতে কাজে লাগবে। উত্তর কোথাও জমা হয় না, পাতা আবার খুললে নতুন করে শুরু।</p>
{"".join(qsecs)}'''
(here / 'quiz.html').write_text(page({'title': 'সব কুইজ এক জায়গায়', 'short': 'কুইজ'}, qbody), encoding='utf-8')

# ---------- home page (site root) ----------
cards = []
for c in core:
    if c['n'] in parts:
        if cards:
            cards.append('</div></section>')
        a, b = parts[c['n']]
        cards.append(f'<section class="path-part"><h3><span>{a}</span>{b}</h3><div class="path-grid">')
    cards.append(f'<a class="ch-card" data-page="{c["slug"]}" data-chapter data-title="অধ্যায় {num(c["n"])}: {html.escape(c["short"])}" href="book/{c["slug"]}.html"><b>{num(c["n"])}</b><span><strong>{c["title"]}</strong><small>{c["subtitle"]}</small></span></a>')
cards.append('</div></section>')
deep = ''.join(f'<a class="deep-card big" data-page="{t["slug"]}" href="book/{t["slug"]}.html"><b>◆ {t["short"]}</b><small>{t["subtitle"]}</small><em>অধ্যায় {", ".join(num(n) for n in t["from"])} এর সঙ্গে</em></a>' for t in topics)
n_ch = len(core)
home_body = f'''
<header class="hero">
<p class="kicker">বাংলায় সাইবার নিরাপত্তা শেখার প্ল্যাটফর্ম</p>
<h1>নাজমা খালার <span>সাইবার</span> পাঠশালা</h1>
<p class="lead">মিরপুরের একটা অনলাইন শাড়ির দোকানের ফেসবুক পেজ হ্যাক হওয়া থেকে শুরু। তারপর পাসওয়ার্ড, ফিশিং, নেটওয়ার্ক, ক্রিপ্টোগ্রাফি, ওয়েব, ক্লাউড, ইনসিডেন্ট রেসপন্স আর এথিক্যাল হ্যাকিং। গল্পে গল্পে, নিজের ভাষায়, একদম শুরু থেকে। আগে কিছু জানা লাগবে না।</p>
<div class="hero-btns"><a class="btn" href="book/index.html">শুরু থেকে পড়ো →</a><a class="btn ghost" id="continue" href="book/{core[0]["slug"]}.html">চালিয়ে যাও: <span>অধ্যায় ১</span></a></div>
<div class="progress"><div class="bar"><i id="prog-bar" data-total="{n_ch}"></i></div><small id="prog-text">০ / {num(n_ch)} অধ্যায় শেষ</small><small class="note">অগ্রগতি শুধু এই ব্রাউজারে জমা থাকে।</small></div>
</header>

<section class="stats"><div><b>{num(n_ch)}</b><small>মূল অধ্যায়</small></div><div><b>{num(len(topics))}</b><small>বিস্তারিত শাখা</small></div><div><b>{num(total_q)}</b><small>কুইজের প্রশ্ন</small></div><div><b>{num(len(terms))}</b><small>পরিভাষার সহজ মানে</small></div></section>

<section class="how">
<div><b>১</b><strong>গল্প পড়ো</strong><small>প্রতিটা অধ্যায় নাজমা খালার দোকানের একটা বিপদ দিয়ে শুরু। ব্যাংকের SOC-এ কাজ করা ভাগনি মিতু সমাধান করতে গিয়ে নতুন ধারণা শেখায়।</small></div>
<div><b>২</b><strong>নিজে ভাবো</strong><small>বেগুনি বাক্সে থামো। উত্তর দেখার আগে খাতায় লেখো। ভুল থেকেই শেখা।</small></div>
<div><b>৩</b><strong>হাতে-কলমে করো</strong><small>সবুজ বাক্সের কাজগুলো নিজের কম্পিউটার বা ফোনে নিরাপদে করা যায়। অন্যের সিস্টেমে কখনো না।</small></div>
<div><b>৪</b><strong>কুইজে যাচাই করো</strong><small>প্রতিটা অধ্যায়ের শেষে ছোট্ট কুইজ। উত্তরে চাপ দিলেই ব্যাখ্যাসহ ফল।</small></div>
</section>

<h2 id="path">শেখার পথ · {num(n_ch)}টি অধ্যায়</h2>
<p>ক্রম মেনে পড়ো। প্রতিটা অধ্যায় আগেরটার ওপর দাঁড়িয়ে। শেষে বুঝবে আক্রমণ কীভাবে হয়, কীভাবে ঠেকাতে হয়, বিপদ হলে কী করতে হয়, আর এই পেশায় কীভাবে ঢোকা যায়।</p>
{"".join(cards)}

<h2 id="deep">গভীরে যাও · বিস্তারিত শাখা</h2>
<p>মূল অধ্যায়ে যে বিষয়গুলো সংক্ষেপে এসেছে, এখানে সেগুলো আলাদা করে, ধীরে, উদাহরণসহ। যেকোনো সময় পড়া যায়, তবে পাশে লেখা অধ্যায়গুলো পড়া থাকলে সহজ হবে।</p>
<div class="deep-grid">{deep}</div>

<h2 id="tools">হাতে-কলমে চর্চা</h2>
<div class="tool-grid">
<a href="book/quiz.html"><b>✏️ সব কুইজ এক জায়গায়</b><small>{num(total_q)}টি প্রশ্ন, প্রতিটার ব্যাখ্যাসহ</small></a>
<a href="book/glossary.html"><b>📚 শব্দের মানে</b><small>{num(len(terms))}টি পরিভাষার সহজ বাংলা ব্যাখ্যা, খোঁজার সুবিধাসহ</small></a>
<a href="book/15-ethical-hacking.html"><b>🧪 নিজের ল্যাব</b><small>আইনসম্মত অনুশীলনের জায়গা আর ঘরে ল্যাব বানানোর উপায়</small></a>
<a href="book/16-career.html"><b>🧭 ক্যারিয়ারের পথ</b><small>কোন কাজ, কী শিখতে হবে, ছয় মাসের পরিকল্পনা</small></a>
</div>

<div class="box warn home-warn"><span class="t">একটা কথা আগে</span>
<p>এই বইয়ে আক্রমণের কৌশল শেখানো হয়েছে শুধু ঠেকানো শেখার জন্য। অনুমতি ছাড়া অন্যের অ্যাকাউন্ট, কম্পিউটার বা নেটওয়ার্কে ঢোকা বাংলাদেশসহ প্রায় সব দেশে অপরাধ। অনুশীলন করো নিজের যন্ত্রে বা অনুশীলনের জন্য বানানো প্ল্যাটফর্মে।</p></div>

<footer class="foot"><p>বিনামূল্যে, উন্মুক্ত। ভুল পেলে বা নতুন অধ্যায়ের প্রস্তাব থাকলে <a href="{REPO}">GitHub-এ</a> জানাও। আইন, হেল্পলাইন আর সার্টিফিকেশনের তথ্য সময়ের সঙ্গে বদলায়, কাজে লাগানোর আগে অফিশিয়াল সূত্রে মিলিয়ে নিও।</p></footer>
'''
home = {'title': SITE, 'short': 'মূল পাতা', 'slug': 'home'}
out = page(home, home_body, prefix='book/', chp='book/', home='index.html')
out = out.replace('<main>', '<main class="home">')
(root / 'index.html').write_text(out, encoding='utf-8')
print(len(chapters), 'chapters,', len(topics), 'topics,', total_q, 'quiz questions,', len(terms), 'glossary terms, home page built')
