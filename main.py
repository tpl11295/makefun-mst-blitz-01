import os
from itertools import batched
d = os.listdir('/input')[0]
data = open('/input/' + d, 'rb').read().split()
it = iter(map(int, data))
n = next(it)
next(it)
keys = [(w << 32) | (u << 16) | v for u, v, w in batched(it, 3) if u != v]
keys.sort()
par = list(range(n))
sz = [1] * n
total = 0
taken = 0
need = n - 1
for k in keys:
    u = (k >> 16) & 65535
    v = k & 65535
    while par[u] != u:
        par[u] = par[par[u]]
        u = par[u]
    while par[v] != v:
        par[v] = par[par[v]]
        v = par[v]
    if u != v:
        if sz[u] < sz[v]:
            par[u] = v
            sz[v] += sz[u]
        else:
            par[v] = u
            sz[u] += sz[v]
        total += k >> 32
        taken += 1
        if taken == need:
            break
open('/output/' + d[:-3] + '.out', 'w').write(str(total) if taken == need else '-1')
