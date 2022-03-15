"""Adds the Belarusian text of the Constitution (edition in force from 15 March 2022) as konstitutsiya/be/, beside the
Russian text in konstitutsiya/ (append-only: one new commit on HEAD). Belarusian and Russian are both state
languages (Art. 17).

    python -X utf8 tools/constitution/belarusian.py --src DIR [--commit]

1. Fetches into DIR (unless already there) the Belarusian text published on the National Legal Internet Portal
   (pravo.by, SOURCE): "Канстытуцыя 1994 года (са змяненнямі і дапаўненнямі, прынятымі на рэспубліканскіх
   рэферэндумах 24 лістапада 1996 г., 17 кастрычніка 2004 г. і 27 лютага 2022 г.)". Prints its sha256.
2. Parses the page from the Preamble ("Мы, народ Рэспублікі Беларусь") to the signature ("А.Лукашэнка"): the
   Preamble's lines (the page's <br> breaks) go to preambula.md under the title; each "Артыкул N." opens
   statya-NNN.md ("Артыкул 116<sup>1</sup>" is statya-116-1.md, "# Артыкул 116-1", as in the Russian files), one
   line per paragraph; the section and chapter headings (h2/h3) are left out, as in the Russian files; the
   signature closes statya-148.md, as in the Russian file.
3. Checks: the articles are the same, in the same order, as the Russian files in konstitutsiya/; the words written
   (headings and article labels aside) are every word of the page from the Preamble to the signature, headings
   aside, in order.
4. --commit: authored by the Decision of the republican referendum of 4 March 2022 as the Russian text of this
   edition is (noon Minsk time on 2022-03-15), committer Lexifina, dated now, never earlier than HEAD's.
"""
import argparse
import datetime as dt
import hashlib
import html
import os
import re
import subprocess
import sys
import urllib.request
from pathlib import Path

SOURCE = ('https://pravo.by/pravovaya-informatsiya/pomniki-gistoryi-prava-belarusi/kanstytutsyynae-prava-belarusi/'
          'kanstytutsyi-belarusi/kanstytutsyya-1994-goda-sa-zmyanennyami-i-dapa-nennyami2022/')
START = 'Мы, народ Рэспублікі Беларусь'
END = 'А.Лукашэнка'
WORD = re.compile(r'\w+')
# an article label once <b> tags are dropped: "Артыкул 89<sup>2</sup>." (the full stop may stand outside)
LABEL = r'\s*Артыкул\s*(\d+)\s*(?:<sup>\s*(\d+)\s*</sup>)?\s*\.\s*(.*)$'


def clean(s: str) -> str:
    s = re.sub(r'<sup>\s*(\d+)\s*</sup>', r'-\1', s)
    return ' '.join(html.unescape(re.sub(r'<[^>]+>', ' ', s)).replace('\xa0', ' ').split())


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument('--src', required=True, type=Path)
    ap.add_argument('--commit', action='store_true')
    a = ap.parse_args()
    f = a.src / 'be-2022.html'
    if not f.exists():
        a.src.mkdir(parents=True, exist_ok=True)
        req = urllib.request.Request(SOURCE, headers={'User-Agent': 'Mozilla/5.0'})
        f.write_bytes(urllib.request.urlopen(req, timeout=120).read())
    raw = f.read_bytes()
    sha = hashlib.sha256(raw).hexdigest()
    page = raw.decode('utf-8')
    i = page.index(START)
    i = page.rindex('<p', 0, i)
    j = page.index(END, i) + len(END)
    part = re.sub(r'<a name="[^"]*"></a>', '', page[i:j].replace('&nbsp;', ' '))  # anchors before some labels
    blocks = re.findall(r'<(p|h\d)\b[^>]*>(.*?)(?:</\1>|$)', part, re.S)
    pre, arts, cur, heads = [], {}, None, []
    for tag, inner in blocks:
        if tag.startswith('h'):
            heads.append(clean(inner))
            continue
        if cur is None and not re.match(r'\s*<b>\s*Артыкул', inner):
            pre += [clean(x) for x in re.split(r'<br\s*/?>', inner) if clean(x)]
            continue
        m = re.match(LABEL, re.sub(r'</?b>', '', inner), re.S) if re.match(r'\s*<b>', inner) else None
        if m:
            cur = m.group(1) + (f'-{m.group(2)}' if m.group(2) else '')
            arts[cur] = [clean(m.group(3))] if clean(m.group(3)) else []
            continue
        lines = [clean(x) for x in re.split(r'<br\s*/?>', inner) if clean(x)]
        arts[cur] += lines
    ru = [re.match(r'statya-(\d+)(-\d+)?\.md', p.name) for p in Path('konstitutsiya').glob('statya-*.md')]
    ru = sorted(((int(m.group(1)), m.group(2) or '') for m in ru))
    be = [(int(k.split('-')[0]), '-' + k.split('-')[1] if '-' in k else '') for k in arts]
    if be != ru:
        sys.exit(f"articles differ from the Russian files: {len(be)} vs {len(ru)}: {sorted(set(ru) ^ set(be))[:12]}")
    files = {'preambula.md': '# Прэамбула\nКАНСТЫТУЦЫЯ РЭСПУБЛІКІ БЕЛАРУСЬ\n' + '\n'.join(pre) + '\n'}
    for k, lines in arts.items():
        n, _, s = k.partition('-')
        files[f'statya-{int(n):03d}{"-" + s if s else ""}.md'] = f'# Артыкул {k}\n' + '\n'.join(lines) + '\n'
    body = re.sub(r'<h\d\b.*?</h\d>', ' ', part, flags=re.S)
    body = re.sub(r'<p\b[^>]*>\s*<b>.*?(?=</p>)', lambda m: re.sub(r'^(<p\b[^>]*>)' + LABEL[3:-5], r'\1 ',
                                                                     re.sub(r'</?b>', '', m.group(0))), body,
                  flags=re.S)
    want = WORD.findall(clean(body))
    got = [w for name, t in files.items() for w in WORD.findall(t.split('\n', 2 if name == 'preambula.md' else 1)[-1])]
    if got != want:
        sys.exit('the words written differ from the page')
    d = Path('konstitutsiya/be')
    d.mkdir(parents=True, exist_ok=True)
    for name, t in files.items():
        (d / name).write_text(t, encoding='utf-8', newline='\n')
    print(f'sha256 {sha}; preamble + {len(arts)} articles; {len(got)}/{len(want)} words match; {len(heads)} headings')
    if a.commit:
        git = lambda *x, env=None: subprocess.run(['git', *x], check=True, capture_output=True,
                                                  env=env).stdout.decode('utf-8').strip()
        now = dt.datetime.now(dt.timezone.utc).replace(microsecond=0)
        when = max(now, dt.datetime.fromisoformat(git('log', '-1', '--format=%cI')) + dt.timedelta(seconds=1))
        env = dict(os.environ, GIT_AUTHOR_NAME='Решение республиканского референдума от 04.03.2022',
                   GIT_AUTHOR_EMAIL='p02200001@pravo.by.invalid', GIT_AUTHOR_DATE='2022-03-15T12:00:00+03:00',
                   GIT_COMMITTER_DATE=when.isoformat())
        git('add', '--sparse', str(d), 'tools/constitution/belarusian.py')
        msg = ('Канстытуцыя: Belarusian text of the edition in force from 2022-03-15\n\n'
               'The Belarusian text (both Belarusian and Russian are state languages, Art. 17) of the Constitution\n'
               'as amended by the referendums of 24 November 1996, 17 October 2004 and 27 February 2022, from the\n'
               f'National Legal Internet Portal, in konstitutsiya/be/: preamble and {len(arts)} articles, the same as\n'
               f'the Russian files. {len(got)}/{len(want)} words match the page.\n\n'
               'tools/constitution/belarusian.py recreates this commit.\n\n'
               f'Kind: constitution\nIn-force: 2022-03-15\nLanguage: be\nSource: {SOURCE}\nSource-sha256: {sha}\n')
        git('-c', 'user.name=Lexifina', '-c', 'user.email=belarus-law@lexifina.com', 'commit', '-q', '-m', msg,
            env=env)
        print(git('log', '-1', '--format=%H'))


if __name__ == '__main__':
    main()
