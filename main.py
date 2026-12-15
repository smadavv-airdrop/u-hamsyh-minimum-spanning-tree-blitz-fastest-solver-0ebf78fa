import os, sys

d_in = os.environ.get('MAKEFUN_INPUT_DIR', '/input') + '/'
d_out = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output') + '/'
name = os.listdir(d_in)[0]

toks = open(d_in + name, 'rb').read().split()
n = int(toks[0])
m = int(toks[1])

if n == 1:
    ans = 0
elif m < n - 1:
    ans = -1
else:
    it = map(int, toks[2:])
    edges = [(w << 32) | (u << 16) | v for u, v, w in zip(it, it, it)]
    edges.sort()
    p = [-1] * n
    total = 0
    need = n - 1
    for k in edges:
        u = (k >> 16) & 65535
        v = k & 65535
        while p[u] >= 0:
            pu = p[u]
            if p[pu] >= 0:
                p[u] = p[pu]
            u = pu
        while p[v] >= 0:
            pv = p[v]
            if p[pv] >= 0:
                p[v] = p[pv]
            v = pv
        if u != v:
            if p[u] > p[v]:
                u, v = v, u
            p[u] += p[v]
            p[v] = u
            total += k >> 32
            need -= 1
            if not need:
                break
    ans = total if not need else -1

open(d_out + name[:-2] + 'out', 'w').write(str(ans) + '\n')
