#!/usr/bin/env python3
"""Writes the boards for the ticket "Fonts for every language" (#654) into a canvas folder.

    python3 build.py <root>    # <root>/project/canvas.json must exist (read from the canvas)

Throwaway: a prototype for the map "Wayfinder: draw the screens for the thin loop and plan-making".
"""
import json, os, sys

ROOT = sys.argv[1]
P = os.path.join(ROOT, 'project')

# Facts measured from the Google Fonts repo files (fontcheck.py, subset.py): one static weight,
# subset to Latin, Latin Extended and Vietnamese (U+0000-024F, U+0300-036F, U+1E00-1EFF, punctuation, currency).
FACES = [
    dict(k='zen', name='Zen Kaku Gothic New', g='Zen+Kaku+Gothic+New:wght@400;500;700', css="'Zen Kaku Gothic New'",
         who='Today’s body face. Japanese-designed (Yoshimichi Ohira).',
         vi='No: 34 of 135 Vietnamese letters', other='Cyrillic, Japanese', size='32 KB (TTF) per weight, but missing glyphs',
         note='Look at the Vietnamese lines: ư, ơ, đ and the stacked marks come from another face.'),
    dict(k='bvp', name='Be Vietnam Pro', g='Be+Vietnam+Pro:wght@400;500;600;700', css="'Be Vietnam Pro'",
         who='Vietnamese-designed (Be Vietnam, Lâm Bảo and team). The plan-bar prototype’s face, and the stopgap on today’s -vi boards.',
         vi='Yes: all 135, drawn for it', other='Latin only: no Cyrillic or Greek', size='124 KB (TTF) per weight; 37 KB as woff2',
         note='Its a is one-storey (ɑ) by default; the two-storey a is stylistic set ss01.', muted=True),
    dict(k='mplus', name='M PLUS 2', g='M+PLUS+2:wght@400;500;600;700', css="'M PLUS 2'",
         who='Japanese-designed (Coji Morishita, M+ FONTS): the nearest kin to Zen Kaku Gothic New that has Vietnamese.',
         vi='Yes: all 135', other='Japanese; no Cyrillic or Greek', size='88 KB (TTF) per weight; 27 KB as woff2'),
    dict(k='inter', name='Inter', g='Inter:wght@400;500;600;700', css="'Inter'",
         who='Swedish-designed (Rasmus Andersson), made for screens. The most common UI face there is.',
         vi='Yes: all 135', other='Cyrillic, Greek', size='180 KB (TTF) per weight; 61 KB as woff2'),
    dict(k='noto', name='Noto Sans', g='Noto+Sans:wght@400;500;600;700', css="'Noto Sans'",
         who='Google’s Noto: the same family Android falls back to for every other script.',
         vi='Yes: all 135', other='Cyrillic, Greek, Devanagari', size='149 KB (TTF) per weight; 61 KB as woff2'),
]
CANDIDATES = [f for f in FACES if f['k'] != 'zen']

HEAD = '''<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<title>{title}</title>
<script src="./support.js"></script>
<link rel="stylesheet" href="ds/issho/tokens.css">
<link rel="stylesheet" href="ds/issho/components/bundle.css">
</head>
<body>
<x-dc>
'''
TAIL = '''</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"theme": {{"editor": "enum", "options": ["light", "dark"], "default": "{theme}"}}, "$preview": {{"width": {w}, "height": {h}}}}}'>
class Component extends DCLogic {{
  renderVals() {{ return {{ theme: this.props.theme ?? '{theme}' }}; }}
}}
</script>
</body>
</html>
'''
COMMON = '''body{margin:0}
a{color:var(--link)}
a:focus-visible,button:focus-visible{outline:2px solid var(--focus);outline-offset:2px}
.d{font-family:var(--font-display);font-weight:400;margin:0}
.k{font:700 12px/16px var(--font-sans);letter-spacing:.08em;text-transform:uppercase;color:var(--text-muted);margin:0}
p,ul,ol,h1,h2,h3{margin:0}
.is-button{box-sizing:border-box}
'''

boards = {}  # file -> (title, w, h)


def write(name, html):
    open(os.path.join(P, name), 'w').write(html)


def gfonts(faces):
    fam = '&amp;'.join('family=' + f['g'] for f in faces)
    return '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?%s&amp;display=swap">\n' % fam


def face_css(faces):
    # Each class swaps the body face for its subtree. `[lang]` beats the boards' own
    # `[lang="vi"]{--font-sans:...}` stopgap on their root.
    return ''.join('.f-%s,.f-%s [lang]{--font-sans:%s,system-ui,sans-serif !important}\n' % (f['k'], f['k'], f['css'])
                   for f in faces)


# ---------- The specimen: every face on the same lines ----------
EN = 'Meet at the shopfront of Chè Liên, 189 Hoàng Diệu. Bánh xèo and nem lụi rolled at the table, then over the bridge to Cẩm Nam.'
VI = 'Gặp nhau trước cửa Chè Liên, 189 Hoàng Diệu. Mỗi người tự nặn một chiếc cốc trên bàn xoay; xưởng nung và bạn đến lấy sau.'
VI_SMALL = 'Đường Lê Hồng Phong · Phố cổ Hội An · Bờ biển Mỹ Khê · tối đa 350.000₫'
VI_TINY = 'Bạn sẽ nhận tin trước thứ Tư, 3 tháng 12 · Đã tổ chức 14 lần · 9/10 sẽ giới thiệu bạn bè'
MARKS = 'Ư Ơ Đ ư ơ đ ễ ỗ ế ự ở ữ ập ẫn ể ẳ'


def face_row(f):
    tag = '<span class="smallBold" style="color:var(--gold-text)">Today</span>' if f['k'] == 'zen' else ''
    note = ('<p class="small" style="color:%s">%s</p>' % ('var(--text-muted)' if f.get('muted') else 'var(--red-text)', f['note'])) if f.get('note') else ''
    return f'''
  <section class="f-{f['k']}" style="display:grid;grid-template-columns:300px 1fr;gap:40px;padding:24px 0;border-top:1px solid var(--line);font-family:var(--font-sans)">
    <div style="display:flex;flex-direction:column;gap:8px">
      <div style="display:flex;gap:10px;align-items:baseline"><h2 style="font:700 24px/32px var(--font-sans)">{f['name']}</h2>{tag}</div>
      <p class="small" style="color:var(--text-muted)">{f['who']}</p>
      <dl style="margin:0;display:grid;grid-template-columns:84px 1fr;gap:4px 8px;font:500 13px/18px var(--font-sans)">
        <dt style="color:var(--text-muted)">Vietnamese</dt><dd style="margin:0">{f['vi']}</dd>
        <dt style="color:var(--text-muted)">Also</dt><dd style="margin:0">{f['other']}</dd>
        <dt style="color:var(--text-muted)">Size</dt><dd style="margin:0">{f['size']}</dd>
        <dt style="color:var(--text-muted)">Licence</dt><dd style="margin:0">SIL Open Font License 1.1</dd>
      </dl>
      {note}
    </div>
    <div style="display:flex;flex-direction:column;gap:10px;min-width:0">
      <p class="default">{EN}</p>
      <p class="default" lang="vi">{VI}</p>
      <p class="smallBold" lang="vi">{VI_SMALL}</p>
      <p class="secondary" lang="vi" style="color:var(--text-muted)">{VI_TINY}</p>
      <div style="display:flex;gap:16px;align-items:center">
        <p lang="vi" style="font:500 28px/36px var(--font-sans);flex:1">{MARKS}</p>
        <button type="button" class="is-button" lang="vi" style="width:260px">Đăng ký với giờ của bạn</button>
      </div>
    </div>
  </section>'''


SPEC_H = 2200
spec = HEAD.format(lang='en', title='Fonts for every language') + '<helmet>\n' + gfonts(FACES) + '<style>\n' + COMMON + face_css(FACES) + '''</style>
</helmet>
<div data-theme="{{theme}}" style="width:1280px;height:%dpx;box-sizing:border-box;padding:56px 72px;background:var(--ground);color:var(--text);font-family:var(--font-sans);display:flex;flex-direction:column;gap:24px;overflow:hidden">
  <header style="display:flex;flex-direction:column;gap:12px;max-width:900px">
    <p class="k">Fonts for every language</p>
    <h1 class="d" style="font-size:44px;line-height:56px">One body face for English and Vietnamese</h1>
    <p style="font:500 17px/26px var(--font-sans)">English plans name Vietnamese places (Bánh xèo, Cẩm Nam), so even the English app needs every Vietnamese letter. Each row below sets the same lines in one candidate, under the same display face. Sizes are one weight, subset to Latin and Vietnamese; the app bundles three weights (500, 600, 700).</p>
  </header>
  <section style="display:grid;grid-template-columns:300px 1fr;gap:40px;padding:24px 0;border-top:1px solid var(--line)">
    <div style="display:flex;flex-direction:column;gap:8px">
      <h2 class="d" style="font-size:24px;line-height:32px">Dela Gothic One</h2>
      <p class="small" style="color:var(--text-muted)">The display face, kept from v1, and the logo’s wordmark (drawn as outlines, so the logo needs no font).</p>
      <dl style="margin:0;display:grid;grid-template-columns:84px 1fr;gap:4px 8px;font:500 13px/18px var(--font-sans)">
        <dt style="color:var(--text-muted)">Vietnamese</dt><dd style="margin:0">134 of 135: every letter, not ₫</dd>
        <dt style="color:var(--text-muted)">Size</dt><dd style="margin:0">61 KB (TTF) subset; 2.4 MB with its Japanese</dd>
        <dt style="color:var(--text-muted)">Licence</dt><dd style="margin:0">SIL Open Font License 1.1</dd>
      </dl>
    </div>
    <div style="display:flex;flex-direction:column;gap:12px" lang="vi">
      <p class="d" style="font-size:34px;line-height:44px">Bánh xèo, rồi tự nặn một chiếc cốc trên bàn xoay</p>
      <p class="d" style="font-size:20px;line-height:28px">Chợ cá lúc bình minh, chèo SUP đón mặt trời, rồi mì Quảng</p>
      <p class="d" lang="en" style="font-size:20px;line-height:28px">Black sesame chè in an alley, then over the bridge to Cẩm Nam</p>
    </div>
  </section>
''' % SPEC_H + ''.join(face_row(f) for f in FACES) + '\n</div>\n' + TAIL.format(theme='light', w=1280, h=SPEC_H)
write('Fonts.dc.html', spec)
boards['Fonts.dc.html'] = ('Fonts for every language', 1280, SPEC_H)

write('Fonts-dark.dc.html', HEAD.format(lang='en', title='Fonts for every language, dark') +
      '<helmet><style>body{margin:0}</style></helmet>\n<dc-import name="Fonts" theme="dark" hint-size="1280px,%dpx"></dc-import>\n' % SPEC_H +
      TAIL.format(theme='dark', w=1280, h=SPEC_H))
boards['Fonts-dark.dc.html'] = ('Fonts for every language, dark', 1280, SPEC_H)

# ---------- Other scripts: what people write ----------
NAMES = [('Ana', 'en'), ('Minh Thư', 'vi'), ('Дмитрий', 'ru'), ('Ελένη', 'el'),
         ('สมชาย', 'th'), ('さくら', 'ja'), ('민지', 'ko'), ('李伟', 'zh'),
         ('محمد', 'ar'), ('प्रिया', 'hi')]
CHAT = [('Minh Thư', 'Mình đến trễ 5 phút nhé, đang gửi xe.'),
        ('Дмитрий', 'Я уже у входа, в синей кепке.'),
        ('สมชาย', 'ถึงแล้วครับ รอหน้าร้าน'),
        ('محمد', 'أنا في الطريق، دقيقتان.')]


def script_col(f):
    names = ''.join(f'<li style="display:flex;align-items:center;gap:10px;min-height:32px"><span aria-hidden="true" style="width:28px;height:28px;border-radius:999px;background:var(--gold);flex-shrink:0"></span><span lang="{l}" dir="auto">{n}</span></li>' for n, l in NAMES)
    chat = ''.join(f'<li style="display:flex;flex-direction:column;gap:2px"><span class="smallBold" dir="auto">{n}</span><span class="small" dir="auto" style="background:var(--surface-sunk);border-radius:12px;padding:8px 10px">{m}</span></li>' for n, m in CHAT)
    return f'''
    <section class="f-{f['k']}" style="display:flex;flex-direction:column;gap:12px;padding:16px;border-radius:16px;background:var(--surface);border:1px solid var(--line);font-family:var(--font-sans);min-width:0">
      <h2 style="font:700 18px/24px var(--font-sans)">{f['name']}</h2>
      <p class="k">The group</p>
      <ul class="default" style="list-style:none;padding:0;display:flex;flex-direction:column;gap:6px">{names}</ul>
      <p class="k">Chat</p>
      <ul style="list-style:none;padding:0;display:flex;flex-direction:column;gap:8px">{chat}</ul>
    </section>'''


SCR_H = 1220
scripts = HEAD.format(lang='en', title='Names and chat in any script') + '<helmet>\n' + gfonts(CANDIDATES) + '<style>\n' + COMMON + face_css(CANDIDATES) + '''</style>
</helmet>
<div data-theme="{{theme}}" style="width:1280px;height:%dpx;box-sizing:border-box;padding:56px 72px;background:var(--ground);color:var(--text);font-family:var(--font-sans);display:flex;flex-direction:column;gap:24px;overflow:hidden">
  <header style="display:grid;grid-template-columns:1fr 440px;gap:48px">
    <div style="display:flex;flex-direction:column;gap:12px">
      <p class="k">Fonts for every language</p>
      <h1 class="d" style="font-size:44px;line-height:56px">Names and chat in any script</h1>
      <p style="font:500 17px/26px var(--font-sans)">First names, chat and the languages people speak can be in any script. No candidate carries Thai, Japanese, Korean, Chinese, Arabic or Hindi, so those letters come from the device: here, macOS’s faces, as on an iPhone. Look at how each candidate sits beside them.</p>
    </div>
    <div style="display:flex;flex-direction:column;gap:8px;font:500 14px/20px var(--font-sans)">
      <p class="k">The fallback, per platform</p>
      <p><strong>iOS:</strong> the body face, then the system’s per-letter cascade (SF, PingFang, Hiragino, Apple SD Gothic, Thonburi, Geeza, Kohinoor).</p>
      <p><strong>Android:</strong> the body face, then the system’s Noto fallback chain, which has every script.</p>
      <p><strong>Web:</strong> the body face, then <code style="font:500 13px/18px var(--font-mono)">system-ui, sans-serif</code>, so the reader’s own OS fills in.</p>
      <p style="color:var(--text-muted)">Nothing extra is bundled for other scripts.</p>
    </div>
  </header>
  <div style="display:grid;grid-template-columns:repeat(4,1fr);gap:16px">''' % SCR_H + ''.join(script_col(f) for f in CANDIDATES) + '''
  </div>
</div>
''' + TAIL.format(theme='light', w=1280, h=SCR_H)
write('Fonts-scripts.dc.html', scripts)
boards['Fonts-scripts.dc.html'] = ('Names and chat in any script', 1280, SCR_H)

# ---------- Real screens in each candidate ----------
SCREENS = [  # suffix, component, extra attrs, lang, theme, board height, frame of the component, title
    ('plans', 'Plans', '', 'en', None, 1100, 2900, 'the plans list'),
    ('plans-vi', 'Plans', '', 'vi', None, 1100, 2900, 'the plans list, Vietnamese'),
    ('plans-vi-dark', 'Plans', '', 'vi', 'dark', 1100, 2900, 'the plans list, Vietnamese, dark'),
    ('done-vi', 'First', ' step="done"', 'vi', None, 844, 844, '“You’re signed up”, Vietnamese'),
    ('friend-vi', 'Feedback', ' step="friend"', 'vi', None, 844, 844, '“Send a friend?”, Vietnamese'),
]
rows = []
for f in CANDIDATES:
    row = []
    for suf, comp, extra, lang, theme, h, full, what in SCREENS:
        name = f'Font-{f["k"]}-{suf}.dc.html'
        th = theme or 'light'
        themeattr = theme if theme else '{{theme}}'
        html = HEAD.format(lang=lang, title=f'{f["name"]}: {what}') + '<helmet>\n' + gfonts([f]) + \
            '<style>body{margin:0}\n' + face_css([f]) + '</style>\n</helmet>\n' + \
            f'<div class="f-{f["k"]}" style="width:390px;height:{h}px;overflow:hidden">\n' + \
            f'<dc-import name="{comp}" theme="{themeattr}"{extra} lang="{lang}" hint-size="390px,{full}px"></dc-import>\n</div>\n' + \
            TAIL.format(theme=th, w=390, h=h)
        write(name, html)
        boards[name] = (f'{f["name"]}: {what}', 390, h)
        row.append(name)
    rows.append(row)

# ---------- The index ----------
c = json.load(open(os.path.join(P, 'canvas.json')))
for k in [k for k in c['boards'] if k.startswith('Font')]:  # rebuilds replace their own frames
    del c['boards'][k]
c['order'] = [k for k in c['order'] if not k.startswith('Font')]
bottom = max(b['y'] + b['h'] for b in c['boards'].values() if b.get('page') == 'v2')
y0 = bottom + 520  # title note 300 above the first row, as on the other tickets' rows
c['notes']['t-654'] = {'x': 0, 'y': y0 - 300, 'text': 'Fonts for every language', 'kind': 'title1', 'maxW': 4000, 'page': 'v2'}
c['notes']['s-654'] = {'x': 0, 'y': y0, 'w': 380, 'size': 'm', 'fill': 'gray', 'page': 'v2', 'text': open(os.path.join(os.path.dirname(__file__), 'sticky.txt')).read().strip()}
x = 460
for name in ['Fonts.dc.html', 'Fonts-dark.dc.html', 'Fonts-scripts.dc.html']:
    t, w, h = boards[name]
    c['boards'][name] = {'x': x, 'y': y0, 'w': w, 'h': h, 'title': t, 'page': 'v2'}
    c['order'].append(name)
    x += w + 80
y = y0 + SPEC_H + 120
for row in rows:
    x = 460
    for name in row:
        t, w, h = boards[name]
        c['boards'][name] = {'x': x, 'y': y, 'w': w, 'h': h, 'title': t, 'page': 'v2'}
        c['order'].append(name)
        x += w + 80
    y += max(boards[n][2] for n in row) + 120
json.dump(c, open(os.path.join(P, 'canvas.json'), 'w'), ensure_ascii=False, indent=1)
print('\n'.join(boards))
