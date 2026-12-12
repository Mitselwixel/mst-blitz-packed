import os, sys

def main():
    outdir = os.environ.get('MAKEFUN_OUTPUT_DIR') or '/output'
    try:
        names = os.listdir('/input')
        inp = '/input/' + names[0]
        outp = outdir + '/' + names[0][:-3] + '.out'
        data = open(inp, 'rb').read()
    except Exception:
        data = sys.stdin.buffer.read()
        outp = None
    toks = data.split()
    if not toks:
        return
    n = int(toks[0])
    m = int(toks[1])
    if n == 1:
        ans = '0'
        if outp is None:
            sys.stdout.write(ans + '\n')
        else:
            os.makedirs(outdir, exist_ok=True)
            open(outp, 'w').write(ans + '\n')
        return
    it = map(int, toks[2:])
    edges = [(w << 32) | (u << 16) | v for u, v, w in zip(it, it, it)]
    edges.sort()
    parent = list(range(n))
    size = [1] * n
    total = 0
    used = 0
    need = n - 1
    for k in edges:
        w = k >> 32
        u = (k >> 16) & 0xFFFF
        v = k & 0xFFFF
        ru = u
        while parent[ru] != ru:
            parent[ru] = parent[parent[ru]]
            ru = parent[ru]
        rv = v
        while parent[rv] != rv:
            parent[rv] = parent[parent[rv]]
            rv = parent[rv]
        if ru != rv:
            if size[ru] < size[rv]:
                ru, rv = rv, ru
            parent[rv] = ru
            size[ru] += size[rv]
            total += w
            used += 1
            if used == need:
                break
    ans = str(total) if used == need else '-1'
    if outp is None:
        sys.stdout.write(ans + '\n')
    else:
        os.makedirs(outdir, exist_ok=True)
        open(outp, 'w').write(ans + '\n')

main()
