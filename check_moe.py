import re, struct, sys, urllib.request as u
from collections import Counter

p = sys.argv[1]
L = 60_000_000
if p.startswith('http'):
    d = u.urlopen(u.Request(p, headers={'Range': f'bytes=0-{L-1}'}), timeout=60).read(L)
else:
    d = open(p, 'rb').read(L)

n = None
for m in re.finditer(rb'\.expert(_used|)_count', d):
    v = struct.unpack('<I', d[m.end()+4:m.end()+8])[0]
    print(m[0].decode(), v)
    if not m[1]:
        n = v

c = Counter()
for m in re.finditer(rb'blk\.(\d+)\.(ffn_[a-z_]*exps)\.weight', d):
    e = m.end()
    k = struct.unpack('<I', d[e:e+4])[0]
    s = struct.unpack(f'<{k}Q', d[e+4:e+4+8*k])
    c[(m[2].decode(), k, s[-1])] += 1
for k, v in sorted(c.items()):
    print(k, 'layers', v)
print('OK' if c and all(k[1] == 3 and k[2] == n for k in c) else 'NOT OK')
