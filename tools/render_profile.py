"""Render the GitHub profile: one bilingual README.md (English, then Turkish) and its SVG star map and cards.

Standard library only.
    python tools/render_profile.py          # render from tools/projects.json + tools/repos.json, no network
    python tools/render_profile.py --sync   # first read the public repositories from GitHub: new ones get a star and a card
    python tools/render_profile.py --check  # exit 1 if a curated text is still missing (entries marked "auto")

A new repository appears by itself with its GitHub description ("English | Türkçe" fills both languages). To curate it,
edit its entry in tools/projects.json and remove "auto".
"""
import json
import os
import random
import re
import sys
import urllib.error
import urllib.request
from datetime import datetime, timezone
from html import escape
from pathlib import Path
from xml.etree import ElementTree

ROOT = Path(__file__).resolve().parents[1]
USER = 'yigityildiz0'
GH = f'https://github.com/{USER}/'
API = 'https://api.github.com/'
FONT = json.loads((ROOT / 'tools/font/archivo.json').read_text('utf-8'))
W, H = 1000, 430      # the map itself is the part right of x = 440
LABEL = 17

THEMES = {
    'light': dict(bg='#EEF2FF', fg='#17203B', sub='#4A5475', line='#17203B', ai='#2F55D4', notes='#7A3FC0', other='#A8500F'),
    'dark': dict(bg='#141B36', fg='#F3F5FF', sub='#B4BDDC', line='#C9D3FF', ai='#8FB0FF', notes='#CFA9FF', other='#FFBE73'),
}
# group: section title EN, TR, name on the map EN, TR, map position of that name
GROUPS = {
    'ai': ('Work with several AI models', 'Birden çok yapay zekâ modeliyle çalış', 'AGENTS', 'AJANLAR', (478, 60)),
    'notes': ('See inside your Obsidian vault', 'Obsidian kasanın içini gör', 'OBSIDIAN', 'OBSIDIAN', (872, 62)),
    'other': ('Language, looks and Windows', 'Dil, görünüm ve Windows', 'EVERYDAY', 'GÜNLÜK', (880, 400)),
}
GUESS = (('notes', {'obsidian', 'obsidian-plugin', 'pkm', 'second-brain'}),
         ('ai', {'claude-code', 'codex', 'ai-agents', 'llm', 'mcp', 'agent-skills', 'gemini', 'ai-tools'}))

ICONS = {   # 48x36 line icons, stroke only
    'gauge': '<path d="M6 30a18 18 0 1 1 36 0"/><path d="M24 30l9-11"/><circle cx="24" cy="30" r="2.5"/><path d="M10 30h4M34 30h4M24 12v4"/>',
    'band': '<rect x="2" y="4" width="44" height="12" rx="6"/><rect x="2" y="4" width="28" height="12" rx="6"/><path d="M4 26h40M4 32h26"/>',
    'office': '<rect x="3" y="20" width="42" height="5" rx="2"/><path d="M8 25v9M40 25v9"/><rect x="15" y="6" width="18" height="12" rx="2"/><path d="M24 18v2"/><circle cx="9" cy="10" r="4"/>',
    'orchestra': '<circle cx="24" cy="6" r="4"/><circle cx="7" cy="30" r="4"/><circle cx="24" cy="30" r="4"/><circle cx="41" cy="30" r="4"/><path d="M22 10L9 26M24 10v16M26 10l13 16"/>',
    'language': '<path d="M3 32L12 5l9 27M6.5 22h11"/><path d="M28 14h17M36.5 9v5M30 32c6-3 10-9 11-18M33 22c3 4 7 7 12 9"/>',
    'utility': '<rect x="2" y="2" width="44" height="32" rx="5"/><path d="M10 12l6 6-6 6M23 24h12"/>',
    'orbit': '<circle cx="24" cy="18" r="6"/><ellipse cx="24" cy="18" rx="21" ry="8" transform="rotate(-20 24 18)"/><circle cx="41" cy="11" r="2.2"/>',
    'web': '<rect x="2" y="2" width="44" height="32" rx="5"/><path d="M2 11h44M8 7h1M14 7h1M10 18h12v10H10zM28 18h11M28 24h11"/>',
    'bridge': '<path d="M2 28h44M8 28V12M40 28V12M2 22c3-2 5-6 6-10 6 13 26 13 32 0 1 4 3 8 6 10M18 21v7M24 22v6M30 21v7"/>',
    'panel': '<rect x="2" y="2" width="44" height="32" rx="5"/><path d="M30 2v32M38 10v12M34 18l4 4 4-4"/>',
    'pulse': '<path d="M2 18h10l5-12 9 26 7-17h12"/>',
    'brain': '<path d="M22 4c-9-3-18 3-17 12-4 8 4 17 13 15 3-.6 4-3 4-6zM26 4c9-3 18 3 17 12 4 8-4 17-13 15-3-.6-4-3-4-6z"/><path d="M11 14h5l6 5M37 14h-5l-6 5M13 23h5M35 23h-5"/>',
}


def put(path, text):
    p = ROOT / path
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text.rstrip() + '\n', encoding='utf-8', newline='\n')


def run(s, face, track=0):
    """Outline of a line of text in font units, and its length. Outlines look the same everywhere and need no font."""
    glyphs, kern, d, pen = FONT[face]['glyphs'], FONT[face]['kern'], '', 0
    for a, b in zip(s, s[1:] + ' '):
        adv, x, y, body = glyphs.get(a, glyphs['?'])
        d += f'M{pen + x} {y}{body}' if body else ''
        pen += adv + kern.get(a + b, 0) + track
    return d, pen


def width(s, size, face='text'):
    return run(s, face)[1] * size / 1000


def text(x, y, s, size, fill, face='text', track=0, halo=None):
    k = size / 1000
    edge = f' stroke="{halo}" stroke-width="{5 / k:.0f}" stroke-linejoin="round" paint-order="stroke"' if halo else ''
    return f'<path transform="translate({x:g} {y:g}) scale({k:g} {-k:g})" fill="{fill}"{edge} d="{run(s, face, track)[0]}"/>'


def wrap(s, limit, size):
    lines = ['']
    for word in s.split():
        if width(f'{lines[-1]} {word}'.strip(), size) > limit:
            lines.append('')
        lines[-1] = f'{lines[-1]} {word}'.strip()
    return lines


def svg(w, h, title, body, css=''):
    style = f'<style>{css}</style>' if css else ''
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" '
            f'aria-labelledby="t"><title id="t">{escape(title)}</title>{style}{body}</svg>')


def star(x, y, r, color, cls=''):
    """Four-pointed star around a solid core."""
    q = r * 0.2
    pts = ' '.join(f'{x + a:.1f},{y + b:.1f}' for a, b in
                   ((0, -r), (q, -q), (r, 0), (q, q), (0, r), (-q, q), (-r, 0), (-q, -q)))
    return f'<g{cls}><polygon points="{pts}" fill="{color}"/><circle cx="{x}" cy="{y}" r="{r * 0.36:.1f}" fill="{color}"/></g>'


# ---------------------------------------------------------------- data

def api(path):
    head = {'Accept': 'application/vnd.github+json', 'User-Agent': 'profile-renderer'}
    if os.environ.get('GITHUB_TOKEN'):
        head['Authorization'] = 'Bearer ' + os.environ['GITHUB_TOKEN']
    try:
        with urllib.request.urlopen(urllib.request.Request(API + path, headers=head), timeout=30) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        if e.code == 404:
            return None
        raise


def dump(path, data):
    s = json.dumps(data, ensure_ascii=False, indent=2)
    put(path, re.sub(r'\[\s+(\d+),\s+(\d+)\s+\]', r'[\1, \2]', s))


def sync(projects):
    """Public, own, active repositories only (this endpoint never lists private ones)."""
    live = [r for r in api(f'users/{USER}/repos?per_page=100') or []
            if not r['private'] and not r['fork'] and not r['archived'] and r['name'] != USER]
    if not live:
        raise SystemExit('GitHub returned no repositories; nothing changed.')
    facts = {}
    for r in sorted(live, key=lambda r: r['name']):
        rel = api(f"repos/{USER}/{r['name']}/releases/latest") or {}
        facts[r['name']] = {'language': r['language'], 'version': rel.get('tag_name'), 'pushed': r['pushed_at'][:10]}
        p = next((p for p in projects if p.get('repo') == r['name']), None)
        if p and not p.get('auto'):
            continue
        en, _, tr = (r['description'] or 'New project; its README explains it. | Yeni proje; ayrıntılar README dosyasında.').partition(' | ')
        new = {'repo': r['name'], 'title': ' '.join(w[:1].upper() + w[1:] for w in r['name'].split('-')),
               'group': next((g for g, tags in GUESS if tags & set(r['topics'])), 'other'),
               'desc': {'en': en.strip(), 'tr': (tr or en).strip()}, 'auto': True}
        p.update(new) if p else projects.append(new)
        print('new' if not p else 'refreshed', r['name'])
    dump('tools/repos.json', facts)
    return facts


# ---------------------------------------------------------------- star map

def label_box(x, y, title, side):
    w = width(title, LABEL)
    return (x + 15, y - 12, x + 15 + w, y + 10) if side == 'r' else (x - 15 - w, y - 12, x - 15, y + 10)


def hits(a, b, pad=4):
    return a[0] < b[2] + pad and b[0] < a[2] + pad and a[1] < b[3] + pad and b[1] < a[3] + pad


def place(projects):
    """Fixed stars stay where they are; a star without a position takes the free spot nearest to its constellation."""
    boxes = [(x - 4, y - 14, x + width(max(n[2:4], key=len), 12, 'bold') + 24, y + 4) for *n, (x, y) in GROUPS.values()]
    for p in sorted(projects, key=lambda p: 'star' not in p):
        body = lambda x, y: (x - 13, y - 13, x + 13, y + 13)
        if 'star' in p:
            x, y = p['star']
            tries = [(x, y)]
        else:
            own = [q['star'] for q in projects if q['group'] == p['group'] and 'star' in q] or [(720, 215)]
            cx, cy = sum(s[0] for s in own) / len(own), sum(s[1] for s in own) / len(own)
            tries = sorted(((x, y) for x in range(470, 981, 15) for y in range(40, 401, 15)),
                           key=lambda s: (s[0] - cx) ** 2 + (s[1] - cy) ** 2)
        for x, y in tries:
            side = next((s for s in 'rl' if 440 < label_box(x, y, p['title'], s)[0] and label_box(x, y, p['title'], s)[2] < W - 14
                         and not any(hits(b, c) for b in (body(x, y), label_box(x, y, p['title'], s)) for c in boxes)), None)
            if side:
                p['star'], p['_side'] = [x, y], side
                boxes += [body(x, y), label_box(x, y, p['title'], side)]
                break
        else:
            if 'star' in p:
                raise SystemExit(f"{p['title']}: its star or label collides on the map; move it in projects.json")
            print('no room on the map for', p['title'])


def links(points):
    """Shortest tree through the stars of one constellation."""
    done, rest, out = points[:1], points[1:], []
    while rest:
        a, b = min(((a, b) for a in done for b in rest), key=lambda e: (e[0][0] - e[1][0]) ** 2 + (e[0][1] - e[1][1]) ** 2)
        out.append((a, b)); done.append(b); rest.remove(b)
    return out


def sky(theme, cx, cy, radii):
    t = THEMES[theme]
    rings = ''.join(f'<circle cx="{cx}" cy="{cy}" r="{r}"/>' for r in radii)
    return f'<g fill="none" stroke="{t["line"]}" stroke-opacity=".13">{rings}</g>'


def hero(lang, theme, projects, facts, narrow=False):
    """Wide: text left, map right. Narrow (phones): text on top, map below."""
    tr, t, rnd = lang == 'tr', THEMES[theme], random.Random(11)
    cx, cy, today = 720, 215, datetime.now(timezone.utc).date()
    w, h, dx, dy = (560, 696, -440, 220) if narrow else (W, H, 0, 0)
    spokes = ''.join(f'<path d="M{cx} {cy}V{cy - 420}" transform="rotate({a} {cx} {cy})"/>' for a in range(0, 360, 30))
    tick = 2 * 3.14159265 * 262 / 72
    dust = ''.join(f'<circle cx="{rnd.randint(440, 990)}" cy="{rnd.randint(12, 418)}" r="{rnd.choice((.8, 1, 1.4))}"/>' for _ in range(70))
    out = (f'<clipPath id="c"><rect width="{w}" height="{h}" rx="22"/></clipPath><g clip-path="url(#c)"><rect width="{w}" height="{h}" fill="{t["bg"]}"/>'
           + f'<clipPath id="m"><rect x="430" width="{W - 430}" height="{H}"/></clipPath><g transform="translate({dx} {dy})" clip-path="url(#m)">'
           + sky(theme, cx, cy, (88, 175, 262, 349, 436))
           + f'<g stroke="{t["line"]}" stroke-opacity=".09">{spokes}</g>'
           + f'<circle class="ring" cx="{cx}" cy="{cy}" r="262" fill="none" stroke="{t["line"]}" stroke-opacity=".38" stroke-width="7" stroke-dasharray="1.3 {tick - 1.3:.3f}"/>'
           + f'<g fill="{t["line"]}" opacity=".32">{dust}</g>')
    for g, (_, _, en, trn, (x, y)) in GROUPS.items():
        pts = [tuple(p['star']) for p in projects if p['group'] == g and 'star' in p]
        out += f'<g stroke="{t[g]}" stroke-opacity=".6" stroke-width="1.4">' + ''.join(f'<path d="M{a[0]} {a[1]}L{b[0]} {b[1]}"/>' for a, b in links(pts)) + '</g>'
        out += text(x, y, trn if tr else en, 12, t[g], 'bold', 180, t['bg'])
    for n, p in enumerate(p for p in projects if 'star' in p):
        x, y = p['star']
        pushed = facts.get(p.get('repo'), {}).get('pushed')
        age = (today - datetime.fromisoformat(pushed).date()).days if pushed else 30
        out += star(x, y, 13 if age <= 14 else 10 if age <= 60 else 7.5, t[p['group']], f' class="s" style="animation-delay:-{n * 1.7:.1f}s"')
        out += text(label_box(x, y, p['title'], p['_side'])[0], y + 5.5, p['title'], LABEL, t['fg'], halo=t['bg'])
    out += '</g>'

    lines = ('Soyadım Yıldız.', 'Bunlar da benim yıldızlarım.') if tr else ('Yıldız means star in Turkish.', 'These are mine.')
    sub = ('Yapay zekâ, notlar ve günlük', 'işler için açık araçlar.') if tr else ('Open tools for AI, notes', 'and everyday work.')
    legend = 'Büyük yıldız: yeni güncellendi' if tr else 'Bigger star: updated recently'
    if narrow:
        texts = [(32, 88, 'Yiğit Yıldız', 82, t['fg'], 'bold', -28), (34, 138, lines[0], 25, t['fg'], 'bold'), (34, 169, lines[1], 25, t['fg'], 'bold'),
                 (34, 204, ' '.join(sub), 20, t['sub']), (78, 672, legend, 18, t['sub'])]
    else:
        texts = [(40, 118, 'Yiğit', 86, t['fg'], 'bold', -28), (40, 200, 'Yıldız', 86, t['fg'], 'bold', -28),
                 *((43, 250 + 28 * k, s, 22, t['fg'], 'bold') for k, s in enumerate(lines)),
                 *((43, 316 + 24 * k, s, 18, t['sub']) for k, s in enumerate(sub)), (84, 395, legend, 14, t['sub'])]
    for a in texts:
        assert a[0] + width(a[2], a[3], a[5] if len(a) > 5 else 'text') < (w - 24 if narrow else 440), ('hero text too long', a[2])
        out += text(*a)
    ly = 666 if narrow else 390
    out += star(44 if narrow else 50, ly, 5.5, t['sub']) + star(62 if narrow else 68, ly, 9, t['sub']) + '</g>'
    css = ('.s{animation:t 7s ease-in-out infinite}@keyframes t{50%{opacity:.62}}'
           f'.ring{{transform-origin:{cx}px {cy}px;animation:r 600s linear infinite}}@keyframes r{{to{{transform:rotate(360deg)}}}}'
           '@media(prefers-reduced-motion:reduce){.s,.ring{animation:none}}')
    names = ', '.join(p['title'] for p in projects)
    return svg(w, h, ('Yiğit Yıldız. Projelerin yıldız haritası: ' if tr else 'Yiğit Yıldız. Star map of the projects: ') + names, out, css)


def card(p, lang, theme, facts):
    t, f, h = THEMES[theme], facts.get(p.get('repo'), {}), 168
    color = t[p['group']]
    kicker = ' · '.join(x for x in (f.get('language'), 'v' + f['version'].lstrip('v') if f.get('version') else None) if x) or p.get('kicker', '')
    title = min(27, 27 * 300 / width(p['title'], 27, 'bold'))
    size, lines = 16.5, wrap(p['desc'][lang], 432, 16.5)
    if len(lines) > 2:      # a long automatic description; the full text stays in the alt text
        size, lines = 14.5, wrap(p['desc'][lang], 420, 14.5)
        lines = lines[:2] if len(lines) == 2 else [lines[0], lines[1] + '…']
    if p.get('icon'):
        art = (f'<g transform="translate(376 26) scale(1.4)" fill="none" stroke="{color}" stroke-width="2.1" stroke-linecap="round" '
               f'stroke-linejoin="round">{ICONS[p["icon"]]}</g>')
    else:       # no icon yet: a small constellation drawn from the name
        rnd = random.Random(p['title'])
        pts = [(374 + 13 * c + rnd.randint(0, 6), 28 + rnd.randint(0, 46)) for c in range(6)]
        art = (f'<g stroke="{color}" stroke-width="1.8">' + ''.join(f'<path d="M{a[0]} {a[1]}L{b[0]} {b[1]}"/>' for a, b in links(pts)) + '</g>'
               + ''.join(star(x, y, 7, color) for x, y in pts))
    body = (f'<clipPath id="c"><rect width="480" height="{h}" rx="16"/></clipPath><g clip-path="url(#c)"><rect width="480" height="{h}" fill="{t["bg"]}"/>'
            + sky(theme, 410, 51, (84, 128, 172)) + art + star(33, 36, 9, color) + text(50, 41, kicker, 15, color)
            + text(24, 85, p['title'], title, t['fg'], 'bold', -10)
            + ''.join(text(24, 122 + 23 * k, s, size, t['sub']) for k, s in enumerate(lines)) + '</g>')
    return svg(480, h, p['title'], body)


# ---------------------------------------------------------------- README

DIAGRAM = '''```mermaid
flowchart LR
  B["Kadran<br/>{service}"] -->|"{left}"| U["Claude Usage Band"]
  B -->|"{outside}"| P["Claude Pixel Office"]
  B -->|"{live}"| O["Orkestra"]
  O -->|"{routes}"| M["Claude · Codex · Antigravity"]
  T["Türkçe Usta"] -.->|"{any}"| M
  M -.->|"{notes}"| A["Agent Pulse"]
  A -->|"{pulses}"| S["Mindscape"]
```'''

TEXT = {
    'en': dict(
        switch='**English** · [Türkçe](#turkce)',
        about="I'm a final-year physiotherapy student in Istanbul who also builds software. I use Claude, Codex and Gemini side by side, and most of these tools make that easier: see what is left of each limit, send every task to the right model, watch the agents work. Every repository here is free and open source.",
        nav='[Projects](#projects) · [How they fit together](#how-they-fit-together) · [Install](#install) · [iamyigit.com](https://iamyigit.com)',
        projects='## Projects', fit='## How they fit together',
        fit_note='Every project works on its own. Install Kadran as well and the usage band, Pixel Office and Orkestra get live data from it: remaining limits, and agents running in other terminals. In Obsidian, Mindscape draws the events of Agent Pulse by itself.',
        diagram=dict(service='local quota service', left='remaining limits', outside='outside agents', live='live quotas', routes='routes work to',
                     any='works in any agent', notes='read and write notes', pulses='live pulses'),
        install='## Install', cols='| Project | Works with | Install |', see='See the [README]({url})',
        ai='Prefer to let your AI install it?', ai_note='Paste this into Claude Code, Codex or Antigravity and replace the project name:',
        ai_prompt=f'Install {GH}<project> on my computer. Read its README first, and AGENTS.md if it has one. Follow the steps for my system, then run the checks it lists and tell me the result.',
        foot='Each repository states its license. Not affiliated with Anthropic, OpenAI, Google or Obsidian. The map redraws itself: a new repository gets its star within a day.',
        links=f'[Website](https://iamyigit.com) · [All repositories](https://github.com/{USER}?tab=repositories) · [How this page is made]({GH}{USER}/blob/main/tools/render_profile.py)'),
    'tr': dict(
        switch='[English](#english) · **Türkçe**',
        about="İstanbul'da fizyoterapi son sınıf öğrencisiyim, bir yandan da yazılım yapıyorum. Claude, Codex ve Gemini'yi yan yana kullanıyorum; buradaki araçların çoğu bunu kolaylaştırıyor: Hangi limitten ne kaldığını gör, her işi doğru modele gönder, ajanlarını çalışırken izle. Buradaki bütün depolar ücretsiz ve açık kaynak.",
        nav='[Projeler](#projeler) · [Birlikte nasıl çalışır](#birlikte-nasıl-çalışır) · [Kurulum](#kurulum) · [iamyigit.com](https://iamyigit.com)',
        projects='## Projeler', fit='## Birlikte nasıl çalışır',
        fit_note="Her proje tek başına çalışır. Kadran'ı da kurarsan kota bandı, Pixel Office ve Orkestra ondan canlı veri alır: kalan limitler ve başka terminallerde çalışan ajanlar. Obsidian tarafında Mindscape, Agent Pulse'ın olaylarını kendi içinde çizer.",
        diagram=dict(service='yerel kota servisi', left='kalan limitler', outside='dış ajanlar', live='canlı kota', routes='işi dağıtır',
                     any='her ajanda çalışır', notes='notları okur ve yazar', pulses='canlı atımlar'),
        install='## Kurulum', cols='| Proje | Nerede çalışır | Kurulum |', see='[README]({url}) dosyasına bak',
        ai='Kurulumu yapay zekâna mı bırakmak istersin?', ai_note="Bunu Claude Code, Codex ya da Antigravity'ye yapıştır, proje adını değiştir:",
        ai_prompt=f'{GH}<proje> projesini bilgisayarıma kur. Önce README dosyasını, varsa AGENTS.md dosyasını oku. Sistemime uygun adımları izle, sonra belgede yazan kontrolleri çalıştırıp sonucu bana söyle.',
        foot='Her depo kendi lisansını belirtir. Anthropic, OpenAI, Google ya da Obsidian ile bağlantısı yoktur. Harita kendini yeniler: Yeni depo en geç bir gün içinde yıldızını alır.',
        links=f'[Web sitem](https://iamyigit.com) · [Bütün depolar](https://github.com/{USER}?tab=repositories) · [Bu sayfa nasıl yapılıyor]({GH}{USER}/blob/main/tools/render_profile.py)'),
}


def picture(base, alt, w, narrow=False):
    small = ''.join(f'<source media="(max-width: 600px){m}" srcset="{base}-narrow-{v}.svg">'
                    for m, v in ((' and (prefers-color-scheme: dark)', 'dark'), ('', 'light'))) if narrow else ''
    return (f'<picture>{small}<source media="(prefers-color-scheme: dark)" srcset="{base}-dark.svg">'
            f'<img src="{base}-light.svg" width="{w}" alt="{escape(alt)}"></picture>')


def url(p, lang):
    return p.get('url') or GH + p['repo'] + (p.get('tr_link', '') if lang == 'tr' else '')


def readme(lang, projects):
    t = TEXT[lang]
    out = [picture(f'assets/map/{lang}', 'Yiğit Yıldız', W, narrow=True), t['switch'], t['about'], t['nav'], t['projects']]
    for g, names in GROUPS.items():
        cards = '\n'.join(f'<a href="{url(p, lang)}">{picture("assets/cards/" + p["key"] + "-" + lang, p["title"] + ": " + p["desc"][lang], 415)}</a>'
                          for p in projects if p['group'] == g)
        out += ['### ' + names[lang == 'tr'], f'<p>\n{cards}\n</p>']
    out += [t['fit'], t['fit_note'], DIAGRAM.format(**t['diagram']), t['install']]
    rows = [f"| **{p['title']}** | {p.get('works', {}).get(lang, '')} | {p['install'][lang] if 'install' in p else t['see'].format(url=url(p, lang))} |"
            for p in projects if p.get('repo')]
    out += [t['cols'] + '\n|---|---|---|\n' + '\n'.join(rows),
            f"<details>\n<summary><strong>{t['ai']}</strong></summary>\n\n{t['ai_note']}\n\n```text\n{t['ai_prompt']}\n```\n\n</details>",
            '---', t['foot'], t['links']]
    return '\n\n'.join(out)


def main():
    projects = json.loads((ROOT / 'tools/projects.json').read_text('utf-8'))
    facts = sync(projects) if '--sync' in sys.argv else json.loads((ROOT / 'tools/repos.json').read_text('utf-8'))
    place(projects)
    dump('tools/projects.json', [{k: v for k, v in p.items() if k != '_side'} for p in projects])
    shown = [p for p in projects if p.get('url') or p['repo'] in facts]      # a deleted or private repository leaves the page
    for p in shown:
        p['key'] = p.get('repo') or p['icon']
        for lang in TEXT:
            for theme in THEMES:
                put(f"assets/cards/{p['key']}-{lang}-{theme}.svg", card(p, lang, theme, facts))
    for lang in TEXT:
        for theme in THEMES:
            put(f'assets/map/{lang}-{theme}.svg', hero(lang, theme, shown, facts))
            put(f'assets/map/{lang}-narrow-{theme}.svg', hero(lang, theme, shown, facts, narrow=True))
    put('README.md', '<a id="english"></a>\n\n' + readme('en', shown) + '\n\n---\n\n<a id="turkce"></a>\n\n' + readme('tr', shown))

    used = set(re.findall(r'assets/[\w/.-]+', (ROOT / 'README.md').read_text('utf-8')))
    have = {p.relative_to(ROOT).as_posix(): p for d in ('map', 'cards') for p in (ROOT / 'assets' / d).glob('*.svg')}
    for name, p in have.items():
        ElementTree.fromstring(p.read_bytes())
        if name not in used:
            p.unlink()
    assert used <= set(have), used - set(have)
    todo = [p['title'] for p in shown if p.get('auto')]
    print(f'{len(shown)} projects, {len(used)} images.' + (f' Waiting for curated text: {", ".join(todo)}' if todo else ''))
    return 1 if todo and '--check' in sys.argv else 0


if __name__ == '__main__':
    sys.exit(main())
