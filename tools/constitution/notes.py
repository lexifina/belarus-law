"""Two append-only commits on HEAD for konstitutsiya/ (the Constitution of the Republic of Belarus, edition in force
from 15 March 2022):

    python -X utf8 tools/constitution/notes.py --src DIR [--commit]

1. Correction: konstitutsiya/statya-148.md ends with the text of the ETALON-ONLINE site's cookie banner ("Для
   обеспечения удобства пользователей данный сайт использует файлы cookie ..."), read with the document. Everything
   from that sentence on is removed; the article and the signature ("Президент Республики Беларусь А.Лукашенко")
   stay. Checked: the words of what remains appear, in order, in the official page (SOURCE) just
   before the banner.
2. Documentation: konstitutsiya/notes.json and a line in konstitutsiya/README.md.
   - notes: the edition note the official text prints under its title ("КОНСТИТУЦИЯ РЕСПУБЛИКИ БЕЛАРУСЬ 1994 ГОДА
     (с изменениями и дополнениями, принятыми на республиканских референдумах ...) Изменения и дополнения: ..."),
     quoted from the page, and ETALON-ONLINE's list of editions with their entry-into-force dates.
   - status, from the Constitution's own words, dates counted from the entry into force of the 2022 changes
     (15 March 2022): Art. 142 part 2 (laws, edicts and orders to be brought into line "в течение двух лет") spent
     on 2024-03-15; Art. 147 part 3 (elections "в последнее воскресенье февраля 2024 г.") spent on 2024-02-25.
     Other transitional provisions (Arts. 143-146, 147 parts 1-2, 148) end on events whose dates the text does not
     give and are not listed.
"""
import argparse
import datetime as dt
import hashlib
import html
import json
import os
import re
import subprocess
import sys
import urllib.request
from pathlib import Path

SOURCE = 'https://etalonline.by/document/?regnum=v19402875&q_id=&date=2022-03-15&rnList=P02200001&history=0'
LIST = 'https://etalonline.by/document/?regnum=v19402875'
BANNER = 'Для обеспечения удобства пользователей данный сайт использует файлы cookie'
LINE = ('- `notes.json`: примечание официального текста о редакциях, перечень редакций ЭТАЛОН-ONLINE и истекшие '
        'переходные положения (ст. 142 ч. 2, ст. 147 ч. 3); `tools/constitution/notes.py`.\n')


def fetch(url: str, path: Path) -> str:
    if not path.exists():
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        path.write_bytes(urllib.request.urlopen(req, timeout=120).read())
    return path.read_text(encoding='utf-8', errors='replace')


def flat(page: str) -> str:
    page = re.sub(r'<script.*?</script>|<style.*?</style>', ' ', page, flags=re.S)
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', page))).strip()


def git(*x, env=None) -> str:
    return subprocess.run(['git', *x], check=True, capture_output=True, env=env).stdout.decode('utf-8').strip()


def commit(paths: list, msg: str) -> str:
    now = dt.datetime.now(dt.timezone.utc).replace(microsecond=0)
    when = max(now, dt.datetime.fromisoformat(git('log', '-1', '--format=%cI')) + dt.timedelta(seconds=1))
    env = dict(os.environ, GIT_AUTHOR_NAME='Lexifina', GIT_AUTHOR_EMAIL='belarus-law@lexifina.com',
               GIT_AUTHOR_DATE=when.isoformat(), GIT_COMMITTER_DATE=when.isoformat())
    git('add', '--sparse', *paths)
    git('-c', 'user.name=Lexifina', '-c', 'user.email=belarus-law@lexifina.com', 'commit', '-q', '-m', msg, env=env)
    return git('log', '-1', '--format=%H')


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument('--src', required=True, type=Path)
    ap.add_argument('--commit', action='store_true')
    a = ap.parse_args()
    a.src.mkdir(parents=True, exist_ok=True)
    page = flat(fetch(SOURCE, a.src / 'e2022.html'))
    lst = flat(fetch(LIST, a.src / 'etalon.html'))
    print('sha256', hashlib.sha256((a.src / 'e2022.html').read_bytes()).hexdigest()[:16])

    # 1. correction
    p = Path('konstitutsiya/statya-148.md')
    t = p.read_text(encoding='utf-8')
    if BANNER in t:
        kept = t[:t.index(BANNER)].rstrip() + '\n'
        body = ' '.join(re.findall(r'\w+', kept.split('\n', 1)[1]))  # words: the page prints "116<sup>1</sup>"
        words = ' '.join(re.findall(r'\w+', page))
        i = words.find(body)
        if i < 0 or not words[i + len(body):].lstrip().startswith(' '.join(re.findall(r'\w+', BANNER))):
            sys.exit('statya-148.md: the text kept is not the official text before the banner')
        p.write_text(kept, encoding='utf-8', newline='\n')
        print('statya-148.md: banner removed')
        if a.commit:
            print(commit([str(p), 'tools/constitution/notes.py'], (
                'Correction: Конституция, the site\'s cookie banner removed from Art. 148\n\n'
                'konstitutsiya/statya-148.md ended with the cookie banner of the page the text was read from\n'
                '("Для обеспечения удобства пользователей данный сайт использует файлы cookie ..."). It is\n'
                'removed; the article and the signature stay. 1 file; no other change.\n\n'
                'tools/constitution/notes.py recreates this commit.\n\n'
                'Kind: correction\nIn-force: 2022-03-15\nCorrects: konstitutsiya 2022-03-15..\n'
                f'Supersedes: {git("log", "-1", "--format=%H", "--", str(p))}\n'
                'Reason: website text read with the document\nAct-path: konstitutsiya\n'
                f'Source: {SOURCE}\n')))

    # 2. notes
    m = re.search(r'(КОНСТИТУЦИЯ РЕСПУБЛИКИ БЕЛАРУСЬ 1994 ГОДА \(с изменениями и дополнениями, принятыми на '
                  r'республиканских референдумах [^)]*\)) (Изменения и дополнения: [^)]*\))', page)
    if not m:
        sys.exit('edition note not found in the official text')
    notes = [{'provision': 'Конституция (заголовок)', 'note': f'{m.group(1)} {m.group(2)}', 'source': SOURCE}]
    eds = re.findall(r'((?:с изменениями \(дополнениями\), внесенными [^(]+?)|Исходный текст) \((действующая|'
                     r'недействующая) редакция\)(?: дата вступления в силу - ([\d.]+))?', lst)
    if len(eds) != 4:
        sys.exit(f'{len(eds)} editions listed, not 4')
    for label, state, day in eds:
        notes.append({'provision': 'Конституция (редакции ЭТАЛОН-ONLINE)',
                      'note': f'{label.strip()} ({state} редакция)' + (f', дата вступления в силу - {day}' if day
                                                                       else ''), 'source': LIST})
    status = [
        {'provision': 'Статья 142, часть вторая', 'state': 'spent',
         'by': 'its own terms: «В течение двух лет после вступления в силу изменений и дополнений Конституции» '
               '(в силу 2022-03-15)', 'date': '2024-03-15', 'source': SOURCE},
        {'provision': 'Статья 147, часть третья', 'state': 'spent',
         'by': 'its own terms: выборы «в последнее воскресенье февраля 2024 г.»', 'date': '2024-02-25',
         'source': SOURCE},
    ]
    for s in status:
        q = re.search(r'«([^»]+)»', s['by']).group(1)
        if q not in page:
            sys.exit(f'not in the official text: {q}')
    assert dt.date(2024, 2, 25).weekday() == 6 and dt.date(2024, 3, 3).month == 3
    d = Path('konstitutsiya')
    (d / 'notes.json').write_text(json.dumps({'status': status, 'notes': notes}, ensure_ascii=False, indent=2) + '\n',
                                  encoding='utf-8', newline='\n')
    rd = d / 'README.md'
    old = rd.read_text(encoding='utf-8') if rd.exists() else '# Конституция Республики Беларусь\n\n'
    if LINE not in old:
        rd.write_text(old + LINE, encoding='utf-8', newline='\n')
    print(f'notes.json: {len(status)} status, {len(notes)} notes')
    if a.commit:
        print(commit(['konstitutsiya/notes.json', 'konstitutsiya/README.md', 'tools/constitution/notes.py'], (
            'Конституция: edition notes and spent transitional provisions in konstitutsiya/notes.json\n\n'
            'The edition note printed under the title of the official text, ETALON-ONLINE\'s list of the\n'
            'editions, and Art. 142 part 2 and Art. 147 part 3 as spent by their own terms (2024-03-15,\n'
            '2024-02-25).\n\n'
            'tools/constitution/notes.py recreates this commit.\n\n'
            f'Kind: documentation\nIn-force: 2022-03-15\nSource: {SOURCE}\n')))


if __name__ == '__main__':
    main()
