# Bangun ~/alih-aksara-alifuru/dokumen/index.html dari halaman Dokumen Kawi
# Aksara Alifuru ditulis di Area Penggunaan Pribadi U+E180–U+E1AA dan ditampilkan dengan font Nunusaku
import os, re
SUMBER = os.path.join(os.path.dirname(__file__), '..', '..', 'alih-aksara-kawi', 'dokumen', 'index.html')
TUJUAN = os.path.join(os.path.dirname(__file__), '..', 'dokumen', 'index.html')
s = open(SUMBER, encoding='utf-8').read()
# Buang bagian khusus Kawi (pilihan ejaan dan koreksi ketikan) yang ditandai KAWI-EJAAN
s = re.sub(r'[ \t]*<!-- KAWI-EJAAN -->.*?<!-- /KAWI-EJAAN -->\n|[ \t]*/\* KAWI-EJAAN \*/.*?/\* /KAWI-EJAAN \*/\n', '', s, flags=re.S)

def rep(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, (c, a[:90])
    s = s.replace(a, b)

def potong(awal, akhir, baru):
    global s
    a = s.index(awal); z = s.index(akhir, a)
    s = s[:a] + baru + s[z:]

# ---------- Kepala ----------
rep('<title>Dokumen Aksara Kawi: Tulis dalam Latin, Jadi Aksara Kawi, Sisipkan Gambar, lalu Cetak</title>',
    '<title>Dokumen Aksara Alifuru: Tulis dalam Latin, Jadi Aksara Alifuru, Sisipkan Gambar, lalu Cetak</title>')
rep('<meta name="description" content="Buat dokumen dalam aksara Kawi (aksara Jawa Kuno) langsung di browser. Ketik huruf Latin dengan ejaan ilmiah atau ketikan mudah, aksaranya muncul otomatis lengkap dengan pasangan dan layar. Sisipkan gambar, cetak, atau simpan PDF. Gratis, dan dokumen hanya disimpan di perangkatmu.">',
    '<meta name="description" content="Buat dokumen dalam aksara Alifuru dari Maluku langsung di browser. Ketik huruf Latin, aksaranya muncul otomatis huruf demi huruf, lengkap dengan angka. Sisipkan gambar, cetak, atau simpan PDF. Gratis, dan dokumen hanya disimpan di perangkatmu.">')
rep('content="#ece4dc" media="(prefers-color-scheme: light)"', 'content="#e4ece9" media="(prefers-color-scheme: light)"')
rep('content="#1b1513" media="(prefers-color-scheme: dark)"', 'content="#0d1716" media="(prefers-color-scheme: dark)"')
rep('<link rel="preload" href="../fonts/NotoSansKawi-VF.woff2" as="font" type="font/woff2" crossorigin>',
    '<link rel="preload" href="../fonts/Nunusaku-Regular.woff2" as="font" type="font/woff2" crossorigin>')
rep("@font-face{font-family:'Aksara Kawi';src:url('../fonts/NotoSansKawi-VF.woff2') format('woff2');font-weight:100 900;font-display:swap;unicode-range:U+20,U+A0,U+200B-200D,U+25CC,U+11F00-11F5F}",
    "@font-face{font-family:'Aksara Alifuru';src:url('../fonts/Nunusaku-Regular.woff2') format('woff2');font-weight:400 700;font-display:swap;size-adjust:130%;unicode-range:U+E180-E1AA}")
# Palet biru laut Banda dari halaman alih aksara Alifuru
for a, b in [('--hero:light-dark(#ece4dc,#1b1513);--g1:light-dark(#cfa48a,#7d5444);', '--hero:light-dark(#e4ece9,#0d1716);--g1:light-dark(#8fbdb6,#2b5552);'),
             ('--aksen:light-dark(#a24e2a,#eaa27c);--aksen-ink:light-dark(#ffffff,#1d110c);', '--aksen:light-dark(#0c6a70,#6fcfc8);--aksen-ink:light-dark(#ffffff,#031c1d);'),
             ('--bg:light-dark(#f8f3ef,#15100e);--card:light-dark(#fffcf9,#1e1714);--ink:light-dark(#33231b,#f1e6df);', '--bg:light-dark(#f5f8f7,#0b1211);--card:light-dark(#ffffff,#121b1a);--ink:light-dark(#16201f,#e6efed);'),
             ('--soft:light-dark(#7a6458,#bba297);--line:light-dark(#ead9cf,#3b2c25);--hover:light-dark(#f5e9e1,#2b201b);', '--soft:light-dark(#566664,#a1b2af);--line:light-dark(#dde7e4,#263634);--hover:light-dark(#edf4f2,#182423);'),
             ('--aks:light-dark(#33231b,#f6ece6);', '--aks:light-dark(#16201f,#eef5f3);'),
             ('.hasil{overflow:auto;background:light-dark(#ebe3dc,#0d0907);', '.hasil{overflow:auto;background:light-dark(#e3ebe9,#070c0b);')]:
    rep(a, b)
s = s.replace('#2a1d16', '#16201f').replace('#c98a66', '#4fa9a3').replace('#d9bba8', '#b5d6d1').replace('#f6ede6', '#edf4f2').replace('#55443a', '#3f5553')
# Glif Nunusaku pendek: baris kertas bisa lebih rapat daripada Kawi
for a, b in [('.kertas p.aks-teks{font-size:var(--ukuran);line-height:2.25;', '.kertas p.aks-teks{font-size:var(--ukuran);line-height:2;'),
             ('.kertas .aks-daftar{font-size:var(--ukuran);line-height:2.25;', '.kertas .aks-daftar{font-size:var(--ukuran);line-height:2;')]:
    rep(a, b)

# ---------- Bilah dan alat tulis ----------
rep('<span class="aks" aria-hidden="true">𑼒</span><h1>Dokumen aksara Kawi</h1>', '<span class="aks" aria-hidden="true">\uE180</span><h1>Dokumen aksara Alifuru</h1>')
rep('title="Tulisan baku seperti di prasasti: kata disambung tanpa spasi"', 'title="Kata disambung tanpa spasi"')
rep('<div class="seg seg-mati" role="group" aria-label="Spasi antarkata">', '<div class="seg seg-mati" role="group" aria-label="Spasi antarkata" style="display:none">')
potong('      <div class="papan" id="papan"', '      <p class="catat">', '      <div class="papan" id="papan" hidden></div>\n')
potong('      <p class="catat">', '</p>',
       '      <p class="catat">Satu huruf Latin menjadi satu simbol Alifuru. Huruf c, q, v, x, z ditulis s, k, f, ks, j. Pilih kata lalu klik <b>B</b>, <i>I</i>, atau 🔗.')
rep('.papan button:hover{border-color:var(--aksen)}', '.papan button:hover{border-color:var(--aksen)}\n.papan button.tanda{font:500 13px var(--sans);padding:0 10px}')
rep('placeholder="Misalnya: Prasasti Canggal"', 'placeholder="Misalnya: Pela gandong"')

# ---------- Bantuan ----------
potong('    <h3>Menulis</h3>', '    <h3>Tebal, miring, ukuran, dan tautan</h3>', '''    <h3>Menulis</h3>
    <p>Ketik dalam huruf Latin di kolom <b>Tulis</b>. Hasilnya langsung tampil dalam aksara Alifuru di kertas. Klik bagian mana pun di kertas untuk menyuntingnya.</p>
    <ul>
      <li>Aksara Alifuru adalah alfabet: satu huruf Latin menjadi satu simbol, tanpa huruf besar-kecil: <i>Maluku</i> → <span class="aks" data-aks="Maluku"></span>.</li>
      <li>Huruf c, q, v, x, z tidak ada di tabel dan ditulis s, k, f, ks, j: <i>cinta</i> → <span class="aks" data-aks="cinta"></span>.</li>
      <li>Angka 0 sampai 9 punya simbol sendiri, dan bilangan 10 juga: <span class="aks" data-aks="10"></span>. Tanda baca tetap.</li>
    </ul>
''')
potong('    <h3>Menempel ke Word atau aplikasi lain</h3>', '  </div>\n</dialog>', '''    <h3>Menempel ke Word atau aplikasi lain</h3>
    <p><b>Dokumen → Salin teks aksara</b> menyalin teksnya dengan kode Area Penggunaan Pribadi, karena aksara Alifuru belum ada di Unicode. Di Word, pasang font <a href="../fonts/Nunusaku-Regular.ttf" download>Nunusaku</a> agar tampil sebagai aksara Alifuru; dengan font lain, teksnya tampil sebagai kotak. Untuk dikirim ke orang lain, PDF lebih aman.</p>
''')
rep('Nomornya otomatis ditulis dengan angka Kawi, misalnya <span class="aks" data-aks="1"></span>, <span class="aks" data-aks="2"></span>.',
    'Nomornya ditulis dengan angka Alifuru, misalnya <span class="aks" data-aks="1"></span>, <span class="aks" data-aks="2"></span>.')

# ---------- Skrip ----------
rep("  const { alihAksara, latinRapi } = window.AksaraKawi;", "  const { alihAksara, latinRapi } = window.AksaraAlifuru;")
rep("""  // tanpa memisahkan pasangan (sesudah penyambung U+11F42) atau layar (U+11F02) dari konsonannya
  const putus = t => t.replace(/(?<=[^\\s\\u{11F42}\\u{11F02}\\p{Nd}])(?=[\\p{Lo}\\p{Nd}])/gu, '\\u200B');""",
    """  // di antara huruf Alifuru (Area Penggunaan Pribadi)
  const putus = t => t.replace(/(?<=[^\\s])(?=\\p{Co})/gu, '\\u200B');""")
rep("  const SETELAN = { spasi: false, ukuran: 18, rata: 'kiri', latin: false };", "  const SETELAN = { spasi: true, ukuran: 18, rata: 'kiri', latin: false };")
rep("  const aks = t => { const h = alihAksara(t, { pasangan: true, spasi: !!dok.setelan.spasi }); return garis(dok.setelan.spasi ? h : putus(h)); };",
    "  const aks = t => { const h = alihAksara(t, { spasi: !!dok.setelan.spasi }); return garis(dok.setelan.spasi ? h : putus(h)); };")
rep("""      { id: idBaru(), jenis: 'judul', teks: 'Swasti śrī' },
      { id: idBaru(), jenis: 'paragraf', teks: 'Bhinnêka tunggal ika tan hana dharma mangrwa.' },
      { id: idBaru(), jenis: 'paragraf', teks: 'Ini contoh dokumen dalam aksara Kawi. Tulis dengan huruf Latin, aksaranya langsung muncul. Angka juga otomatis, misalnya tahun 1948 Śaka.' },""",
    """      { id: idBaru(), jenis: 'judul', teks: 'Pela gandong' },
      { id: idBaru(), jenis: 'paragraf', teks: 'Ale rasa beta rasa. Sagu salempeng dipatah dua.' },
      { id: idBaru(), jenis: 'paragraf', teks: 'Ini contoh dokumen dalam aksara Alifuru. Tulis dengan huruf Latin, aksaranya langsung muncul huruf demi huruf.' },""")
rep("pesan('Teks aksara disalin. Di Word, pakai font Noto Sans Kawi agar tampil benar.');", "pesan('Teks aksara disalin. Di Word, pakai font Nunusaku agar tampil sebagai aksara Alifuru.');")
rep("const A = window.AksaraKawi;", "const A = window.AksaraAlifuru;")
rep("el.textContent = A.alihAksara(el.dataset.aks, { pasangan: true, spasi: false }); el.lang = 'kaw-Kawi';",
    "el.textContent = A.alihAksara(el.dataset.aks); el.lang = 'id-Qaaa';")

rep("    const A = x => alihAksara(x, { pasangan: true, spasi: !!dok.setelan.spasi });", "    const A = x => alihAksara(x, { spasi: !!dok.setelan.spasi });")

# ---------- Penggantian umum ----------
s = s.replace("'Aksara Kawi','Noto Sans Kawi'", "'Aksara Alifuru'")
s = s.replace(' (aksara Jawa Kuno)', '')
s = s.replace('beraksara Kawi', 'beraksara Alifuru').replace('angka Kawi', 'angka Alifuru')
s = s.replace('Alih aksara Kawi', 'Alih aksara Alifuru').replace('aksara Kawi', 'aksara Alifuru').replace('Aksara Kawi', 'Aksara Alifuru')
s = s.replace('/kawi/', '/alifuru/').replace('aksara-kawi', 'aksara-alifuru').replace('dokumen-kawi', 'dokumen-alifuru')
s = s.replace('kaw-Kawi', 'id-Qaaa').replace('kaw-Latn', 'id').replace('"inLanguage": ["id", "kaw"]', '"inLanguage": ["id"]')

sisa = re.findall(r'.{0,50}(?:Kawi|kawi|[\U00011F00-\U00011F5F]|prasasti|Śaka|ejaan ilmiah|pasangan).{0,30}', s)
assert not sisa, sisa
os.makedirs(os.path.dirname(TUJUAN), exist_ok=True)
open(TUJUAN, 'w', encoding='utf-8').write(s)
print('selesai', len(s))

# Fitur bersama (urungkan, pengaturan halaman, seret blok, cari, tanpa internet): berkas yang sama dengan Dokumen Kawi
import shutil
for nama in ('fitur.js', 'sw.js'):
    shutil.copy(os.path.join(os.path.dirname(SUMBER), nama), os.path.join(os.path.dirname(TUJUAN), nama))
import versi
versi.pasang()
