import re

t = open('assets/scripts/game/allObjects.js', encoding='utf-8').read()
ids = ['503','504','507','919','955','1553','1350','468','1348','1011','1012','1','8','39','211','458','467','697','869','870','884','899','1006','1367','1368','1328','1585','142','1591','1352','1353','1354','1355','1356','1387','1389','1391','1395','1511','1514','1737','1753','1756','1759','1802','1796','1808','1810','1773','1774','1775','1776']
for oid in ids:
    m = re.search(r'\n  "' + oid + r'": \{', t)
    if not m:
        print(oid, 'NOTFOUND')
        continue
    start = m.start()
    nxt = re.search(r'\n  "[0-9]+": \{', t[m.end():])
    seg = t[start: m.end() + (nxt.start() if nxt else 800)]
    pick = {}
    for key in ['type', 'frame', 'gridW', 'gridH', 'z', 'spritesheet', 'default_z_layer', 'default_z_order']:
        mm = re.search(r'"' + key + r'":\s*("[^"]*"|[0-9.\-]+|true|false)', seg)
        if mm:
            pick[key] = mm.group(1)
    if '"children"' in seg:
        pick['children'] = True
    print(oid, pick)
