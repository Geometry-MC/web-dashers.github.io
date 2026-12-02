import re, sys

t = open('assets/scripts/game/allObjects.js', encoding='utf-8').read()
for oid in sys.argv[1:]:
    m = re.search(r'\n  "' + oid + r'": \{([\s\S]*?)\n  \}', t)
    print('=====', oid)
    print(m.group(1) if m else 'NOTFOUND')
