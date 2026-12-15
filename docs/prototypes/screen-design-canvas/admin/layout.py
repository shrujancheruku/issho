import json, os, sys
P = os.path.join(sys.argv[1], 'project'); M = os.path.dirname(os.path.abspath(__file__))
c = json.load(open(os.path.join(P, 'canvas.json')))
B = json.load(open(os.path.join(M, 'boards.json')))
Y = c['notes']['s-652']['y']
for i, b in enumerate(B):
    c['boards'][b['file']] = {'x': 460 + 1360 * i, 'y': Y, 'w': 1280, 'h': b['h'], 'title': b['title'], 'page': 'v2', 'is_interactive': True}
names = [b['file'] for b in B]
c['order'] = [o for o in c['order'] if not o.startswith('Admin')]
at = max(i for i, o in enumerate(c['order']) if o.startswith('Making')) + 1
c['order'][at:at] = names
c['notes']['s-652']['text'] = open(os.path.join(M, 'sticky.txt')).read().strip()
json.dump(c, open(os.path.join(P, 'canvas.json'), 'w'), ensure_ascii=False, indent=1)
print('placed', len(names), 'at y', Y)
