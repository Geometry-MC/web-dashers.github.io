import base64, gzip, json, sys

path = 'assets/levels/21.txt'
d = open(path, 'rb').read().strip()
s = d.replace(b'-', b'+').replace(b'_', b'/')
s += b'=' * ((4 - len(s) % 4) % 4)
raw = gzip.decompress(base64.b64decode(s)).decode('utf-8', 'replace')
parts = raw.split(';')
objs = []
for p in parts[1:]:
    if not p:
        continue
    a = p.split(',')
    kv = {a[i]: a[i + 1] for i in range(0, len(a) - 1, 2)}
    objs.append(kv)

def f(o, k, dflt=0.0):
    try:
        return float(o.get(k, dflt))
    except Exception:
        return dflt

targets = {'1758', '1759', '1338', '1339', '1796', '1802', '1808', '1810', '1773', '1774', '1775', '1776'}
sub = [o for o in objs if o.get('1') in targets]
sub.sort(key=lambda o: (f(o, '2'), f(o, '3')))
print('total', len(sub))
for o in sub:
    print(o.get('1'), 'x=', o.get('2'), 'y=', o.get('3'), 'flipX=', o.get('4', '0'), 'flipY=', o.get('5', '0'), 'rot=', o.get('6', '0'), 'scale=', o.get('32', ''), o.get('128', ''))
