import json, os, re, sys
W = sys.argv[1]; P = os.path.join(W, 'project'); M = os.path.dirname(os.path.abspath(__file__))
rd = lambda f: open(os.path.join(M, f)).read()
def qr():
    # A stand-in QR: finder squares plus a fixed pseudo-random fill. Not a scannable code.
    n, c = 25, 6; cells = []
    import random; r = random.Random(652)
    def finder(x, y):
        return [(x+i, y+j) for i in range(7) for j in range(7) if i in (0,6) or j in (0,6) or (2<=i<=4 and 2<=j<=4)]
    fixed = set(finder(0,0)+finder(18,0)+finder(0,18))
    zone = {(x,y) for x in range(8) for y in range(8)} | {(x,y) for x in range(17,25) for y in range(8)} | {(x,y) for x in range(8) for y in range(17,25)}
    on = fixed | {(x,y) for x in range(n) for y in range(n) if (x,y) not in zone and r.random() < .45}
    rects = ''.join(f'<rect x="{x*c}" y="{y*c}" width="{c}" height="{c}"></rect>' for x, y in sorted(on))
    return f'<svg role="img" aria-label="QR code to scan" width="{n*c+20}" height="{n*c+20}" viewBox="-10 -10 {n*c+20} {n*c+20}" fill="#131b40">{rects}</svg>'
I = {
 'CHEV': '<svg class="ad-chev" aria-hidden="true" width="20" height="20" viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="m7.5 4.5 5.5 5.5-5.5 5.5"></path></svg>',
 'BACK': '<svg aria-hidden="true" width="20" height="20" viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="m12.5 4.5-5.5 5.5 5.5 5.5"></path></svg>',
 'WARN': '<svg aria-hidden="true" width="20" height="20" viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M10 3 2.5 16.5h15L10 3Z"></path><path d="M10 8.5v3.5M10 14.5v.01"></path></svg>',
 'OK': '<svg class="ad-ok" aria-label="Passes" width="20" height="20" viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><circle cx="10" cy="10" r="8"></circle><path d="m6.5 10.5 2.5 2.5 4.5-5"></path></svg>',
 'FLAG': '<svg class="ad-flag" aria-label="Flagged" width="20" height="20" viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><circle cx="10" cy="10" r="8"></circle><path d="M10 6v5M10 14v.01"></path></svg>',
 'PINW': '<svg aria-hidden="true" width="16" height="16" viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linejoin="round" style="vertical-align:-3px"><path d="M10 18s6-5.2 6-10a6 6 0 1 0-12 0c0 4.8 6 10 6 10Z"></path><circle cx="10" cy="8" r="2"></circle></svg>',
 'QR': qr(),
}
body = re.sub(r'§(\w+)§', lambda m: I[m.group(1)], rd('body.html'))
assert '§' not in body
script = rd('script.js')
H = dict(re.findall(r"'?([\w-]+)'?: (\d+)", re.search(r'const HEIGHTS = \{(.*?)\};', script).group(1)))
PARENT = {'sendback': 'review', 'swap': 'plan', 'withdraw': 'plan', 'retire': 'piece'}
SCREENS = ['signin','enrol','step','queue','review','sendback','accuracy','plans','plan','swap','withdraw','pieces','piece','retire']
h = lambda s: int(H[PARENT.get(s, s)])
props = {"theme": {"editor": "enum", "options": ["light", "dark"], "default": "light"}, "screen": {"editor": "enum", "options": SCREENS, "default": "queue"}, "$preview": {"width": 1280, "height": h('queue')}}
HEAD = '<script src="./support.js"></script>\n<link rel="stylesheet" href="ds/issho/tokens.css">\n<link rel="stylesheet" href="ds/issho/components/bundle.css">'
open(os.path.join(P, 'Admin.dc.html'), 'w').write(f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Admin</title>
{HEAD}
</head>
<body>
<x-dc>
<helmet>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@400;500;600;700&amp;display=swap">
<style>
{rd('admin.css')}</style>
</helmet>
{body}</x-dc>
<script type="text/x-dc" data-dc-script data-props='{json.dumps(props, ensure_ascii=False)}'>
{script}</script>
</body>
</html>
''')
TITLES = {'signin':'Admin: sign in','enrol':'Admin: set up the second step','step':'Admin: the second step, 12 hours on','queue':'Admin: the queue','review':'Admin: plan review','sendback':'Admin: send back with a note','accuracy':'Admin: an accuracy report','plans':'Admin: plans','plan':'Admin: a plan, with the owner’s acts','swap':'Admin: a like-for-like swap','withdraw':'Admin: withdraw a plan','pieces':'Admin: pieces','piece':'Admin: a doubted piece','retire':'Admin: retire a piece'}
SEQ = [('signin','light'),('enrol','light'),('step','light'),('queue','light'),('queue','dark'),('review','light'),('review','dark'),('sendback','light'),('accuracy','light'),('plans','light'),('plan','light'),('swap','light'),('withdraw','light'),('pieces','light'),('piece','light'),('retire','light')]
out = []
for scr, theme in SEQ:
    name = 'Admin' + ('' if scr == 'queue' else '-' + scr) + ('-dark' if theme == 'dark' else '')
    title = TITLES[scr] + (' (dark)' if theme == 'dark' else '')
    out.append({'file': name + '.dc.html', 'h': h(scr), 'title': title})
    if name == 'Admin': continue
    wp = {"theme": {"editor": "enum", "options": ["light", "dark"], "default": theme}, "$preview": {"width": 1280, "height": h(scr)}}
    open(os.path.join(P, name + '.dc.html'), 'w').write(f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><title>{title}</title>
{HEAD}
</head><body><x-dc>
<helmet><style>body{{margin:0}}</style></helmet>
<dc-import name="Admin" theme="{{{{theme}}}}" screen="{scr}" hint-size="1280px,{h(scr)}px"></dc-import>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{json.dumps(wp)}'>
class Component extends DCLogic {{ renderVals() {{ return {{ theme: this.props.theme ?? '{theme}' }}; }} }}
</script></body></html>
''')
json.dump(out, open(os.path.join(M, 'boards.json'), 'w'), ensure_ascii=False)
print(len(out), 'boards')
