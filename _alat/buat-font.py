# Membuat font "Nunusaku" untuk aksara Alifuru dari Maluku (Seram).
# Aksara ini belum ada di Unicode. Huruf disimpan di Private Use Area U+E180–U+E194 dan angka di U+E1A0–U+E1AA
# (tidak bertabrakan dengan Tambo Alam U+E000, Adil Talino U+E100–U+E12F, dan Lut Tawar U+E140–U+E15F).
# Bentuk huruf DIJIPLAK apa adanya dari tabel "ALIFURU" yang beredar luas (versi merah): 21 huruf
# A B D E F G H I J K L M N O P R S T U W Y dan angka 0 sampai 10. Tiap glyph dipotong dari gambar tabel,
# diperbesar, lalu dijiplak menjadi vektor dengan potrace (_alat/jiplak.py → _alat/jiplak/*.svg).
# Ukuran dan letak tegak tiap glyph mengikuti tabel: satu skala untuk semua glyph, pusat tiap baris tabel = tinggi 300.
# Nama font diambil dari Nunusaku, gunung asal-usul dalam cerita lisan orang Alifuru di Pulau Seram.
# Jalankan: fontforge -lang=py -script _alat/buat-font.py
import fontforge, os, json, statistics

AKAR = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
JIPLAK = os.path.join(AKAR, '_alat', 'jiplak')
K = 12.0          # satuan font per piksel gambar tabel (huruf ±50 px → ±600 satuan)
SISI = 50
TENGAH = 300

f = fontforge.font()
f.encoding = 'UnicodeFull'
f.fontname, f.familyname, f.fullname = 'Nunusaku-Regular', 'Nunusaku', 'Nunusaku Regular'
f.copyright = 'Copyright 2026 Mahesa Muhammad Elba. Licensed under the SIL Open Font License 1.1.'
f.version = '0.3'
f.em = 1000
f.ascent, f.descent = 800, 200
f.os2_winascent, f.os2_windescent = 900, 260
f.hhea_ascent, f.hhea_descent = 900, -260
f.os2_typoascent, f.os2_typodescent, f.os2_typolinegap = 800, -200, 0

kotak = json.load(open(os.path.join(JIPLAK, 'kotak.json')))['glif']
# pusat tiap baris tabel = median pusat tegak glyph di baris itu
baris = {}
for n, v in kotak.items():
    baris.setdefault(tuple(v['baris']), []).append((v['tinta'][1] + v['tinta'][3]) / 2)
pusat = {b: statistics.median(c) for b, c in baris.items()}

HURUF = 'ABDEFGHIJKLMNOPRSTUWY'
NAMA_ANGKA = ['nol', 'satu', 'dua', 'tiga', 'empat', 'lima', 'enam', 'tujuh', 'delapan', 'sembilan', 'sepuluh']
semua = [(0xE180 + i, 'af.' + h.lower(), h) for i, h in enumerate(HURUF)] + [(0xE1A0 + i, 'af.' + NAMA_ANGKA[i], str(i)) for i in range(11)]
for kode, nama, berkas in semua:
    v = kotak[berkas]; x0, y0, x1, y1 = v['tinta']; c = pusat[tuple(v['baris'])]
    g = f.createChar(kode, nama)
    g.importOutlines(os.path.join(JIPLAK, berkas + '.svg'))
    g.removeOverlap(); g.correctDirection()
    # pindahkan kotak hasil impor tepat ke kotak tinta tabel (skala K)
    bx0, by0, bx1, by1 = g.boundingBox()
    tx0, tx1 = SISI, SISI + (x1 - x0) * K
    ty0, ty1 = TENGAH - (y1 - c) * K, TENGAH - (y0 - c) * K
    sx, sy = (tx1 - tx0) / (bx1 - bx0), (ty1 - ty0) / (by1 - by0)
    g.transform((sx, 0, 0, sy, tx0 - bx0 * sx, ty0 - by0 * sy))
    g.round(); g.addExtrema(); g.round()
    g.width = int(round(tx1 + SISI))

sp = f.createChar(0x20, 'space'); sp.width = 300
nb = f.createChar(0xA0, 'nbspace'); nb.width = 300

json.dump({'%04X' % g.unicode: g.width for g in f.glyphs() if g.unicode > 0}, open(os.path.join(AKAR, '_alat', 'lebar.json'), 'w'))
os.makedirs(os.path.join(AKAR, 'fonts'), exist_ok=True)
f.generate(os.path.join(AKAR, 'fonts', 'Nunusaku-Regular.ttf'))
f.generate(os.path.join(AKAR, 'fonts', 'Nunusaku-Regular.woff2'))
print('selesai', len([g for g in f.glyphs() if g.isWorthOutputting()]), 'glif')
