"""Render the GitHub profile: one bilingual README.md (English, then Turkish) and its SVG cover, map, cards and local preview.

Standard library only.
    python tools/render_profile.py          # render from tools/projects.json + tools/repos.json, no network
    python tools/render_profile.py --sync   # first read the public repositories from GitHub: new ones get a star and a card
    python tools/render_profile.py --check  # exit 1 if a curated text is still missing (entries marked "auto")

A new repository appears by itself with its GitHub description ("English | Türkçe" fills both languages). To curate it,
edit its entry in tools/projects.json and remove "auto". Layout follows group and list order;
legacy "star" coordinates are no longer needed. The cover embeds the text-free tools/eclipse.jpg.
"""
import json
import os
import random
import re
import sys
import urllib.error
import urllib.request
from base64 import b64encode
from datetime import datetime, timezone
from html import escape
from pathlib import Path
from xml.etree import ElementTree

ROOT = Path(__file__).resolve().parents[1]
USER = 'yigityildiz0'
GH = f'https://github.com/{USER}/'
API = 'https://api.github.com/'
FONT = json.loads((ROOT / 'tools/font/rubik.json').read_text('utf-8'))
PHOTO = b64encode((ROOT / 'tools/eclipse.jpg').read_bytes()).decode('ascii')
W = 1080

THEMES = {
    'dark': dict(bg='#15110F', surface='#1D1815', raised='#2C231E', fg='#F6EFE4', sub='#E6DDD0',
                 muted='#BCB1A6', ai='#FF6A2B', notes='#38C6B4', other='#B9A4FF'),
    'light': dict(bg='#F6EFE4', surface='#FFFFFF', raised='#EDE4D8', fg='#15110F', sub='#443A33',
                  muted='#6B625A', ai='#C04400', notes='#007B6F', other='#6848AB'),
}
ACCENTS = {group: THEMES['dark'][group] for group in ('ai', 'notes', 'other')}
# Card section headings and short constellation names, English first.
GROUPS = {
    'ai': ('Work with several AI models', 'Birden çok yapay zekâ modeliyle çalış', 'AI AGENTS', 'YAPAY ZEKÂ'),
    'notes': ('See inside your Obsidian vault', 'Obsidian kasanın içini gör', 'OBSIDIAN', 'OBSIDIAN'),
    'other': ('Language, looks and web', 'Dil, görünüm ve web', 'EVERYDAY', 'GÜNLÜK'),
}
GUESS = (('notes', {'obsidian', 'obsidian-plugin', 'pkm', 'second-brain'}),
         ('ai', {'claude-code', 'codex', 'ai-agents', 'llm', 'mcp', 'agent-skills', 'gemini', 'ai-tools'}))


def put(path, text):
    p = ROOT / path
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text.rstrip() + '\n', encoding='utf-8', newline='\n')


# Glyphs are Rubik 2.300 outlines in 1000 units/em, with Latin kerning.
# Reuse each path within its SVG. No network fonts or machine-specific metrics.
def width(s, size, face='text', track=0):
    glyphs, kern = FONT[face]['glyphs'], FONT[face]['kern']
    units = sum(glyphs.get(c, glyphs['?'])[0] + kern.get(s[i:i+2], 0) + track for i, c in enumerate(s))
    return units * size / 1000


def text(x, y, s, size, fill, face='text', track=0):
    glyphs, kern = FONT[face]['glyphs'], FONT[face]['kern']
    if any(c not in glyphs for c in s):
        # Keep scripts outside the Latin subset readable in automatic descriptions.
        return (f'<text x="{x:g}" y="{y:g}" fill="{fill}" font-family="Rubik,sans-serif" '
                f'font-size="{size}" font-weight="{700 if face == "bold" else 400}" '
                f'textLength="{width(s, size, face):g}" lengthAdjust="spacingAndGlyphs">{escape(s)}</text>')
    k = size / 1000
    line = []
    pen = 0
    for i, c in enumerate(s):
        advance, path = glyphs[c]
        if path:
            line.append(f'<use x="{pen}" xlink:href="#{face}{ord(c)}"/>')
        pen += advance + kern.get(s[i:i+2], 0) + track
    return f'<g transform="translate({x:g} {y:g}) scale({k:g} {-k:g})" fill="{fill}">{"".join(line)}</g>'


def fit(s, limit, size, face='text'):
    """Ellipsize on a measured glyph boundary, keeping the full string in the alt text."""
    if width(s, size, face) <= limit:
        return s
    s = s[:int(limit / size * 6)]
    while s and width(s.rstrip() + '…', size, face) > limit:
        s = s[:-1]
    return s.rstrip() + '…'


def wrap(s, limit, size, count=3):
    lines, line = [], ''
    for word in s.split():
        candidate = f'{line} {word}'.strip()
        if width(candidate, size) > limit:
            if len(lines) == count - 1 or not line:
                return lines + [fit(candidate, limit, size)]
            lines.append(line)
            line = fit(word, limit, size)
        else:
            line = candidate
    return lines + [line]


def svg(w, h, title, body):
    ids = sorted(set(re.findall(r'xlink:href="#(text|bold)(\d+)"', body)))
    defs = ''.join(f'<path id="{face}{n}" d="{FONT[face]["glyphs"][chr(int(n))][1]}"/>' for face, n in ids)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" '
            f'width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-labelledby="t">'
            f'<title id="t">{escape(title)}</title><defs>{defs}'
            f'<clipPath id="frame"><rect width="{w}" height="{h}" rx="30"/></clipPath></defs>'
            f'<g clip-path="url(#frame)">{body}</g></svg>')


def star(x, y, r, color):
    return (f'<path transform="translate({x:g} {y:g}) scale({r/16:g})" fill="{color}" '
            'd="M0-16C2-4 4-2 16 0 4 2 2 4 0 16-2 4-4 2-16 0-4-2-2-4 0-16Z"/>')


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
    live, page = [], 1
    while True:
        batch = api(f'users/{USER}/repos?per_page=100&page={page}')
        if batch is None:
            raise SystemExit('Could not read the repository list; nothing changed.')
        live.extend(r for r in batch if not r['private'] and not r['fork'] and not r['archived'] and r['name'] != USER)
        if len(batch) < 100:
            break
        page += 1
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
        new = {'repo': r['name'], 'title': ' '.join(w[:1].upper() + w[1:] for w in r['name'].split('-')).strip() or r['name'],
               'group': next((g for g, tags in GUESS if tags & set(r['topics'])), 'other'),
               'desc': {'en': en.strip(), 'tr': (tr or en).strip()}, 'auto': True}
        p.update(new) if p else projects.append(new)
        print('new' if not p else 'refreshed', r['name'])
    dump('tools/repos.json', facts)
    return facts


# ---------------------------------------------------------------- cover

TAGLINE = {
    'en': ('Yıldız means star in Turkish.', 'These are mine.'),
    'tr': ('Soyadım Yıldız.', 'Bunlar da benim yıldızlarım.'),
}


def cover(lang, theme, narrow=False):
    """One text-free panorama. Crop around the eclipse on a phone."""
    t = THEMES[theme]
    w, h = (500, 474) if narrow else (W, 360)
    x, y, size = (28, 338, 62) if narrow else (52, 184, 82)
    photo_x, photo_w = (-400, 900) if narrow else (0, W)
    out = (f'<rect width="{w}" height="{h}" fill="{t["bg"]}"/>'
           f'<image x="{photo_x}" width="{photo_w}" height="{photo_w//3}" xlink:href="data:image/jpeg;base64,{PHOTO}"/>')
    if theme == 'light':
        # A circular edge echoes the silhouette of the eclipse.
        edge = ('M0 241Q250 320 500 241V474H0Z' if narrow
                else 'M0 0H560Q443 180 560 360H0Z')
        out += f'<path d="{edge}" fill="{t["bg"]}"/>'
    elif narrow:
        out += ('<linearGradient id="fade" x2="0" y2="1">'
                '<stop offset="68%" stop-color="#15110F" stop-opacity="0"/>'
                '<stop offset="98%" stop-color="#15110F"/></linearGradient>'
                '<rect width="500" height="300" fill="url(#fade)"/>')
    # The small-size Sade Pusula mark uses the wider Y cutout.
    mark = THEMES['dark']['fg'] if narrow else t['fg']
    out += (f'<g transform="translate({x-2} {24 if narrow else 37}) scale(.044)">'
            '<path d="M500,40 L600,350 L500,470 L400,350Z" fill="#FF6A2B"/>'
            '<path d="M500,760 L548,566 L752,288 L692,408 L960,500 L676,580 L740,740 L574,680 '
            f'L500,960 L426,680 L260,740 L324,580 L40,500 L308,408 L248,288 L452,566Z" fill="{mark}"/></g>')
    a, b = TAGLINE[lang]
    out += text(x-2, y, 'Yiğit Yıldız', size, t['fg'], 'bold', -25)
    out += text(x, y + (55 if narrow else 65), a, 25, t['sub'])
    out += text(x, y + (89 if narrow else 101), b, 26, t['ai'], 'bold')
    return svg(w, h, f'Yiğit Yıldız. {a} {b}', out)


# ---------------------------------------------------------------- star map

def constellation(group, items, left, top, span, height, t, facts, today, narrow):
    """One lane per group. Each project owns a row, so adding a star never displaces a label."""
    color = t[group]
    size = 23 if narrow else 20
    # (position within lane, label on left). Links pass through the gaps between rows.
    patterns = {
        'ai': [(0.31, False), (0.06, False), (0.25, False), (0.84, True)],
        'notes': [(0.10, False), (0.85, True)],
        'other': [(0.23, False), (0.78, True), (0.39, False)],
    }
    points, labels = [], []
    for i, p in enumerate(items):
        fraction, before = patterns[group][i % len(patterns[group])]
        gap = 24
        name = fit(p['title'], span - gap - 20, size)
        length = width(name, size)
        x = left + round(span * fraction)
        x = max(x, left + length + gap) if before else min(x, left + span - gap - length)
        y = top + (height / 2 if len(items) == 1 else i * height / (len(items) - 1))
        points.append((x, y))
        pushed = facts.get(p.get('repo'), {}).get('pushed')
        age = (today - datetime.fromisoformat(pushed).date()).days if pushed else 30
        r = 18 if age <= 14 else 12 if age <= 60 else 8
        labels.append(f'<circle cx="{x:g}" cy="{y:g}" r="{r*1.6:g}" fill="url(#{group})"/>'
                      + star(x, y, r, color)
                      + text(x - gap - length if before else x + gap, y + size * .34, name, size, t['fg']))
    links = []
    for (x1, y1), (x2, y2) in zip(points, points[1:]):
        # Keep the diagonal away from the type even when two stars are far apart.
        dx, dy = x2-x1, y2-y1
        if abs(dx) > dy * 1.25:
            reach = min(dy*.46, 34)
            links.append(f'M{x1:g} {y1:g}C{x1:g} {y1+reach:g} {x2:g} {y2-reach:g} {x2:g} {y2:g}')
        else:
            links.append(f'M{x1:g} {y1:g}L{x2:g} {y2:g}')
    edges = ''.join(links)
    return (f'<path d="{edges}" fill="none" stroke="{color}" stroke-width="2" opacity=".55"/>'
            + ''.join(labels))


def star_map(lang, theme, projects, facts, narrow=False):
    tr, t = lang == 'tr', THEMES[theme]
    today = datetime.now(timezone.utc).date()
    title = 'Proje haritası' if tr else 'Project map'
    legend = 'Büyük yıldız · Son 14 günde güncellendi' if tr else 'Large star · Updated in the past 14 days'
    groups = {g: [p for p in projects if p['group'] == g] for g in GROUPS}
    groups = {g: items for g, items in groups.items() if items}
    rows = max(4, max(map(len, groups.values()), default=0))
    w = 500 if narrow else W
    step = 66 if narrow else 56
    h = 128 + sum(68 + step * len(items) for items in groups.values()) if narrow else 220 + step * (rows-1)
    rnd = random.Random(11)
    sky = ''.join(f'<circle cx="{rnd.randrange(w)}" cy="{rnd.randrange(82,h)}" r="{rnd.choice((.6,1,1.4))}"/>'
                  for _ in range(w*h//2500))
    out = (f'<rect width="{w}" height="{h}" fill="{t["bg"]}"/>'
           f'<g fill="{t["fg"]}" opacity=".18">{sky}</g>'
           + text(30 if narrow else 42, 54, title, 32, t['fg'], 'bold', -15))
    lx, ly = (39, 91) if narrow else (w - 100 - width(legend, 17), 44)
    out += star(lx, ly, 8, t['muted']) + star(lx+23, ly, 14, t['muted'])
    out += text(lx+46, ly+6, legend, 19 if narrow else 17, t['muted'])

    top = 154 if narrow else 119
    for j, (group, items) in enumerate(groups.items()):
        left, span = (34, 430) if narrow else [(44, 354), (435, 265), (747, 290)][j]
        color = t[group]
        heading = GROUPS[group][2 + tr]
        out += (f'<radialGradient id="{group}"><stop stop-color="{color}" stop-opacity=".48"/>'
                f'<stop offset="1" stop-color="{color}" stop-opacity="0"/></radialGradient>'
                f'<ellipse cx="{left+span//2}" cy="{top+100}" rx="{span*.78:g}" ry="220" '
                f'fill="url(#{group})" opacity=".15"/>')
        out += text(left, top, heading, 18 if narrow else 16, color, 'bold', 105)
        height = ((len(items) if narrow else rows) - 1) * step
        inset = 0 if narrow or len(items) >= rows else (rows-len(items))*16
        out += constellation(group, items, left, top+53+inset, span, height-2*inset, t, facts, today, narrow)
        if narrow:
            top += 68 + step * len(items)
    return svg(w, h, title + ' · ' + ', '.join(p['title'] for p in projects), out)


# ---------------------------------------------------------------- project cards

def emblem(p, theme):
    """Two-tone silhouettes on a recessed tile, with a repository motif for new entries."""
    t, accent = THEMES[theme], ACCENTS[p['group']]
    ink = t['fg']
    # Coordinates in a 48 by 48 square. The first layer is the group color.
    shapes = {
        'orchestra': ('M24 4 36 16 24 28 12 16Z M5 31h10v10H5z M33 31h10v10H33z',
                      'M24 29 31 36 24 43 17 36Z M8 28v-8h4v8z M36 28v-8h4v8z'),
        'band': ('M9 6H39A5 5 0 0 1 39 16H9A5 5 0 0 1 9 6 M9 20H28A5 5 0 0 1 28 30H9A5 5 0 0 1 9 20',
                 'M9 34H18A5 5 0 0 1 18 44H9A5 5 0 0 1 9 34 M40 19a6 6 0 1 0 .01 0'),
        'office': ('M10 6h28v22H10z M15 11v12h18V11Z M18 14h4v4h-4z M26 14h4v4h-4z',
                   'M4 31h40v5h-5v7h-5v-7H14v7H9v-7H4z'),
        'bridge': ('M3 30V24Q24-3 45 24v6Q24 5 3 30 M9 24h5v12H9z M34 24h5v12h-5z',
                   'M3 34H45V39H3Z M17 32a7 7 0 0 1 14 0Z'),
        'brain': ('M22 3Q10 3 10 14Q0 20 7 30Q6 41 22 44V29L13 23 16 19 22 23Z',
                  'M26 3Q38 3 38 14Q48 20 41 30Q42 41 26 44V29L35 23 32 19 26 23Z'),
        'pulse': ('M2 23h10l6-17 10 29 5-12h13v5H36L28 46 18 19 15 28H2Z',
                  'M37 4a6 6 0 1 0 .01 0'),
        'language': ('M3 39 16 8H23L35 39H28L25 31H13L10 39Z M15 26H23L19 16Z',
                     'M32 6H44V12L38 21H33L37 12H32Z'),
        'web': ('M4 14Q4 7 11 7H37Q44 7 44 14V17H4Z M10 10v4h4v-4Z M18 10v4h4v-4Z',
                'M4 21h17v20H11Q4 41 4 34Z M25 21h19v8H25Z M25 33h19q0 8-7 8H25Z'),
    }
    name = p.get('icon')
    if name == 'orbit':
        paths = (f'<circle cx="24" cy="24" r="12" fill="{accent}"/>'
                 f'<ellipse cx="24" cy="24" rx="23" ry="8" transform="rotate(-32 24 24)" '
                 f'fill="none" stroke="{ink}" stroke-width="3"/>' + star(11, 8, 7, ink))
    elif name in shapes:
        a, b = shapes[name]
        paths = f'<path fill="{accent}" fill-rule="evenodd" d="{a}"/><path fill="{ink}" d="{b}"/>'
    else:
        paths = (f'<path fill="{ink}" d="M2 24 14 12 18 16 10 24 18 32 14 36Z M46 24 34 12 30 16 38 24 30 32 34 36Z"/>'
                 + star(24, 24, 11, accent))
    return (f'<rect x="24" y="24" width="68" height="68" rx="21" fill="{t["raised"]}"/>'
            f'<g transform="translate(34 34)">{paths}</g>')


def card(p, lang, theme, facts):
    t, f = THEMES[theme], facts.get(p.get('repo'), {})
    color = t[p['group']]
    kicker = ' · '.join(x for x in (f.get('language'), 'v' + f['version'].lstrip('v') if f.get('version') else None) if x)
    kicker = kicker or p.get('kicker') or ('Depo' if lang == 'tr' else 'Repository')
    size = max(22, min(28, 300 / max(.01, width(p['title'], 1, 'bold'))))
    name = fit(p['title'], 300, size, 'bold')
    lines = wrap(p['desc'][lang], 426, 18.5)
    body = (f'<rect width="480" height="198" fill="{t["surface"]}"/>'
            f'<radialGradient id="shade"><stop stop-color="{ACCENTS[p["group"]]}" stop-opacity=".09"/>'
            f'<stop offset="1" stop-color="{ACCENTS[p["group"]]}" stop-opacity="0"/></radialGradient>'
            '<ellipse cx="36" cy="0" rx="252" ry="149" fill="url(#shade)"/>'
            + emblem(p, theme)
            + text(110, 55, name, size, t['fg'], 'bold', -12)
            + text(111, 81, fit(kicker, 305, 16), 16, color)
            + f'<path d="M434 48l16-16m-14 0h14v14" stroke="{t["muted"]}" stroke-width="3.3" '
              'stroke-linecap="round" stroke-linejoin="round" fill="none"/>'
            + ''.join(text(26, 123 + 25*i, s, 18.5, t['sub']) for i, s in enumerate(lines)))
    return svg(480, 198, p['title'] + ' · ' + p['desc'][lang], body)


# ---------------------------------------------------------------- README

DIAGRAM = '''```mermaid
flowchart LR
  O["Orkestra"] -->|"{routes}"| M["Claude · Codex · Antigravity"]
  T["Türkçe Usta"] -.->|"{any}"| M
  M -.->|"{notes}"| A["Agent Pulse"]
  A -->|"{pulses}"| S["Mindscape"]
  classDef yz fill:#FF6A2B,stroke:#FF6A2B,color:#1B120E
  classDef obs fill:#38C6B4,stroke:#38C6B4,color:#0E1B19
  classDef gun fill:#B9A4FF,stroke:#B9A4FF,color:#161226
  class O,M yz
  class A,S obs
  class T gun
```'''

TEXT = {
    'en': dict(
        switch='**English** · [Türkçe](#turkce)',
        about="I'm a final-year physiotherapy student in Istanbul who also builds software. I use Claude, Codex and Gemini side by side, and most of these tools make that easier: see what is left of each limit, send every task to the right model, watch the agents work. Every repository here is free and open source.",
        nav='[Projects](#projects) · [How they fit together](#how-they-fit-together) · [Install](#install) · [iamyigit.com](https://iamyigit.com)',
        projects='## Projects', fit='## How they fit together',
        fit_note='Every project works on its own. In Obsidian, Mindscape draws the events of Agent Pulse by itself.',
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
        fit_note="Her proje tek başına çalışır. Obsidian tarafında Mindscape, Agent Pulse'ın olaylarını kendi içinde çizer.",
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
                    for m, v in ((' and (prefers-color-scheme: light)', 'light'), ('', 'dark'))) if narrow else ''
    return (f'<picture>{small}<source media="(prefers-color-scheme: light)" srcset="{base}-light.svg">'
            f'<img src="{base}-dark.svg" width="{w}" alt="{escape(alt)}"></picture>')


def url(p, lang):
    return p.get('url') or GH + p['repo'] + (p.get('tr_link', '') if lang == 'tr' else '')


def readme(lang, projects):
    t = TEXT[lang]
    titles = ', '.join(p['title'] for p in projects)
    out = [picture(f'assets/cover/{lang}', 'Yiğit Yıldız. ' + ' '.join(TAGLINE[lang]), W, narrow=True),
           t['switch'], t['about'], t['nav'],
           picture(f'assets/map/{lang}', ('Proje haritası' if lang == 'tr' else 'Project map') + ' · ' + titles, W, narrow=True),
           t['projects']]
    for g, names in GROUPS.items():
        cards = '\n'.join(f'<a href="{url(p, lang)}">{picture("assets/cards/" + p["key"] + "-" + lang, p["title"] + ": " + p["desc"][lang], 415)}</a>'
                          for p in projects if p['group'] == g)
        if cards:
            out += ['### ' + names[lang == 'tr'], f'<p>\n{cards}\n</p>']
    out += [t['fit'], t['fit_note'], DIAGRAM.format(**t['diagram']), t['install']]
    rows = [f"| **{p['title']}** | {p.get('works', {}).get(lang, '')} | {p['install'][lang] if 'install' in p else t['see'].format(url=url(p, lang))} |"
            for p in projects if p.get('repo')]
    out += [t['cols'] + '\n|---|---|---|\n' + '\n'.join(rows),
            f"<details>\n<summary><strong>{t['ai']}</strong></summary>\n\n{t['ai_note']}\n\n```text\n{t['ai_prompt']}\n```\n\n</details>",
            '---', t['foot'], t['links']]
    return '\n\n'.join(out)


def preview(projects):
    """A file:// preview with the same project order and break point as the README."""
    def panel(folder, label):
        return (f'<picture><source media="(max-width:600px)" srcset="assets/{folder}/tr-narrow-dark.svg">'
                f'<img src="assets/{folder}/tr-dark.svg" alt="{label}"></picture>')

    page = ['''<!doctype html>
<html lang="tr"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Yiğit Yıldız · Projeler</title>
<style>
body{margin:0 auto;padding:clamp(12px,3vw,36px);max-width:960px;background:#0d1117;color:#f6efe4;font:18px Rubik,Arial,sans-serif}
img,picture{display:block;width:100%}picture+picture{margin-top:16px}
h2{margin:32px 0 14px;font-size:1.2em}section{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:14px}
@media(max-width:700px){section{grid-template-columns:minmax(0,1fr)}h2{font-size:1em}}
</style><main>''', panel('cover', 'Yiğit Yıldız'), panel('map', 'Proje haritası')]
    for g, names in GROUPS.items():
        cards = [f'<a href="{escape(url(p, "tr"))}"><img src="assets/cards/{p["key"]}-tr-dark.svg" '
                 f'alt="{escape(p["title"])}"></a>' for p in projects if p['group'] == g]
        if cards:
            page.extend([f'<h2>{names[1]}</h2><section>', *cards, '</section>'])
    return '\n'.join(page + ['</main></html>'])


def main():
    projects = json.loads((ROOT / 'tools/projects.json').read_text('utf-8'))
    facts = sync(projects) if '--sync' in sys.argv else json.loads((ROOT / 'tools/repos.json').read_text('utf-8'))
    if '--sync' in sys.argv:
        dump('tools/projects.json', projects)
    shown = [p for p in projects if p.get('url') or p['repo'] in facts]      # a deleted or private repository leaves the page
    repos = {name.casefold() for name in facts}
    for p in shown:
        p['key'] = p.get('repo') or p['icon']
        while p.get('url') and p['key'].casefold() in repos:
            p['key'] = 'site-' + p['key']
        for lang in TEXT:
            for theme in THEMES:
                put(f"assets/cards/{p['key']}-{lang}-{theme}.svg", card(p, lang, theme, facts))
    for lang in TEXT:
        for theme in THEMES:
            for narrow in (False, True):
                key = lang + ('-narrow' if narrow else '') + '-' + theme
                put(f'assets/cover/{key}.svg', cover(lang, theme, narrow))
                put(f'assets/map/{key}.svg', star_map(lang, theme, shown, facts, narrow))
    put('onizleme.html', preview(shown))
    put('README.md', '<a id="english"></a>\n\n' + readme('en', shown) + '\n\n---\n\n<a id="turkce"></a>\n\n' + readme('tr', shown))

    used = set(re.findall(r'(?:src|srcset)="(assets/[\w/.-]+\.svg)"', (ROOT / 'README.md').read_text('utf-8')))
    have = {p.relative_to(ROOT).as_posix(): p for d in ('cover', 'map', 'cards') for p in (ROOT / 'assets' / d).glob('*.svg')}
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
