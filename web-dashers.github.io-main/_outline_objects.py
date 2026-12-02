import re

t = open('assets/scripts/game/allObjects.js', encoding='utf-8').read()
# split objects
entries = re.findall(r'\n  "(\d+)": \{([\s\S]*?)\n  \}', t)
for oid, seg in entries:
    mf = re.search(r'"frame": "([^"]+)"', seg)
    frame = mf.group(1) if mf else None
    if frame in ('blockOutline_14_001.png', 'blockOutline_15_001.png'):
        childframes = re.findall(r'"frame": "([^"]+)"', seg)
        grad = [f for f in childframes if f.startswith('d_gradient')]
        gw = re.search(r'"gridW": ([0-9.]+)', seg)
        gh = re.search(r'"gridH": ([0-9.]+)', seg)
        print(oid, frame, 'grid', gw.group(1) if gw else '?', gh.group(1) if gh else '?', 'children', childframes)
