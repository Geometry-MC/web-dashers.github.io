import base64, gzip, re
from collections import Counter

lv = open('assets/scripts/core/level.js', encoding='utf-8').read()
start = lv.index('const _SLOPE_DATA')
end = lv.index('function _resolveSlopeDir')
slope_ids = set(re.findall(r'(\d+)\s*:\s*\{', lv[start:end]))

t = open('assets/scripts/game/allObjects.js', encoding='utf-8').read()
def obj_frames(oid):
    mm = re.search(r'\n  "' + oid + r'": \{([\s\S]*?)\n  \}', t)
    if not mm:
        return None
    return re.findall(r'"frame": "([^"]+)"', mm.group(1))

d = open('assets/levels/21.txt', 'rb').read().strip()
s = d.replace(b'-', b'+').replace(b'_', b'/')
s += b'=' * ((4 - len(s) % 4) % 4)
raw = gzip.decompress(base64.b64decode(s)).decode('utf-8', 'replace')
parts = raw.split(';')
cnt = Counter()
for p in parts[1:]:
    if not p:
        continue
    a = p.split(',')
    oid = a[1] if len(a) > 1 else ''
    if oid in slope_ids:
        cnt[oid] += 1

print('slope ids defined:', len(slope_ids))
print('slope ids used in level 21:', len(cnt), 'total objects', sum(cnt.values()))
for oid, c in cnt.most_common():
    print(oid, c, obj_frames(oid))
