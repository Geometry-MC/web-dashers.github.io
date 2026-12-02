import base64, gzip, sys
from collections import Counter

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

lo = float(sys.argv[1]); hi = float(sys.argv[2])
ids = sys.argv[3].split(',') if len(sys.argv) > 3 else None

def f(o, k, dflt=0.0):
    try:
        return float(o.get(k, dflt))
    except Exception:
        return dflt

sub = [o for o in objs if lo <= f(o, '2') <= hi]
print('total objects in range:', len(sub))
c = Counter(o.get('1') for o in sub)
for oid, n in c.most_common(40):
    print(oid, n)
if ids:
    print()
    for oid in ids:
        sel = [o for o in sub if o.get('1') == oid]
        print('---', oid, len(sel))
        for o in sel[:40]:
            print('  x=', o.get('2'), 'y=', o.get('3'), 'fx=', o.get('4', '0'), 'fy=', o.get('5', '0'), 'rot=', o.get('6', '0'))
