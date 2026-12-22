"""Build the cybersecurity learning site in English and Bangla.

    pip install markdown
    python book/validate.py      # check the sources first
    python book/build.py

Sources, one folder per language (same file names in both):
  book/src/en/NN-slug.md, book/src/en/topics/N-slug.md, book/src/en/glossary.md
  book/src/bn/...  (same files, in Bangla)
Output:
  English (default): index.html and book/*.html
  Bangla:            bn/index.html and bn/book/*.html
Every page has a language button that opens the same page in the other language
and remembers the reader's choice in the browser.
"""
import html
import pathlib
import re

import markdown

here = pathlib.Path(__file__).parent
root = here.parent
REPO = 'https://github.com/anjananoup/LearningCyberSecurity'
OLD_SLUGS = {'01-security-ki': '01-what-is-security'}  # keep old links working

L = {
    'en': {
        'site': "Maya's Cyber School",
        'brand': "Maya's <span>Cyber</span> School",
        'tag': 'Cybersecurity through a story',
        'desc': 'Learn cybersecurity from zero through a story: passwords, phishing, networks, cryptography, web, cloud, incident response and ethical hacking.',
        'digits': '0123456789',
        'parts': {1: ('Part 1', 'Foundations'), 4: ('Part 2', 'Networks'), 6: ('Part 3', 'Cryptography'),
                  8: ('Part 4', 'Devices and apps'), 12: ('Part 5', 'Defense'),
                  15: ('Part 6', "Through the attacker's eyes, and what's next")},
        'deep_part': 'Go deeper · deep dives',
        'menu': '☰ Chapters', 'menu_aria': 'List of chapters', 'nav_aria': 'Chapters',
        'home': '⌂ Home', 'gloss_link': '📚 Glossary', 'quiz_link': '✏️ All quizzes',
        'chapter': 'Chapter', 'topic': 'Go deeper · deep dive', 'topic_short': 'Deep dive',
        'related': 'Related chapters:', 'prev': '← Previous', 'next': 'Next →',
        'deeper_h': 'Go deeper', 'deeper_p': "Deep dives on this chapter's ideas:",
        'done_btn': "I've finished this page ✓", 'done_on': '✓ Finished (press again to unmark)',
        'quiz_h': 'Quick quiz: check yourself', 'quiz_note': "Tap an answer. You'll see right away whether it's right, and why.",
        'why': 'Why:', 'switch': 'বাংলা', 'switch_aria': 'Read this page in Bangla', 'other': 'bn',
        'score': ['out of', 'correct.', 'Excellent! Full marks.', 'Nice work. Read the explanations for the ones you missed.',
                  "No worries. Skim the chapter again and have another go."],
        'progress': 'chapters done', 'all_done': 'All chapters done! Now explore the deep dives',
        'gloss_kicker': 'Reference', 'gloss_title': 'Glossary', 'gloss_sub': '{n} cybersecurity terms in plain English',
        'gloss_intro': 'Stuck on a word? Search for it here.', 'gloss_ph': 'Search: phishing, firewall, hash...',
        'gloss_aria': 'Search terms', 'gloss_count': '{n} terms', 'see': 'See:',
        'quiz_kicker': 'Practice', 'quiz_title': 'All quizzes in one place', 'quiz_sub': '{n} questions, each with an explanation',
        'quiz_intro': "Every quiz from the chapters and deep dives, together. Use it to review before a test or to find which chapter to reread. Nothing is saved: reload the page to start over.",
    },
    'bn': {
        'site': 'মায়ার সাইবার পাঠশালা',
        'brand': 'মায়ার <span>সাইবার</span> পাঠশালা',
        'tag': 'গল্পে গল্পে সাইবার নিরাপত্তা',
        'desc': 'গল্পে গল্পে একদম শুরু থেকে সাইবার নিরাপত্তা শেখো: পাসওয়ার্ড, ফিশিং, নেটওয়ার্ক, ক্রিপ্টোগ্রাফি, ওয়েব, ক্লাউড, ইনসিডেন্ট রেসপন্স আর এথিক্যাল হ্যাকিং।',
        'digits': '০১২৩৪৫৬৭৮৯',
        'parts': {1: ('প্রথম ভাগ', 'ভিত্তি'), 4: ('দ্বিতীয় ভাগ', 'নেটওয়ার্ক'), 6: ('তৃতীয় ভাগ', 'ক্রিপ্টোগ্রাফি'),
                  8: ('চতুর্থ ভাগ', 'যন্ত্র আর অ্যাপ'), 12: ('পঞ্চম ভাগ', 'প্রতিরক্ষা'),
                  15: ('ষষ্ঠ ভাগ', 'আক্রমণকারীর চোখে আর সামনের পথ')},
        'deep_part': 'গভীরে যাও · বিস্তারিত শাখা',
        'menu': '☰ অধ্যায়', 'menu_aria': 'অধ্যায়ের তালিকা', 'nav_aria': 'অধ্যায়',
        'home': '⌂ মূল পাতা', 'gloss_link': '📚 শব্দের মানে', 'quiz_link': '✏️ সব কুইজ এক জায়গায়',
        'chapter': 'অধ্যায়', 'topic': 'গভীরে যাও · শাখা', 'topic_short': 'শাখা',
        'related': 'যুক্ত অধ্যায়:', 'prev': '← আগে', 'next': 'পরে →',
        'deeper_h': 'আরও গভীরে যাও', 'deeper_p': 'এই অধ্যায়ের ধারণাগুলো নিয়ে বিস্তারিত শাখা:',
        'done_btn': 'এই পাতা পড়া শেষ ✓', 'done_on': '✓ পড়া শেষ (আবার না-পড়া করতে চাপো)',
        'quiz_h': 'ছোট্ট কুইজ: নিজেকে যাচাই করো', 'quiz_note': 'উত্তরে চাপ দাও। সঙ্গে সঙ্গে দেখবে ঠিক হলো কিনা, আর কেন।',
        'why': 'ব্যাখ্যা:', 'switch': 'English', 'switch_aria': 'Read this page in English', 'other': 'en',
        'score': ['টির মধ্যে', 'টি ঠিক।', 'দারুণ! পুরো নম্বর।', 'ভালো হয়েছে। ভুলগুলোর ব্যাখ্যা আরেকবার পড়ে নাও।',
                  'চিন্তা নেই, অধ্যায়টা আরেকবার চোখ বুলিয়ে আবার চেষ্টা করো।'],
        'progress': 'অধ্যায় শেষ', 'all_done': 'সব অধ্যায় শেষ! এবার শাখাগুলো ঘুরে দেখো',
        'gloss_kicker': 'সহায়িকা', 'gloss_title': 'শব্দের মানে', 'gloss_sub': '{n}টি সাইবার নিরাপত্তার পরিভাষা, সহজ বাংলায়',
        'gloss_intro': 'কোনো শব্দে আটকে গেলে এখানে খোঁজো। বাংলা বা ইংরেজি, যেকোনোটা লিখলেই চলবে।', 'gloss_ph': 'খোঁজো: ফিশিং, firewall, হ্যাশ...',
        'gloss_aria': 'শব্দ খোঁজো', 'gloss_count': '{n}টি শব্দ', 'see': 'দেখো:',
        'quiz_kicker': 'অনুশীলন', 'quiz_title': 'সব কুইজ এক জায়গায়', 'quiz_sub': '{n}টি প্রশ্ন, প্রতিটার সঙ্গে ব্যাখ্যা',
        'quiz_intro': 'প্রতিটা অধ্যায় আর শাখার শেষে যে কুইজ আছে, সবগুলো এখানে একসঙ্গে। পরীক্ষার আগে ঝালিয়ে নিতে বা কোন অধ্যায় আবার পড়া দরকার বুঝতে কাজে লাগবে। উত্তর কোথাও জমা হয় না, পাতা আবার খুললে নতুন করে শুরু।',
    },
}

HOME = {
    'en': dict(
        kicker='A free platform for learning cybersecurity',
        lead="It starts with a high-school robotics team's Instagram account getting hijacked in a suburb of Columbus, Ohio. Then come passwords, phishing, networks, cryptography, the web, the cloud, incident response and ethical hacking. Told as a story, from absolute zero. You don't need to know anything first.",
        start='Start from the beginning →', cont='Continue:', cont_first='Chapter 1',
        prog_note='Progress is saved only in this browser.',
        stats=('core chapters', 'deep dives', 'quiz questions', 'glossary terms'),
        how=[('Read the story', "Each chapter starts with something going wrong for Maya, her team or her family. Her cousin Sami, a bank SOC analyst, teaches a new idea while fixing it."),
             ('Think it through', 'Stop at the purple boxes. Write your answer before you open it. Mistakes are how you learn.'),
             ('Do it yourself', "The green boxes are safe exercises on your own computer or phone. Never on someone else's."),
             ('Check with a quiz', 'A short quiz ends every chapter. Tap an answer to see the result and the reason.')],
        path_h='The learning path · {n} chapters',
        path_p="Read them in order. Each chapter builds on the one before. By the end you'll know how attacks happen, how to stop them, what to do when something goes wrong, and how to get into the field.",
        deep_h='Go deeper · deep dives',
        deep_p='Topics the chapters touch briefly, explained here slowly and with examples. Read them any time; the chapters listed with each one help.',
        with_ch='With chapter {c}', with_chs='With chapters {c}',
        tools_h='Practice',
        tools=[('quiz.html', '✏️ All quizzes in one place', '{q} questions, each with an explanation'),
               ('glossary.html', '📚 Glossary', '{t} terms in plain English, searchable'),
               ('15-ethical-hacking.html', '🧪 Your own lab', 'Legal places to practice and how to build a home lab'),
               ('16-career.html', '🧭 Career paths', 'Roles, skills, paths for teens and a six-month plan')],
        warn_t='One thing first',
        warn="This book teaches attack techniques only so that you can learn to stop them. Getting into someone else's account, computer or network without permission is a crime in the United States and almost every other country. Practice on your own devices or on platforms built for practice.",
        foot="Free and open. Found a mistake or have an idea for a new chapter? Tell us on <a href=\"{repo}\">GitHub</a>. Laws, help lines and certifications change over time, so check official sources before relying on them.",
    ),
    'bn': dict(
        kicker='সাইবার নিরাপত্তা শেখার বিনামূল্যের প্ল্যাটফর্ম',
        lead='শুরুটা ওহাইওর কলম্বাসের পাশের এক শহরতলিতে, একটা হাই স্কুল রোবোটিকস টিমের Instagram অ্যাকাউন্ট হ্যাক হওয়া দিয়ে। তারপর পাসওয়ার্ড, ফিশিং, নেটওয়ার্ক, ক্রিপ্টোগ্রাফি, ওয়েব, ক্লাউড, ইনসিডেন্ট রেসপন্স আর এথিক্যাল হ্যাকিং। গল্পে গল্পে, নিজের ভাষায়, একদম শুরু থেকে। আগে কিছু জানা লাগবে না।',
        start='শুরু থেকে পড়ো →', cont='চালিয়ে যাও:', cont_first='অধ্যায় ১',
        prog_note='অগ্রগতি শুধু এই ব্রাউজারে জমা থাকে।',
        stats=('মূল অধ্যায়', 'বিস্তারিত শাখা', 'কুইজের প্রশ্ন', 'পরিভাষার সহজ মানে'),
        how=[('গল্প পড়ো', 'প্রতিটা অধ্যায় মায়া, তার টিম বা পরিবারের একটা বিপদ দিয়ে শুরু। ব্যাংকের SOC-এ কাজ করা কাজিন সামি আপু সমাধান করতে গিয়ে নতুন ধারণা শেখায়।'),
             ('নিজে ভাবো', 'বেগুনি বাক্সে থামো। উত্তর দেখার আগে খাতায় লেখো। ভুল থেকেই শেখা।'),
             ('হাতে-কলমে করো', 'সবুজ বাক্সের কাজগুলো নিজের কম্পিউটার বা ফোনে নিরাপদে করা যায়। অন্যের সিস্টেমে কখনো না।'),
             ('কুইজে যাচাই করো', 'প্রতিটা অধ্যায়ের শেষে ছোট্ট কুইজ। উত্তরে চাপ দিলেই ব্যাখ্যাসহ ফল।')],
        path_h='শেখার পথ · {n}টি অধ্যায়',
        path_p='ক্রম মেনে পড়ো। প্রতিটা অধ্যায় আগেরটার ওপর দাঁড়িয়ে। শেষে বুঝবে আক্রমণ কীভাবে হয়, কীভাবে ঠেকাতে হয়, বিপদ হলে কী করতে হয়, আর এই পেশায় কীভাবে ঢোকা যায়।',
        deep_h='গভীরে যাও · বিস্তারিত শাখা',
        deep_p='মূল অধ্যায়ে যে বিষয়গুলো সংক্ষেপে এসেছে, এখানে সেগুলো আলাদা করে, ধীরে, উদাহরণসহ। যেকোনো সময় পড়া যায়, তবে পাশে লেখা অধ্যায়গুলো পড়া থাকলে সহজ হবে।',
        with_ch='অধ্যায় {c} এর সঙ্গে', with_chs='অধ্যায় {c} এর সঙ্গে',
        tools_h='হাতে-কলমে চর্চা',
        tools=[('quiz.html', '✏️ সব কুইজ এক জায়গায়', '{q}টি প্রশ্ন, প্রতিটার ব্যাখ্যাসহ'),
               ('glossary.html', '📚 শব্দের মানে', '{t}টি পরিভাষার সহজ বাংলা ব্যাখ্যা, খোঁজার সুবিধাসহ'),
               ('15-ethical-hacking.html', '🧪 নিজের ল্যাব', 'আইনসম্মত অনুশীলনের জায়গা আর ঘরে ল্যাব বানানোর উপায়'),
               ('16-career.html', '🧭 ক্যারিয়ারের পথ', 'কোন কাজ, কী শিখতে হবে, ছয় মাসের পরিকল্পনা')],
        warn_t='একটা কথা আগে',
        warn='এই বইয়ে আক্রমণের কৌশল শেখানো হয়েছে শুধু ঠেকানো শেখার জন্য। অনুমতি ছাড়া অন্যের অ্যাকাউন্ট, কম্পিউটার বা নেটওয়ার্কে ঢোকা যুক্তরাষ্ট্র, বাংলাদেশসহ প্রায় সব দেশে অপরাধ। অনুশীলন করো নিজের যন্ত্রে বা অনুশীলনের জন্য বানানো প্ল্যাটফর্মে।',
        foot='বিনামূল্যে, উন্মুক্ত। ভুল পেলে বা নতুন অধ্যায়ের প্রস্তাব থাকলে <a href="{repo}">GitHub-এ</a> জানাও। আইন, হেল্পলাইন আর সার্টিফিকেশনের তথ্য সময়ের সঙ্গে বদলায়, কাজে লাগানোর আগে অফিশিয়াল সূত্রে মিলিয়ে নিও।',
    ),
}


def read(f):
    meta, body = f.read_text(encoding='utf-8').split('\n---\n', 1)
    m = {}
    for line in meta.strip().splitlines():
        k, v = line.split(':', 1)
        m[k.strip()] = v.strip()
    m['body'] = body
    return m


def inline(text):
    """Escape plain quiz/glossary text, keep `code`."""
    bits = re.split(r'(`[^`]+`)', text)
    return ''.join(f'<code>{html.escape(x[1:-1])}</code>' if x.startswith('`') and x.endswith('`') and len(x) > 1 else html.escape(x) for x in bits)


def parse_quiz(block):
    qs = []
    for chunk in re.split(r'\n\s*\n', block.strip()):
        q = {'opts': [], 'why': ''}
        for line in chunk.strip().splitlines():
            line = line.strip()
            m = re.match(r'(Q:|প্রশ্ন:)\s*(.*)', line)
            w = re.match(r'(Why:|ব্যাখ্যা:)\s*(.*)', line)
            if m:
                q['q'] = m.group(2)
            elif line.startswith('+ ') or line.startswith('- '):
                q['opts'].append((line[0] == '+', line[2:].strip()))
            elif w:
                q['why'] = w.group(2)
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


QUIZ_RE = re.compile(r'<quiz>(.*?)</quiz>', re.S)


def script(t):
    js_t = '{' + ','.join(f'{k}:{v}' for k, v in [
        ('on', repr(t['done_on'])), ('off', repr(t['done_btn'])), ('prog', repr(t['progress'])),
        ('all', repr(t['all_done'])), ('score', repr(t['score'])), ('count', repr(t['gloss_count'])),
        ('bn', 'true' if t['other'] == 'en' else 'false')]) + '}'
    return r'''
<script>
(function(){
  var KEY='lcs-done',LANG='lcs-lang',DIG='%s',T=%s;
  var N=function(s){return String(s).replace(/\d/g,function(d){return DIG[d]})};
  function load(){try{return JSON.parse(localStorage.getItem(KEY)||'[]')}catch(e){return []}}
  function save(a){try{localStorage.setItem(KEY,JSON.stringify(a))}catch(e){}}
  document.querySelectorAll('a.lang').forEach(function(a){a.addEventListener('click',function(){
    try{localStorage.setItem(LANG,a.dataset.lang)}catch(e){}})});
  function paint(){
    var done=load();
    document.querySelectorAll('[data-page]').forEach(function(a){
      a.classList.toggle('done',done.indexOf(a.dataset.page)>=0)});
    var b=document.getElementById('done-btn');
    if(b){var on=done.indexOf(b.dataset.slug)>=0;b.textContent=on?T.on:T.off;b.classList.toggle('on',on)}
    var bar=document.getElementById('prog-bar');
    if(bar){var total=+bar.dataset.total,n=done.filter(function(s){return /^\d\d-/.test(s)}).length;
      bar.style.width=Math.round(100*n/total)+'%%';
      document.getElementById('prog-text').textContent=N(n+' / '+total)+' '+T.prog;
      var next=document.querySelector('[data-chapter]:not(.done)');
      var go=document.getElementById('continue');
      if(go&&next){go.href=next.getAttribute('href');go.querySelector('span').textContent=next.dataset.title;}
      if(go&&!next){go.querySelector('span').textContent=T.all;go.href='#deep';}
    }
  }
  var b=document.getElementById('done-btn');
  if(b)b.onclick=function(){var d=load(),i=d.indexOf(b.dataset.slug);
    if(i>=0)d.splice(i,1);else d.push(b.dataset.slug);save(d);paint();};
  paint();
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
          if(score&&sec.querySelectorAll('.q.answered').length===qs.length){
            var r=sec.querySelectorAll('.q.right').length,s=T.score;
            score.hidden=false;
            score.textContent=(T.bn?N(qs.length)+s[0]+' '+N(r)+s[1]:N(r)+' '+s[0]+' '+N(qs.length)+' '+s[1])+' '+(r===qs.length?s[2]:(r>=qs.length/2?s[3]:s[4]));
          }
        });
      });
    });
  });
  var gs=document.getElementById('gsearch');
  if(gs)gs.addEventListener('input',function(){
    var v=gs.value.trim().toLowerCase(),shown=0;
    document.querySelectorAll('.term').forEach(function(t){
      var on=!v||t.textContent.toLowerCase().indexOf(v)>=0;t.hidden=!on;if(on)shown++});
    document.getElementById('gcount').textContent=T.count.replace('{n}',N(shown));
  });
  var side=document.querySelector('nav.side');
  document.querySelectorAll('nav.side a').forEach(function(a){a.addEventListener('click',function(){side&&side.classList.remove('open')})});
})();
</script>''' % (t['digits'], js_t)


# Head script: if the reader picked the other language before, go there at once.
HEAD_JS = '''<script>(function(){try{var p=localStorage.getItem('lcs-lang');var l=document.documentElement.lang;
if(p&&p!==l){var a=document.querySelector('link[rel=alternate][hreflang="'+p+'"]');if(a)location.replace(a.getAttribute('href')+location.hash);}}catch(e){}})();</script>'''


def build(lang):
    t = L[lang]
    other = t['other']
    tr = str.maketrans('0123456789', t['digits'])
    num = (lambda n: str(n).translate(tr))
    src = here / 'src' / lang
    out = (root / 'book') if lang == 'en' else (root / 'bn' / 'book')
    home_dir = root if lang == 'en' else root / 'bn'
    out.mkdir(parents=True, exist_ok=True)
    parts = t['parts']

    chapters, topics = [], []
    for f in sorted(src.glob('[0-9][0-9]-*.md')):
        p = read(f)
        p['n'] = int(f.name[:2])
        p['slug'] = 'index' if p['n'] == 0 else f.stem
        p['kind'] = 'chapter'
        chapters.append(p)
    for f in sorted((src / 'topics').glob('*.md'), key=lambda f: int(f.name.split('-')[0])):
        p = read(f)
        p['n'] = int(f.name.split('-')[0])
        p['slug'] = 't-' + f.stem
        p['kind'] = 'topic'
        p['from'] = [int(x) for x in p.get('from', '').split(',') if x.strip()]
        topics.append(p)
    by_num = {c['n']: c for c in chapters}
    core = [c for c in chapters if c['n'] > 0]
    all_quizzes = []

    def quiz_html(qs):
        res = []
        for i, q in enumerate(qs, 1):
            opts = ''.join(f'<button type="button" data-ok="{1 if ok else 0}">{inline(x)}</button>' for ok, x in q['opts'])
            why = f'<p class="why" hidden><b>{t["why"]}</b> {inline(q["why"])}</p>' if q['why'] else ''
            res.append(f'<div class="q"><p class="qt"><b>{num(i)}.</b> {inline(q["q"])}</p><div class="opts">{opts}</div>{why}</div>')
        return ''.join(res)

    def md(text, page=None):
        holders = []

        def stash(m):
            qs = parse_quiz(m.group(1))
            if page is not None:
                all_quizzes.append((page, qs))
            holders.append(f'<section class="quiz"><h2 id="quiz">{t["quiz_h"]}</h2><p class="quiz-note">{t["quiz_note"]}</p>'
                           + quiz_html(qs) + '<p class="score" hidden></p></section>')
            return f'\n\nQUIZHOLDER{len(holders) - 1}X\n\n'
        text = QUIZ_RE.sub(stash, text)
        text = re.sub(r'<details>(?=\s*<summary>)', '<details markdown="1">', text)
        res = markdown.markdown(text, extensions=['md_in_html', 'tables', 'fenced_code', 'toc'])
        for i, h in enumerate(holders):
            res = res.replace(f'<p>QUIZHOLDER{i}X</p>', h)
        return res

    def nav(cur, chp):
        res = []
        for c in chapters:
            if c['n'] in parts:
                res.append(f'<li class="part">{parts[c["n"]][0]} · {parts[c["n"]][1]}</li>')
            label = '' if c['n'] == 0 else num(c['n'])
            aria = ' aria-current="page"' if c is cur else ''
            res.append(f'<li><a data-page="{c["slug"]}" href="{chp}{c["slug"]}.html"{aria}><b>{label}</b><span>{html.escape(c["short"])}</span></a></li>')
        res.append(f'<li class="part deep">{t["deep_part"]}</li>')
        for x in topics:
            aria = ' aria-current="page"' if x is cur else ''
            res.append(f'<li><a data-page="{x["slug"]}" href="{chp}{x["slug"]}.html"{aria}><b>◆</b><span>{html.escape(x["short"])}</span></a></li>')
        return '\n'.join(res)

    def page(p, body, css, chp, home, alt):
        """alt: lang -> href of this same page in that language, relative to this page."""
        title = re.sub('<[^>]+>', '', p['title'])
        alts = ''.join(f'<link rel="alternate" hreflang="{k}" href="{v}">' for k, v in alt.items())
        sw = f'<a class="lang" data-lang="{other}" hreflang="{other}" href="{alt[other]}" aria-label="{t["switch_aria"]}">🌐 {t["switch"]}</a>'
        return f'''<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title) if title == t["site"] else html.escape(title) + " · " + t["site"]}</title><meta name="description" content="{html.escape(t["desc"])}">
{alts}{HEAD_JS}
<link rel="stylesheet" href="{css}style.css"></head>
<body><div class="menu"><button onclick="document.querySelector('nav.side').classList.toggle('open')" aria-label="{t["menu_aria"]}">{t["menu"]}</button><a href="{home}"><b>{t["site"]}</b></a>{sw}</div>
<div class="layout"><nav class="side" aria-label="{t["nav_aria"]}"><a class="brand" href="{home}">{t["brand"]}</a><small>{t["tag"]}</small><div class="lang-row">{sw}</div><ol>{nav(p, chp)}</ol>
<p class="side-links"><a href="{home}">{t["home"]}</a><a href="{chp}glossary.html">{t["gloss_link"]}</a><a href="{chp}quiz.html">{t["quiz_link"]}</a><a href="{REPO}">GitHub</a></p></nav>
<main>{body}</main></div>{script(t)}
</body></html>'''

    def book_alt(slug):
        if lang == 'en':
            return {'en': f'{slug}.html', 'bn': f'../bn/book/{slug}.html'}
        return {'bn': f'{slug}.html', 'en': f'../../book/{slug}.html'}

    def write_book(p, body, slug):
        (out / f'{slug}.html').write_text(page(p, body, '' if lang == 'en' else '../../book/', '', '../index.html', book_alt(slug)), encoding='utf-8')

    def deep_box(n):
        rel = [x for x in topics if n in x['from']]
        if not rel:
            return ''
        items = ''.join(f'<a class="deep-card" data-page="{x["slug"]}" href="{x["slug"]}.html"><b>{x["short"]}</b><small>{x["subtitle"]}</small></a>' for x in rel)
        return f'<section class="deep-box"><h2 id="deeper">{t["deeper_h"]}</h2><p>{t["deeper_p"]}</p><div class="deep-grid">{items}</div></section>'

    def link(q, label, cls=''):
        return f'<a class="{cls}" href="{q["slug"]}.html"><small>{label}</small>{q["short"]}</a>'

    for p in chapters + topics:
        body = md(p['body'], p)
        if p['kind'] == 'chapter':
            i = chapters.index(p)
            prev = chapters[i - 1] if i else None
            nxt = chapters[i + 1] if i + 1 < len(chapters) else (topics[0] if topics else None)
            head = '' if p.get('cover') else f'<div class="kicker">{t["chapter"]} {num(p["n"])}</div><h1>{p["title"]}</h1><p class="subtitle">{p["subtitle"]}</p>'
            extra = deep_box(p['n'])
        else:
            i = topics.index(p)
            prev = topics[i - 1] if i else chapters[-1]
            nxt = topics[i + 1] if i + 1 < len(topics) else None
            back = ' · '.join(f'<a href="{by_num[n]["slug"]}.html">{t["chapter"]} {num(n)}: {by_num[n]["short"]}</a>' for n in p['from'])
            head = f'<div class="kicker">{t["topic"]} {num(p["n"])}</div><h1>{p["title"]}</h1><p class="subtitle">{p["subtitle"]}</p><p class="backlinks">{t["related"]} {back}</p>'
            extra = ''
        done = '' if p.get('cover') else f'<div class="done-row"><button id="done-btn" data-slug="{p["slug"]}" type="button">{t["done_btn"]}</button></div>'
        pager = '<div class="pager">' + (link(prev, t['prev']) if prev else '<span></span>') + (link(nxt, t['next'], 'next') if nxt else '<span></span>') + '</div>'
        write_book(p, head + body + extra + done + pager, p['slug'])

    # glossary
    terms = []
    gtext = (src / 'glossary.md').read_text(encoding='utf-8')
    for chunk in re.split(r'\n\s*\n', gtext.strip()):
        lines = chunk.strip().splitlines()
        if not lines or not lines[0].startswith('### '):
            continue
        f = [x.strip() for x in lines[0][4:].split('|')]
        name, en_name = f[0], f[1] if len(f) > 1 else f[0]
        refs = [int(x) for x in (f[2] if len(f) > 2 else '').split(',') if x.strip().isdigit() and int(x) in by_num]
        terms.append((name, en_name, refs, ' '.join(x.strip() for x in lines[1:])))
    cards = []
    for name, en_name, refs, text in terms:
        tid = 'g-' + re.sub(r'[^a-z0-9]+', '-', en_name.lower()).strip('-')
        nm = html.escape(name) + ('' if name == en_name else f' <small>{html.escape(en_name)}</small>')
        r = ''
        if refs:
            r = f'<p class="refs">{t["see"]} ' + ' · '.join(f'<a href="{by_num[n]["slug"]}.html">{t["chapter"]} {num(n)}</a>' for n in refs) + '</p>'
        cards.append(f'<div class="term" id="{tid}"><h3>{nm}</h3><p>{inline(text)}</p>{r}</div>')
    n_t = num(len(terms))
    gbody = (f'<div class="kicker">{t["gloss_kicker"]}</div><h1>{t["gloss_title"]}</h1><p class="subtitle">{t["gloss_sub"].format(n=n_t)}</p>'
             f'<p>{t["gloss_intro"]}</p><div class="gsearch"><input id="gsearch" type="search" placeholder="{t["gloss_ph"]}" aria-label="{t["gloss_aria"]}">'
             f'<small id="gcount">{t["gloss_count"].format(n=n_t)}</small></div><div class="terms">{"".join(cards)}</div>')
    write_book({'title': t['gloss_title'], 'short': t['gloss_title']}, gbody, 'glossary')

    # all quizzes
    qsecs, total_q = [], 0
    for p, qs in all_quizzes:
        total_q += len(qs)
        label = f'{t["chapter"]} {num(p["n"])}' if p['kind'] == 'chapter' else f'{t["topic_short"]} {num(p["n"])}'
        qsecs.append(f'<section class="quiz"><h2 id="q-{p["slug"]}">{label}: <a href="{p["slug"]}.html">{p["short"]}</a></h2>' + quiz_html(qs) + '<p class="score" hidden></p></section>')
    qbody = (f'<div class="kicker">{t["quiz_kicker"]}</div><h1>{t["quiz_title"]}</h1><p class="subtitle">{t["quiz_sub"].format(n=num(total_q))}</p>'
             f'<p>{t["quiz_intro"]}</p>{"".join(qsecs)}')
    write_book({'title': t['quiz_title'], 'short': 'quiz'}, qbody, 'quiz')

    # old file names -> new pages (the first version lived at book/)
    if lang == 'en':
        for old, new in OLD_SLUGS.items():
            (out / f'{old}.html').write_text(f'<!doctype html><meta charset="utf-8"><meta http-equiv="refresh" content="0; url={new}.html"><link rel="canonical" href="{new}.html"><a href="{new}.html">{new}</a>', encoding='utf-8')

    # home page
    h = HOME[lang]
    cards = []
    for c in core:
        if c['n'] in parts:
            if cards:
                cards.append('</div></section>')
            a, b = parts[c['n']]
            cards.append(f'<section class="path-part"><h3><span>{a}</span>{b}</h3><div class="path-grid">')
        cards.append(f'<a class="ch-card" data-page="{c["slug"]}" data-chapter data-title="{t["chapter"]} {num(c["n"])}: {html.escape(c["short"])}" href="book/{c["slug"]}.html"><b>{num(c["n"])}</b><span><strong>{c["title"]}</strong><small>{c["subtitle"]}</small></span></a>')
    cards.append('</div></section>')

    def with_ch(x):
        key = 'with_ch' if len(x['from']) == 1 else 'with_chs'
        return h[key].format(c=', '.join(num(n) for n in x['from']))
    deep = ''.join(f'<a class="deep-card big" data-page="{x["slug"]}" href="book/{x["slug"]}.html"><b>◆ {x["short"]}</b><small>{x["subtitle"]}</small><em>{with_ch(x)}</em></a>' for x in topics)
    n_ch = len(core)
    how = ''.join(f'<div><b>{num(i)}</b><strong>{a}</strong><small>{b}</small></div>' for i, (a, b) in enumerate(h['how'], 1))
    tools = ''.join(f'<a href="book/{u}"><b>{a}</b><small>{b.format(q=num(total_q), t=n_t)}</small></a>' for u, a, b in h['tools'])
    st = h['stats']
    home_body = f'''
<header class="hero">
<p class="kicker">{h["kicker"]}</p>
<h1>{t["brand"]}</h1>
<p class="lead">{h["lead"]}</p>
<div class="hero-btns"><a class="btn" href="book/index.html">{h["start"]}</a><a class="btn ghost" id="continue" href="book/{core[0]["slug"]}.html">{h["cont"]} <span>{h["cont_first"]}</span></a></div>
<div class="progress"><div class="bar"><i id="prog-bar" data-total="{n_ch}"></i></div><small id="prog-text">{num(0)} / {num(n_ch)} {t["progress"]}</small><small class="note">{h["prog_note"]}</small></div>
</header>
<section class="stats"><div><b>{num(n_ch)}</b><small>{st[0]}</small></div><div><b>{num(len(topics))}</b><small>{st[1]}</small></div><div><b>{num(total_q)}</b><small>{st[2]}</small></div><div><b>{n_t}</b><small>{st[3]}</small></div></section>
<section class="how">{how}</section>
<h2 id="path">{h["path_h"].format(n=num(n_ch))}</h2>
<p>{h["path_p"]}</p>
{"".join(cards)}
<h2 id="deep">{h["deep_h"]}</h2>
<p>{h["deep_p"]}</p>
<div class="deep-grid">{deep}</div>
<h2 id="tools">{h["tools_h"]}</h2>
<div class="tool-grid">{tools}</div>
<div class="box warn home-warn"><span class="t">{h["warn_t"]}</span><p>{h["warn"]}</p></div>
<footer class="foot"><p>{h["foot"].format(repo=REPO)}</p></footer>
'''
    alt = {'en': 'index.html', 'bn': 'bn/index.html'} if lang == 'en' else {'bn': 'index.html', 'en': '../index.html'}
    home = {'title': t['site'], 'short': 'home', 'slug': 'home'}
    res = page(home, home_body, 'book/' if lang == 'en' else '../book/', 'book/', 'index.html', alt)
    res = res.replace('<main>', '<main class="home">')
    (home_dir / 'index.html').write_text(res, encoding='utf-8')
    print(f'[{lang}] {len(chapters)} chapters, {len(topics)} topics, {total_q} quiz questions, {len(terms)} glossary terms, home page built')


for lang in ('en', 'bn'):
    build(lang)
