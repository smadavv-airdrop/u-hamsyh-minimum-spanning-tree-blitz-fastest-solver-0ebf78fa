import gc
import os


def main():
    gc.disable()
    d_in = os.environ.get('MAKEFUN_INPUT_DIR', '/input') + '/'
    d_out = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output') + '/'
    name = os.listdir(d_in)[0]

    toks = open(d_in + name, 'rb').read().split()
    it = map(int, toks)
    n = next(it)
    m = next(it)

    if n == 1:
        ans = 0
    elif m < n - 1:
        ans = -1
    else:
        # pack each edge (w, u, v) into one int so the sort runs in C on plain ints
        edges = [(w << 32) | (u << 16) | v for u, v, w in zip(it, it, it)]
        edges.sort()
        p = [-1] * n
        total = 0
        need = n - 1
        for k in edges:
            u = (k >> 16) & 65535
            v = k & 65535
            while p[u] >= 0:
                if p[p[u]] >= 0:
                    p[u] = p[p[u]]
                u = p[u]
            while p[v] >= 0:
                if p[p[v]] >= 0:
                    p[v] = p[p[v]]
                v = p[v]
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


main()
