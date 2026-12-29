import sys, json, os, numpy as np
from PIL import Image, ImageFilter
src, out, AMBANG, FR = sys.argv[1], sys.argv[2], float(sys.argv[3]), float(sys.argv[4])
os.makedirs(out, exist_ok=True)
a = np.asarray(Image.open(src).convert('RGB')).astype(float)
red = np.clip(a[..., 0] - (a[..., 1] + a[..., 2]) / 2, 0, 255)       # kadar merah
m = red > AMBANG
def seg(y0, y1, x0=60, x1=680, gapmin=7):
    cols = m[y0:y1, x0:x1].sum(0); c = []; on = False; gap = 0
    for i, v in enumerate(cols):
        x = x0 + i
        if v > 0 and not on: s = x; on = True; gap = 0
        elif on:
            gap = gap + 1 if v == 0 else 0
            if gap >= gapmin: c.append((s, x - gap + 1)); on = False
    if on: c.append((s, x1))
    return c
BARIS = [((205, 272), 'ABDEFGH'), ((300, 362), 'IJKLMNO'), ((385, 448), 'PRSTUWY'), ((500, 548), [str(i) for i in range(11)])]
F = 14; info = {}
for (y0, y1), nama in BARIS:
    c = seg(y0, y1)
    if len(c) != len(nama): print('BARIS', y0, len(c), c); continue
    for (x0, x1), n in zip(c, nama):
        sub = m[y0:y1, x0:x1]; ys = np.where(sub.any(1))[0]
        by0, by1 = y0 + ys[0], y0 + ys[-1] + 1
        info[n] = dict(x0=x0, x1=x1, y0=int(by0), y1=int(by1))
        M = 3
        r = 255 - a[by0 - M:by1 + M, x0 - M:x1 + M, 1]          # kegelapan kanal hijau: goresan gelap, cahaya merah muda terang
        latar = np.percentile(r, 30); puncak = np.percentile(r, 99.5); amb = latar + (puncak - latar) * FR
        g = Image.fromarray(np.clip(255 - r, 0, 255).astype('uint8'))
        g = g.resize((g.width * F, g.height * F), Image.BICUBIC).filter(ImageFilter.GaussianBlur(F * 0.12))
        b = g.point(lambda v, t=255 - amb: 0 if v < t else 255).convert('1')
        b.save(os.path.join(out, f'{n}.bmp'))
        hitam = np.asarray(b.convert('L')) < 128; yy = np.where(hitam.any(1))[0]; xx = np.where(hitam.any(0))[0]
        # kotak tinta dalam piksel gambar asli
        info[n]['tinta'] = [x0 - M + xx[0] / F, by0 - M + yy[0] / F, x0 - M + (xx[-1] + 1) / F, by0 - M + (yy[-1] + 1) / F]
        info[n]['baris'] = [y0, y1]
json.dump(dict(F=F, M=3, glif=info), open(os.path.join(out, 'kotak.json'), 'w'), indent=1)
print(len(info))
