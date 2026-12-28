# Membuat font "Nunusaku" untuk aksara Alifuru dari Maluku (Seram).
# Aksara ini belum ada di Unicode. Huruf disimpan di Private Use Area U+E180–U+E194 dan angka di U+E1A0–U+E1AA
# (tidak bertabrakan dengan Tambo Alam U+E000, Adil Talino U+E100–U+E12F, dan Lut Tawar U+E140–U+E15F).
# Bentuknya digambar ulang dengan goresan bulat dari tabel "ALIFURU" yang beredar luas (21 huruf: A B D E F G H I J K
# L M N O P R S T U W Y, dan angka 0 sampai 10). Setiap huruf berupa simbol simetris yang bersumber dari ragam hias
# Alifuru: salib berujung hiasan, lingkaran, titik, dan lengkung.
# Nama font diambil dari Nunusaku, gunung asal-usul dalam cerita lisan orang Alifuru di Pulau Seram.
# Jalankan: fontforge -lang=py -script _alat/buat-font.py
import fontforge, os, math

AKAR = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
TEBAL = 38
SISI = 50
CX, CY = 350, 300          # pusat simbol; kotak gambar 0..700 × 0..600

f = fontforge.font()
f.encoding = 'UnicodeFull'
f.fontname, f.familyname, f.fullname = 'Nunusaku-Regular', 'Nunusaku', 'Nunusaku Regular'
f.copyright = 'Copyright 2026 Mahesa Muhammad Elba. Licensed under the SIL Open Font License 1.1.'
f.version = '0.2'
f.em = 1000
f.ascent, f.descent = 800, 200
f.os2_winascent, f.os2_windescent = 900, 260
f.hhea_ascent, f.hhea_descent = 900, -260
f.os2_typoascent, f.os2_typodescent, f.os2_typolinegap = 800, -200, 0


# ---------- Alat gambar ----------
def O(cx, cy, rx, ry=None):
    """Lingkaran/elips tertutup (digores menjadi cincin)."""
    ry = ry or rx
    k = 0.5523
    return [(cx, cy + ry), ('c', cx + k * rx, cy + ry, cx + rx, cy + k * ry, cx + rx, cy), ('c', cx + rx, cy - k * ry, cx + k * rx, cy - ry, cx, cy - ry),
            ('c', cx - k * rx, cy - ry, cx - rx, cy - k * ry, cx - rx, cy), ('c', cx - rx, cy + k * ry, cx - k * rx, cy + ry, cx, cy + ry)]


def L(*p):
    """Garis patah melalui titik-titik."""
    return list(p)


def busur(cx, cy, r, a0, a1, n=24, ry=None):
    """Busur dari sudut a0 ke a1 (derajat, berlawanan jarum jam dari kanan)."""
    ry = ry or r
    return [(cx + r * math.cos(math.radians(a0 + (a1 - a0) * i / n)), cy + ry * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]


def kutub(r, a, cx=CX, cy=CY):
    return (cx + r * math.cos(math.radians(a)), cy + r * math.sin(math.radians(a)))


def putar(jalur, a, cx=CX, cy=CY):
    """Putar sekumpulan goresan sebesar a derajat di sekitar pusat."""
    c, s = math.cos(math.radians(a)), math.sin(math.radians(a))
    rot = lambda x, y: (cx + (x - cx) * c - (y - cy) * s, cy + (x - cx) * s + (y - cy) * c)
    out = []
    for g in jalur:
        h = []
        for t in g:
            if t[0] == 'c':
                p = [rot(t[i], t[i + 1]) for i in (1, 3, 5)]
                h.append(('c', *p[0], *p[1], *p[2]))
            else:
                h.append(rot(*t))
        out.append(h)
    return out


def empat(jalur):
    """Ulang goresan ke empat arah (0°, 90°, 180°, 270°)."""
    return [g for a in (0, 90, 180, 270) for g in putar(jalur, a)]


def empat_titik(tt, a0=0):
    out = []
    for a in (0, 90, 180, 270):
        c, s = math.cos(math.radians(a + a0)), math.sin(math.radians(a + a0))
        out += [(CX + (x - CX) * c - (y - CY) * s, CY + (x - CX) * s + (y - CY) * c, r) for x, y, r in tt]
    return out


def lengan(r0, r1, a=0):
    return L(kutub(r0, a), kutub(r1, a))


def palang(r, panjang, a=0):
    """Palang pendek melintang pada jarak r dari pusat."""
    x, y = kutub(r, a); dx, dy = -math.sin(math.radians(a)) * panjang / 2, math.cos(math.radians(a)) * panjang / 2
    return L((x - dx, y - dy), (x + dx, y + dy))


def panah_di(x, y, a=0, buka=80, pj=60):
    """Kepala panah di titik (x, y) yang menunjuk ke arah a derajat."""
    sayap = lambda s: (x + pj * math.cos(math.radians(a + 180 + s * buka / 2)), y + pj * math.sin(math.radians(a + 180 + s * buka / 2)))
    return L(sayap(-1), (x, y), sayap(1))


def panah(r, a=0, buka=80, pj=60):
    """Kepala panah di ujung lengan sepanjang r (menunjuk keluar)."""
    return panah_di(*kutub(r, a), a, buka, pj)


def tanduk(r, a=0, lebar=60, dalam=40):
    """Lengkung sabit di ujung lengan, terbuka ke luar seperti tanduk."""
    x, y = kutub(r, a)
    return busur(x - dalam * math.cos(math.radians(a)), y - dalam * math.sin(math.radians(a)), lebar, a - 70, a + 70, 16)


def sabit_luar(r, a=0, lebar=62, buka=78):
    """Sabit yang dilintasi lengan pada jarak r, tanduknya menghadap ke luar (menjauhi pusat)."""
    x, y = kutub(r + lebar, a)
    return busur(x, y, lebar, a + 180 - buka, a + 180 + buka, 16)


def kait(x, y, a, pj=105, belok=55):
    """Kait melengkung di ujung (x, y): dua sayap yang melengkung balik dari ujung yang menghadap arah a."""
    out = []
    dx, dy = math.cos(math.radians(a + 180)), math.sin(math.radians(a + 180))
    for s in (-1, 1):
        ex = x + pj * math.cos(math.radians(a + 180 + s * belok)); ey = y + pj * math.sin(math.radians(a + 180 + s * belok))
        out.append([(x, y), ('c', x + dx * 45, y + dy * 45, ex - dx * 10, ey - dy * 10, ex, ey)])
    return out


def bulu(r, a=0, n=2, pj=55):
    """Bulu anak panah: pasangan garis miring ke belakang di ujung lengan."""
    out = []
    for k in range(n):
        rr = r - k * 34
        x, y = kutub(rr, a)
        for s in (-1, 1):
            out.append(L((x, y), (x + pj * math.cos(math.radians(a + 180 + s * 45)), y + pj * math.sin(math.radians(a + 180 + s * 45)))))
    return out


# ---------- Huruf ----------
# nama: (kode, goresan, titik [(x, y, r)])
DOT = 24
HURUF = {}

# A: salib berpalang di keempat ujung, lingkaran bertitik di tengah
HURUF['a'] = (0xE180, empat([lengan(78, 290), palang(232, 70)]) + [O(CX, CY, 62)], [(CX, CY, DOT)])
# B: seperti A (palang di ujung atas, kiri, kanan), tangkai bawah turun ke mangkuk lebar
HURUF['b'] = (0xE181, [lengan(78, 290, 0), lengan(78, 290, 180), lengan(78, 290, 90), lengan(78, 160, 270),
                       palang(232, 70, 90), palang(232, 70, 0), palang(232, 70, 180), O(CX, CY, 62),
                       busur(CX, CY + 60, 210, 205, 335, 30)], [(CX, CY, DOT)])
# D: tangkai bertanduk melengkung di atas, tiga titik di bawah
HURUF['d'] = (0xE182, [L((CX, 540), (CX, 240)),
                       [(CX, 540), ('c', CX - 60, 600, CX - 200, 590, CX - 250, 460), ('c', CX - 265, 420, CX - 240, 400, CX - 215, 410)],
                       [(CX, 540), ('c', CX + 60, 600, CX + 200, 590, CX + 250, 460), ('c', CX + 265, 420, CX + 240, 400, CX + 215, 410)]],
              [(CX, 130, 34), (CX - 165, 170, 28), (CX + 165, 170, 28)])
# E: lingkaran bertitik, empat lengan miring bersilang di ujungnya
HURUF['e'] = (0xE183, [O(CX, CY, 58)] + [g for a in (45, 135, 225, 315) for g in (lengan(70, 280, a), palang(215, 150, a))], [(CX, CY, DOT)])
# F: cincin tebal dalam busur terputus, empat duri miring
HURUF['f'] = (0xE184, [O(CX, CY, 92), O(CX, CY, 108)] + [g for a in (45, 135, 225, 315) for g in (busur(CX, CY, 160, a - 32, a + 32, 12), lengan(160, 300, a))], [])
# G: bintang empat sinar dengan silang kecil di tengah
HURUF['g'] = (0xE185, empat([lengan(40, 300), L(kutub(150, -8), kutub(300, 0), kutub(150, 8))]) +
              [L(kutub(42, 45), kutub(42, 225)), L(kutub(42, 135), kutub(42, 315))], [])
# H: jangkar: titik di puncak, palang melengkung, tangkai, mangkuk dengan tiga titik di bawah
HURUF['h'] = (0xE186, [L((CX, 520), (CX, 175)), busur(CX, 330, 160, 205, 335, 24),
                       [(CX - 270, 420), ('c', CX - 200, 520, CX - 80, 520, CX, 480), ('c', CX + 80, 520, CX + 200, 520, CX + 270, 420)],
                       L((CX - 270, 420), (CX - 250, 360)), L((CX + 270, 420), (CX + 250, 360))],
              [(CX, 580, 30), (CX, 105, 32), (CX - 150, 198, 28), (CX + 150, 198, 28)])
# I: titik besar di tengah, salib; tiap lengan menembus sabit yang tanduknya menghadap ke luar
HURUF['i'] = (0xE187, empat([lengan(40, 295), sabit_luar(215, 0)]), [(CX, CY, 58)])
# J: salib kecil berpalang dikelilingi lingkaran titik
HURUF['j'] = (0xE188, empat([lengan(0, 150), palang(120, 60)]) + [O(CX, CY, 40)],
              [(*kutub(250, a), 20) for a in range(0, 360, 30)] + [(*kutub(190, a), 15) for a in (45, 135, 225, 315)])
# K: jangkar: palang bersulur di atas dengan cincin kecil di puncak, tangkai bertitik, mangkuk di bawah
HURUF['k'] = (0xE189, [L((CX, 555), (CX, 60)), O(CX, 575, 22), L((CX - 175, 500), (CX + 175, 500)),
                       busur(CX + 175, 465, 35, 90, -60, 10), busur(CX - 175, 465, 35, 90, 240, 10),
                       L((CX - 120, 500), (CX - 150, 545)), L((CX + 120, 500), (CX + 150, 545)),
                       busur(CX, 250, 200, 200, 340, 30)], [(CX, 300, 40)])
# L: sabit tebal di kiri bawah, tiga titik besar naik ke kanan atas
HURUF['l'] = (0xE18A, [],
              [(300, 225, 42), (440, 362, 44), (585, 500, 46)])
# M: silang besar berujung tombak dalam lingkaran yang terputus di atas dan bawah, titik di kiri dan kanan
HURUF['m'] = (0xE18B, [L((70, 30), (630, 570)), L((70, 570), (630, 30))] +
              [panah_di(CX + 280 * sx, CY + 270 * sy, math.degrees(math.atan2(sy, sx)), 34, 62) for sx in (-1, 1) for sy in (-1, 1)] +
              [busur(CX, CY, 238, 103, 257, 30), busur(CX, CY, 238, -77, 77, 30)],
              [(205, CY, 36), (495, CY, 36)])
# N: seperti M, titik hanya di kanan
HURUF['n'] = (0xE18C, HURUF["m"][1], [(495, CY, 36)])
# O: tegak: silang kecil, dua titik, sabit, titik
HURUF['o'] = (0xE18D, [L((CX - 40, 560), (CX + 40, 620)), L((CX - 40, 620), (CX + 40, 560)),
                       busur(CX, 395, 150, 200, 340, 22)], [(CX, 480, 30), (CX, 365, 30), (CX, 140, 30)])
# P: belah ketupat di tengah; lengan kiri-kanan bermata panah bersabit, atas-bawah bersabit dan bertitik
HURUF['p'] = (0xE18E, [L((CX - 62, CY), (CX, CY + 62), (CX + 62, CY), (CX, CY - 62), (CX - 62, CY))] +
              [g for a in (0, 180) for g in (lengan(62, 290, a), panah(290, a, 90, 62), sabit_luar(195, a, 55, 70))] +
              [g for a in (90, 270) for g in (lengan(62, 240, a), sabit_luar(185, a, 60, 75))],
              [(*kutub(272, a), 30) for a in (90, 270)])
# R: panah melengkung dari kiri atas ke kanan bawah, berkait di pangkal
HURUF['r'] = (0xE18F, [[(230, 470), ('c', 180, 560, 90, 540, 110, 470), ('c', 130, 410, 200, 430, 210, 470)],
                       [(210, 470), ('c', 220, 250, 380, 110, 620, 100)],
                       L((540, 175), (620, 100), (530, 40))], [])
# S: matahari: cincin dengan delapan sinar pendek
HURUF['s'] = (0xE190, [O(CX, CY, 125)] + [lengan(150, 215, a) for a in range(0, 360, 45)], [])
# T: cincin di tengah, empat jari-jari ke bingkai bersudut yang terputus di keempat pojok
HURUF['t'] = (0xE191, [O(CX, CY, 70)] + empat([lengan(70, 255, 90),
                                               L((CX - 210, CY + 250), (CX - 165, CY + 205), (CX - 105, CY + 255), (CX + 105, CY + 255), (CX + 165, CY + 205), (CX + 210, CY + 250))]), [])
# U: salib titik: empat titik dekat (tengahnya kosong), empat titik jauh
HURUF['u'] = (0xE192, [], [(*kutub(115, a), 34) for a in (0, 90, 180, 270)] + [(*kutub(260, a), 32) for a in (0, 90, 180, 270)])
# W: ranting berkelok mendatar bercabang
HURUF['w'] = (0xE193, [[(60, 300), ('c', 160, 330, 220, 250, 330, 290), ('c', 430, 330, 520, 340, 640, 330)],
                       L((60, 300), (20, 340)), L((60, 300), (25, 255)),
                       [(470, 325), ('c', 510, 370, 560, 400, 610, 400)], L((330, 290), (370, 350))], [])
# Y: cincin kecil dikelilingi delapan titik rapat dan empat titik luar
HURUF['y'] = (0xE194, [O(CX, CY, 44)],
              [(*kutub(105, a), 26) for a in range(0, 360, 45)] + [(*kutub(200, a), 26) for a in (0, 90, 180, 270)])

# Bidang terisi (bukan goresan): sabit L yang tebal di tengah dan meruncing di kedua ujung
def sabit_isi(cx, cy, r, a0, a1, tebal, n=40):
    luar = [(cx + r * math.cos(math.radians(a0 + (a1 - a0) * i / n)), cy + r * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]
    dalam = []
    for i in range(n, -1, -1):
        t = i / n; a = math.radians(a0 + (a1 - a0) * t); rr = r - tebal * math.sin(math.pi * t)
        dalam.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    return luar + dalam[1:-1]


BIDANG = {0xE18A: [sabit_isi(250, 290, 205, 160, 288, 62)]}

# ---------- Angka ----------
ANGKA = {}
def sulur(sx, sy):
    # sulur dari tangkai ke pojok, ujungnya bergulung balik
    y0 = CY + sy * 70
    return [(CX, y0), ('c', CX + sx * 80, y0 + sy * 30, CX + sx * 170, y0 + sy * 110, CX + sx * 250, y0 + sy * 150),
            ('c', CX + sx * 300, y0 + sy * 175, CX + sx * 315, y0 + sy * 110, CX + sx * 270, y0 + sy * 100)]
ANGKA[0] = (0xE1A0, [L((CX, CY - 200), (CX, CY + 200)),
                     L((CX - 45, CY + 150), (CX + 45, CY + 150)), L((CX - 45, CY + 225), (CX + 45, CY + 225)),
                     L((CX - 45, CY - 150), (CX + 45, CY - 150)), L((CX - 45, CY - 225), (CX + 45, CY - 225)),
                     O(CX - 145, CY, 30), O(CX + 145, CY, 30)] + [sulur(sx, sy) for sx in (-1, 1) for sy in (-1, 1)], [])
ANGKA[1] = (0xE1A1, [L((100, 50), (600, 550)), L((100, 550), (600, 50))] +
             [g for x, y in ((100, 50), (600, 550), (100, 550), (600, 50)) for g in kait(x, y, math.degrees(math.atan2(y - CY, x - CX)))],
             [(100, 50, 36), (600, 50, 36), (100, 550, 36), (600, 550, 36)])
ANGKA[2] = (0xE1A2, [L((80, CY), (620, CY)), busur(80, CY, 60, -70, 70, 14), busur(620, CY, 60, 110, 250, 14),
                     L((CX - 50, CY - 50), (CX + 50, CY + 50)), L((CX - 50, CY + 50), (CX + 50, CY - 50))], [(CX, CY, 36)])
ANGKA[3] = (0xE1A3, empat([lengan(0, 280), palang(200, 70), palang(270, 40)]), [(CX, CY, 52)])
ANGKA[4] = (0xE1A4, [lengan(0, 280, 0), lengan(0, 280, 180), lengan(0, 200, 90), lengan(0, 280, 270),
                     palang(200, 70, 0), palang(200, 70, 180), palang(220, 70, 270),
                     L((CX - 55, 500), (CX - 55, 580)), L((CX, 500), (CX, 590)), L((CX + 55, 500), (CX + 55, 580)), L((CX - 55, 500), (CX + 55, 500))], [])
ANGKA[5] = (0xE1A5, empat([lengan(0, 280), palang(220, 80)]), [])
ANGKA[6] = (0xE1A6, [[(CX - 260, 430), ('c', CX - 150, 540, CX + 150, 540, CX + 260, 430)], L((CX - 260, 430), (CX - 200, 380)), L((CX + 260, 430), (CX + 200, 380)),
                     L((CX - 120, 470), (CX + 120, 470)), L((CX, 510), (CX, 190)), L((CX, 190), (CX - 90, 70)), L((CX, 190), (CX + 90, 70))], [])
ANGKA[7] = (0xE1A7, empat([lengan(68, 280), palang(150, 60), palang(230, 50)]) +
             [L((CX - 68, CY - 68), (CX + 68, CY - 68), (CX + 68, CY + 68), (CX - 68, CY + 68), (CX - 68, CY - 68)),
              L(kutub(55, 45), kutub(55, 225)), L(kutub(55, 135), kutub(55, 315))], [])
ANGKA[8] = (0xE1A8, [L((CX, 400), (CX, 200)), L((CX, 400), (CX - 150, 560)), L((CX, 400), (CX + 150, 560)),
                     busur(CX - 150, 590, 40, 200, 360, 10), busur(CX + 150, 590, 40, 180, 340, 10),
                     L((CX, 200), (CX - 150, 40)), L((CX, 200), (CX + 150, 40))], [])
ANGKA[9] = (0xE1A9, [lengan(0, 280, 0), lengan(0, 280, 180), lengan(0, 280, 90), L((CX, CY), (CX, 150)), L((CX, 150), (CX - 120, 30)), L((CX, 150), (CX + 120, 30))] +
             [palang(r, 50, a) for a in (0, 180) for r in (110, 190, 260)] + [palang(240, 60, 90)], [])
ANGKA[10] = (0xE1AA, [O(CX, CY, 62), lengan(62, 250, 90), lengan(62, 250, 270), palang(150, 110, 90), palang(150, 110, 270),
                      busur(CX + 140, CY, 350, 148, 212, 20), busur(CX - 140, CY, 350, -32, 32, 20),
                      busur(CX, CY - 150, 400, 68, 112, 20), busur(CX, CY + 150, 400, 248, 292, 20)] +
             [L((CX + sx * 150, CY + sy * 222), (CX + sx * 205, CY + sy * 262)) for sx in (-1, 1) for sy in (-1, 1)],
             [(CX, CY, 26)])


def gambar(g, jalur):
    pen = g.glyphPen()
    for gores in jalur:
        if not gores: continue
        x0, y0 = gores[0]; pen.moveTo((x0, y0))
        for t in gores[1:]:
            if t[0] == 'c': pen.curveTo((t[1], t[2]), (t[3], t[4]), (t[5], t[6]))
            else: pen.lineTo(t)
        pen.endPath()
    pen = None
    g.stroke('circular', TEBAL, 'round', 'round')
    g.removeOverlap()


def titik(g, x, y, r):
    pen = g.glyphPen(replace=False); k = r * 0.5523
    pen.moveTo((x, y + r)); pen.curveTo((x + k, y + r), (x + r, y + k), (x + r, y)); pen.curveTo((x + r, y - k), (x + k, y - r), (x, y - r))
    pen.curveTo((x - k, y - r), (x - r, y - k), (x - r, y)); pen.curveTo((x - r, y + k), (x - k, y + r), (x, y + r)); pen.closePath()
    pen = None


NAMA_ANGKA = ['nol', 'satu', 'dua', 'tiga', 'empat', 'lima', 'enam', 'tujuh', 'delapan', 'sembilan', 'sepuluh']
semua = [(k, 'af.' + n, j, t) for n, (k, j, t) in HURUF.items()] + [(k, 'af.' + NAMA_ANGKA[n], j, t) for n, (k, j, t) in ANGKA.items()]
for kode, nama, jalur, titik_ in semua:
    g = f.createChar(kode, nama)
    jalur = [j for j in jalur if j]
    if jalur: gambar(g, jalur)
    for x, y, r in titik_:
        titik(g, x, y, r)
    for poli in BIDANG.get(kode, []):
        pen = g.glyphPen(replace=False); pen.moveTo(poli[0])
        for q in poli[1:]: pen.lineTo(q)
        pen.closePath(); pen = None
    g.removeOverlap(); g.correctDirection()
    g.left_side_bearing = SISI; g.right_side_bearing = SISI

sp = f.createChar(0x20, 'space'); sp.width = 300
nb = f.createChar(0xA0, 'nbspace'); nb.width = 300

import json
json.dump({'%04X' % g.unicode: g.width for g in f.glyphs() if g.unicode > 0}, open(os.path.join(AKAR, '_alat', 'lebar.json'), 'w'))
os.makedirs(os.path.join(AKAR, 'fonts'), exist_ok=True)
f.generate(os.path.join(AKAR, 'fonts', 'Nunusaku-Regular.ttf'))
f.generate(os.path.join(AKAR, 'fonts', 'Nunusaku-Regular.woff2'))
print('selesai', len([g for g in f.glyphs() if g.isWorthOutputting()]), 'glif')
