import re

t = open('assets/scripts/game/allObjects.js', encoding='utf-8').read()
for oid in ['1758','1759','1760','1761','1762','1763','1773','1794','1796','1798','1800','1802','1804','1806','1808','1810','1899','1900','1901','1902','1906','1907','1338','1339']:
    m = re.search(r'\n  "' + oid + r'": \{([\s\S]*?)\n  \}', t)
    if not m:
        print(oid, 'NOTFOUND')
        continue
    seg = m.group(1)
    frames = re.findall(r'"frame": "([^"]+)"', seg)
    print(oid, 'frames=', frames, '| haschildren=', '"children"' in seg)
