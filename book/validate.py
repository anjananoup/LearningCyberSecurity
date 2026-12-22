"""Check source pages before building.

    python book/validate.py                 # check every page in both languages
    python book/validate.py 03-phishing     # check one page (en + bn pair)

Checks: header format, quiz syntax (exactly one correct option), balanced boxes,
no blank lines inside <svg>, leftover names from the old story, and that the
English and Bangla files match (same boxes, figures and quiz answers).
"""
import pathlib
import re
import sys

src = pathlib.Path(__file__).parent / 'src'
OLD = ['নাজমা', 'খালা', 'মিতু', 'শিউলি', 'কামাল', 'রাফি', 'জুবায়ের', 'শাড়িঘর', 'Nazma', 'Najma', 'Khala', 'Mitu', 'sharighor']
Q = {'en': ('Q:', 'Why:'), 'bn': ('প্রশ্ন:', 'ব্যাখ্যা:')}


def parse(lang, f):
    errs = []
    text = f.read_text(encoding='utf-8')
    if f.name == 'glossary.md':
        text = 'title: g\nsubtitle: g\nshort: g\n---\n' + text
    if '\n---\n' not in text:
        return None, [f'{f}: no header separator line "---"']
    meta, body = text.split('\n---\n', 1)
    m = {}
    for line in meta.strip().splitlines():
        if ':' not in line:
            errs.append(f'{f}: bad header line {line!r}')
            continue
        k, v = line.split(':', 1)
        m[k.strip()] = v.strip()
    for k in ('title', 'subtitle', 'short'):
        if k not in m:
            errs.append(f'{f}: header missing {k}')
    qk, wk = Q[lang]
    answers = []
    for block in re.findall(r'<quiz>(.*?)</quiz>', body, re.S):
        for chunk in re.split(r'\n\s*\n', block.strip()):
            lines = [x.strip() for x in chunk.strip().splitlines() if x.strip()]
            if not lines:
                continue
            if not lines[0].startswith(qk):
                errs.append(f'{f}: quiz question must start with {qk!r}: {lines[0][:60]!r}')
            opts = [x for x in lines if x[:2] in ('+ ', '- ')]
            ok = [i for i, x in enumerate(opts) if x.startswith('+ ')]
            if len(ok) != 1 or not 2 <= len(opts) <= 5:
                errs.append(f'{f}: quiz needs 2-5 options with exactly one "+": {lines[0][:60]!r}')
            if not any(x.startswith(wk) for x in lines):
                errs.append(f'{f}: quiz question has no {wk!r} line: {lines[0][:60]!r}')
            for x in lines:
                if not (x.startswith(qk) or x[:2] in ('+ ', '- ') or x.startswith(wk)):
                    errs.append(f'{f}: unexpected quiz line {x[:60]!r}')
            answers.append((len(opts), ok[0] if ok else -1))
    for svg in re.findall(r'<svg.*?</svg>', body, re.S):
        if re.search(r'\n\s*\n', svg):
            errs.append(f'{f}: blank line inside <svg> (breaks markdown)')
    if body.count('<div') != body.count('</div>'):
        errs.append(f'{f}: <div> and </div> counts differ')
    if body.count('<details') != body.count('</details>'):
        errs.append(f'{f}: <details> counts differ')
    for name in OLD:
        if re.search(r'(?<![\w\u0980-\u09FF])' + re.escape(name.lower()) + r'(?![\w\u0980-\u09FF])', text.lower()):
            errs.append(f'{f}: old story name {name!r} still present')
    if re.search(r'^# ', body, re.M):
        errs.append(f'{f}: "#" heading (use ## and ###)')
    boxes = re.findall(r'class="box ([a-z]+)"', body)
    info = dict(meta=m, answers=answers, boxes=boxes, figs=body.count('<figure'),
                svgs=body.count('<svg'), cliff='class="cliff"' in body, words=len(body.split()))
    return info, errs


def pages():
    names = set()
    for lang in ('en', 'bn'):
        for f in (src / lang).rglob('*.md'):
            names.add(str(f.relative_to(src / lang)))
    return sorted(names)


def main(args):
    names = pages()
    if args:
        names = [n for n in names if any(a in n for a in args)]
    bad = 0
    for n in names:
        info = {}
        for lang in ('en', 'bn'):
            f = src / lang / n
            if not f.exists():
                print(f'MISSING {lang}/{n}')
                bad += 1
                continue
            i, errs = parse(lang, f)
            info[lang] = i
            for e in errs:
                print(e)
            bad += len(errs)
        if len(info) == 2 and info['en'] and info['bn'] and n != 'glossary.md':
            a, b = info['en'], info['bn']
            for k in ('answers', 'boxes', 'figs', 'svgs', 'cliff'):
                if a[k] != b[k]:
                    print(f'{n}: en and bn differ in {k}: {a[k]} vs {b[k]}')
                    bad += 1
            if a['meta'].get('from') != b['meta'].get('from'):
                print(f'{n}: en and bn differ in "from"')
                bad += 1
            print(f'ok-ish {n}: en {a["words"]} words, bn {b["words"]} words, {len(a["answers"])} quiz q, {a["figs"]} figs')
    print('PROBLEMS:', bad)
    return bad


if __name__ == '__main__':
    sys.exit(1 if main(sys.argv[1:]) else 0)
