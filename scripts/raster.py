"""Rasteriseur minimal : chemins SVG (M/C/L/Z) -> PNG, bibliotheque standard seule."""
import re, zlib, struct

def parse_path(d):
    toks = re.findall(r'[MCLZmclz]|-?\d*\.?\d+', d)
    subs, cur, start, i = [], [], None, 0
    pos = (0.0, 0.0)
    def flat(p0, p1, p2, p3, n=16):
        out = []
        for k in range(1, n+1):
            t = k/n; u = 1-t
            x = u*u*u*p0[0] + 3*u*u*t*p1[0] + 3*u*t*t*p2[0] + t*t*t*p3[0]
            y = u*u*u*p0[1] + 3*u*u*t*p1[1] + 3*u*t*t*p2[1] + t*t*t*p3[1]
            out.append((x, y))
        return out
    while i < len(toks):
        c = toks[i]
        if c == 'M':
            if cur: subs.append(cur)
            pos = (float(toks[i+1]), float(toks[i+2])); cur = [pos]; start = pos; i += 3
        elif c == 'L':
            pos = (float(toks[i+1]), float(toks[i+2])); cur.append(pos); i += 3
        elif c == 'C':
            p1 = (float(toks[i+1]), float(toks[i+2]))
            p2 = (float(toks[i+3]), float(toks[i+4]))
            p3 = (float(toks[i+5]), float(toks[i+6]))
            cur += flat(pos, p1, p2, p3); pos = p3; i += 7
        elif c in 'Zz':
            if cur and start: cur.append(start)
            subs.append(cur); cur = []; i += 1
        else:
            i += 1
    if cur: subs.append(cur)
    return [s for s in subs if len(s) > 2]

def coverage(subpaths, W, H, ss=4):
    """Couverture par pixel (0..1), even-odd, suréchantillonnage ss x ss."""
    edges = []
    for sp in subpaths:
        for (x0, y0), (x1, y1) in zip(sp, sp[1:]):
            if y0 != y1: edges.append((x0, y0, x1, y1))
    cov = [0.0]*(W*H)
    inv = 1.0/(ss*ss)
    for sy in range(H*ss):
        yc = (sy + 0.5)/ss
        xs = []
        for x0, y0, x1, y1 in edges:
            if (y0 <= yc < y1) or (y1 <= yc < y0):
                xs.append(x0 + (yc-y0)*(x1-x0)/(y1-y0))
        if not xs: continue
        xs.sort()
        row = sy//ss
        for a, b in zip(xs[0::2], xs[1::2]):
            sa, sb = a*ss, b*ss
            i0, i1 = int(sa//1), int(sb//1)
            for sx in range(max(0, i0), min(W*ss, i1+1)):
                l = max(sa, sx); r = min(sb, sx+1)
                if r > l:
                    col = sx//ss
                    if 0 <= col < W: cov[row*W+col] += (r-l)*inv
    return [min(1.0, c) for c in cov]

def write_png(path, W, H, rgb_rows):
    raw = b''.join(b'\x00' + bytes(r) for r in rgb_rows)
    def chunk(t, data):
        c = struct.pack('>I', len(data)) + t + data
        return c + struct.pack('>I', zlib.crc32(t + data) & 0xffffffff)
    png = (b'\x89PNG\r\n\x1a\n'
           + chunk(b'IHDR', struct.pack('>IIBBBBB', W, H, 8, 2, 0, 0, 0))
           + chunk(b'IDAT', zlib.compress(raw, 9))
           + chunk(b'IEND', b''))
    open(path, 'wb').write(png)

def compose(cov, W, H, bg, fg):
    rows = []
    for y in range(H):
        row = bytearray()
        for x in range(W):
            a = cov[y*W+x]
            for k in range(3):
                row.append(int(round(bg[k]*(1-a) + fg[k]*a)))
        rows.append(row)
    return rows
