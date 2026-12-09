#!/usr/bin/env python3
"""Release the next poem of the book. Standard library only.

The full book is kept encrypted in queue.enc. The daily workflow decrypts it
to a temporary file and runs this script. The script adds one poem to
data/released.json and writes its share page kavita/NNN.html.
It adds nothing if a poem was already released today (India time).
"""
import argparse, datetime, html, json, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.environ.get('SITE_URL', 'https://kartikeytripathiram.github.io').rstrip('/')
IST = datetime.timezone(datetime.timedelta(hours=5, minutes=30))
POET = 'कार्तिकेय त्रिपाठी ‘राम’'
BOOK = 'मंद-मंद मुस्काते भोले'


def label(n):
    return 'वंदना' if n == 0 else f'कविता {n}'


def page(p):
    e = html.escape
    first = p['b'].split('\n\n')[0].replace('\n', ' / ')
    desc = (first[:150] + '…') if len(first) > 150 else first
    url = f"{SITE}/kavita/{p['n']:03d}.html"
    stanzas = ''.join(f'<p>{e(s).replace(chr(10), "<br>")}</p>' for s in p['b'].split('\n\n'))
    note = f'<p class="note">{e(p["note"])}</p>' if p.get('note') else ''
    return f'''<!DOCTYPE html>
<html lang="hi">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(p['t'])} – {e(POET)}</title>
<meta name="description" content="{e(desc)}">
<meta property="og:type" content="article">
<meta property="og:site_name" content="{e(BOOK)}">
<meta property="og:title" content="{e(p['t'])} | {e(POET)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/assets/img/og.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{e(BOOK)} – पुस्तक का आवरण">
<meta name="twitter:card" content="summary_large_image">
<meta name="robots" content="index, follow, noai, noimageai">
<link rel="canonical" href="{url}">
<link rel="stylesheet" href="../assets/kavita.css">
</head>
<body>
<main>
<p class="crumb"><a href="../">{e(BOOK)}</a> · {e(label(p['n']))}</p>
<h1>{e(p['t'])}</h1>
<div class="tri" aria-hidden="true"><i></i><i></i><i></i></div>
<article class="verse">{stanzas}</article>
{note}
<p class="by">— {e(POET)}</p>
<p class="copy">© कार्तिकेय त्रिपाठी ‘राम’ · सर्वाधिकार सुरक्षित। बिना अनुमति नकल या पुनर्प्रकाशन वर्जित।</p>
<p><a class="btn" href="../#kavita-{p['n']}">पूरे संग्रह में पढ़ें</a></p>
</main>
</body>
</html>
'''


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--queue', required=True, help='decrypted queue JSON file')
    ap.add_argument('--date', help='release date YYYY-MM-DD (default: today in India)')
    a = ap.parse_args()
    today = a.date or datetime.datetime.now(IST).date().isoformat()
    with open(a.queue, encoding='utf-8') as f:
        queue = json.load(f)
    rel_path = os.path.join(ROOT, 'data', 'released.json')
    released = []
    if os.path.exists(rel_path):
        with open(rel_path, encoding='utf-8') as f:
            released = json.load(f)
    if any(p['d'] == today for p in released):
        print('A poem is already released for', today)
        return 0
    if len(released) >= len(queue):
        print('All poems are released.')
        return 0
    p = dict(queue[len(released)])
    p['d'] = today
    p.pop('page', None)
    released.append(p)
    with open(rel_path, 'w', encoding='utf-8') as f:
        json.dump(released, f, ensure_ascii=False, indent=1)
        f.write('\n')
    os.makedirs(os.path.join(ROOT, 'kavita'), exist_ok=True)
    with open(os.path.join(ROOT, 'kavita', f"{p['n']:03d}.html"), 'w', encoding='utf-8') as f:
        f.write(page(p))
    print(f"Released {label(p['n'])}: {p['t']} ({today})")
    return 0


if __name__ == '__main__':
    sys.exit(main())
