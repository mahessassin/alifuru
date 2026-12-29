# Bangun ~/alih-aksara-alifuru/index.html dari halaman Jawa (mengikuti buat-gayo.py)
# Aksara Alifuru belum ada di Unicode: ditulis di Area Penggunaan Pribadi U+E180–U+E194 (angka U+E1A0–U+E1AA)
# dan ditampilkan dengan font Nunusaku.
import json, re, subprocess, html, os, math

SUMBER = os.path.join(os.path.dirname(__file__), '..', '..', 'alih-aksara-jawa', 'index.html')
TUJUAN = os.path.join(os.path.dirname(__file__), '..', 'index.html')
MESIN = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'transliterasi.js'))
LEBAR = json.load(open(os.path.join(os.path.dirname(__file__), 'lebar.json')))
s = open(SUMBER).read()
s = re.sub(r'((?:fonts/[\w.-]+\.woff2|transliterasi\.js))\?v=[0-9a-f]+', r'\1', s)   # buang penanda versi halaman Jawa (versi.py menambahkan milik sendiri)
# Buang bagian khusus Jawa (pangrangkep, tanda hiasan) yang ditandai JAWA-SAJA
s = re.sub(r'(?m)^[ \t]*(?:<!-- JAWA-SAJA -->.*?<!-- /JAWA-SAJA -->|/\* JAWA-SAJA \*/.*?/\* /JAWA-SAJA \*/)\n|<!-- JAWA-SAJA -->.*?<!-- /JAWA-SAJA -->|/\* JAWA-SAJA \*/.*?/\* /JAWA-SAJA \*/', '', s, flags=re.S)

def af(*teks):
    js = 'const K=require(%s);console.log(JSON.stringify(%s.map(t=>K.alihAksara(t))))' % (json.dumps(MESIN), json.dumps(list(teks)))
    return json.loads(subprocess.check_output(['node', '-e', js]))

def rep(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, (c, a[:120])
    s = s.replace(a, b)

def potong(awal, akhir, baru, ikut_akhir=True):
    """Ganti dari awal sampai akhir (akhir ikut diganti bila ikut_akhir)."""
    global s
    i = s.index(awal); j = s.index(akhir, i)
    if ikut_akhir: j += len(akhir)
    s = s[:i] + baru + s[j:]

def lebar_em(t):
    return sum(LEBAR.get('%04X' % ord(c), 600) for c in t) / 1000

(SALAM, JUDUL, TERIMA, KATA_A, HURUF_A, ANGKA_A, SERAPAN_A, TANYA_A, GAMBAR_A) = af(
    'Salam', 'Alifuru', 'Danke', 'Maluku', 'Huruf', 'Angka', 'Serapan', 'Tanya jawab', 'Gambar')
C_MALUKU, C_SERAM, C_CINTA, C_ZAMAN, C_2026, C_10, C_SAGU = af(
    'Maluku', 'Seram', 'cinta', 'zaman', '2026', '10', 'Sagu salempeng dipatah dua')
KA = '\uE180'   # huruf a, ikon merek
LANG = 'id-Qaaa'
LANG_LATN = 'id'
AKSEN, AKSEN_GELAP = '#0c6a70', '#6fcfc8'

# ---------------- Kepala dokumen ----------------
DESK = 'Ubah tulisan Latin ke aksara Alifuru dari Maluku secara langsung, huruf demi huruf, lengkap dengan angka dan uraian tiap huruf. Bisa sebaliknya, dan bisa dijadikan gambar. Gratis.'
DESK_LAMA = 'Ubah tulisan Latin ke aksara Jawa (hanacaraka) secara langsung, lengkap dengan pasangan, sandhangan, dan uraian tiap suku kata. Bisa sebaliknya, dan bisa dijadikan gambar. Gratis.'
s = s.replace(DESK_LAMA, DESK)
s = s.replace('Alih aksara Jawa · © 2026', 'Alih aksara Alifuru · © 2026')
rep('<title>Alih Aksara Jawa Online: Latin ke Aksara Jawa (Hanacaraka) dan Sebaliknya</title>',
    '<title>Alih Aksara Alifuru Online: Latin ke Aksara Alifuru (Maluku) dan Sebaliknya</title>')
s = s.replace('Alih Aksara Jawa: Latin ⇄ aksara Jawa dengan pasangan', 'Alih Aksara Alifuru: Latin ⇄ aksara Alifuru dari Maluku')
s = s.replace('https://aksara.terus.in/jawa', 'https://aksara.terus.in/alifuru')
s = s.replace("'aksara.terus.in/jawa'", "'aksara.terus.in/alifuru'")
s = s.replace('aksara-jawa.png', 'aksara-alifuru.png')
rep('content="#efe5d6" media', 'content="#e4ece9" media')
rep('content="#1e1712" media', 'content="#0d1716" media')
rep('content="Alih aksara Jawa: tulisan ꦲꦏ꧀ꦱꦫ ꦗꦮ dan gambar keris"', 'content="Alih aksara Alifuru: tulisan aksara Alifuru pada salawaku, perisai Maluku"')
rep('<link rel="preload" href="fonts/NotoSansJavanese-Regular.woff2"', '<link rel="preload" href="fonts/Nunusaku-Regular.woff2"')
potong('<meta name="claude:search" content="', '">',
       '<meta name="claude:search" content="Alat alih aksara Latin ke aksara Alifuru dari Maluku dan sebaliknya. Aksara Alifuru adalah alfabet 21 huruf dan angka 0 sampai 10 yang bentuknya diambil dari ragam hias orang Alifuru di Pulau Seram; asal-usulnya masih diperdebatkan. Aksara ini belum ada di Unicode, jadi ditulis di Area Penggunaan Pribadi dan ditampilkan dengan font Nunusaku buatan sendiri. Ada uraian tiap huruf, editor gambar, serta kata-kata budaya Maluku. Tampilannya berwarna biru laut Banda, dengan salawaku bertatah kerang bertulis aksara Alifuru yang bergoyang mengikuti tetikus.">')
potong("@font-face{font-family:'Aksara Jawa';src:url('fonts/NotoSansJavanese-Regular.woff2')", "U+A980-A9DF}\n@font-face{font-family:'Aksara Jawa';src:url('fonts/NotoSansJavanese-Bold.woff2') format('woff2');font-weight:551 700;font-display:swap;unicode-range:U+20,U+A0,U+200C,U+200D,U+25CC,U+A980-A9DF}",
       "@font-face{font-family:'Aksara Alifuru';src:url('fonts/Nunusaku-Regular.woff2') format('woff2');font-weight:400 700;font-display:swap;size-adjust:130%;unicode-range:U+E180-E1AA}")
s = s.replace("'Aksara Jawa','Noto Sans Javanese'", "'Aksara Alifuru'")
s = s.replace('"Aksara Jawa"', '"Aksara Alifuru"')

# Palet: biru laut Banda, pasir pantai, hitam kayu salawaku, dan merah kain berang cakalele
potong(' --hero:light-dark(#efe5d6,#1e1712);', ' --aks:light-dark(#3a2717,#f5ede3);',
       ' --hero:light-dark(#e4ece9,#0d1716);--g1:light-dark(#8fbdb6,#2b5552);--g2:light-dark(#acd0ca,#234845);--g3:light-dark(#c8e0dc,#1b3a38);--g4:light-dark(#dcebe8,#142b29);\n'
       f' --aksen:light-dark({AKSEN},{AKSEN_GELAP});\n'
       ' --lempeng-garis:light-dark(#1b1512,#6a5d55);--lempeng-isi:light-dark(#241a15,#120d0b);--kilau:light-dark(#ffffff,#f1f7f4);--bulan:light-dark(#f5f8f6,#152321);--aksen-ink:light-dark(#ffffff,#031c1d);\n'
       ' --kayu:light-dark(#5a3a24,#7a5238);--kain-tinta:#f5f1e6;\n'
       ' --bg:light-dark(#f5f8f7,#0b1211);--card:light-dark(#ffffff,#121b1a);--ink:light-dark(#16201f,#e6efed);\n'
       ' --soft:light-dark(#566664,#a1b2af);--line:light-dark(#dde7e4,#263634);--hover:light-dark(#edf4f2,#182423);\n'
       ' --aks:light-dark(#16201f,#eef5f3);')
for a, b in [('#3a2717', '#16201f'), ('%233a2717', '%2316201f'), ('#8b5a2b', AKSEN), ('#e0b787', AKSEN_GELAP),
             ('#6e4520', '#1b1512'), ('#f8f1e6', '#f3f7f6')]:
    s = s.replace(a, b)
rep("soga: ['#ecd7b8', '#cfa676']", "pasir: ['#ece4d2', '#cdbb92']")
rep("sogan: ['#5a3518', '#26140a']", "laut: ['#14504f', '#082826']")
s = s.replace(f"['{AKSEN}', 'soga']", f"['{AKSEN}', 'biru laut Banda']").replace("['#16201f', 'cokelat sogan']", "['#16201f', 'hitam salawaku']")

# ---------------- Hero: salawaku bertatah kerang bertulis aksara Alifuru ----------------
BILAH = re.search(r'<path id="bilah" d="([^"]+)"', s).group(1)
s = s.replace('.keris-svg', '.lempeng-svg').replace('--keris-garis', '--lempeng-garis').replace('--keris-isi', '--lempeng-isi')
rep('#keris{pointer-events:auto;cursor:pointer;transform-box:view-box;transform-origin:262px 570px}',
    '#lempeng{pointer-events:auto;cursor:pointer;transform-box:view-box;transform-origin:262px 700px}\n'
    '.lempeng-svg text{font-family:\'Aksara Alifuru\',sans-serif;fill:var(--kain-tinta)}')
rep('.lempeng-svg{right:max(4vw,8px);top:clamp(90px,10vw,120px);height:calc(100% - clamp(210px,20vw,240px));width:auto;max-width:48vw}',
    '.lempeng-svg{right:max(3vw,8px);top:clamp(90px,10vw,120px);height:calc(100% - clamp(210px,20vw,240px));width:auto;max-width:50vw}')
rep('  .lempeng-svg{display:block;opacity:1;top:54px;right:-4px;height:196px;width:auto;max-width:none}',
    '  .lempeng-svg{display:block;opacity:1;top:52px;right:-18px;height:200px;width:auto;max-width:none}')

# Salawaku: perisai kayu yang panjang dan ramping, pinggangnya menyempit, dihias tatahan kerang putih.
# Huruf Alifuru ditatah tegak dari atas ke bawah: A L I F U R U.
HURUF_TEGAK = af('ALIFURU')[0]
Y_HURUF = [168 + i * 74 for i in range(len(HURUF_TEGAK))]
TEPI = ('M190,140 Q190,84 262,74 Q334,84 334,140 C322,270 314,340 314,402 C314,464 322,534 334,664 '
        'Q334,720 262,730 Q190,720 190,664 C202,534 210,464 210,402 C210,340 202,270 190,140 Z')
MERAH, PUTIH, EMAS = '#c2362b', '#f5f1e6', '#d9a441'
tulisan = ''.join(f'<text x="262" y="{y + 22}" text-anchor="middle" font-size="46">{h}</text>' for h, y in zip(HURUF_TEGAK, Y_HURUF))
def ketupat(cx, cy, r, warna=PUTIH):
    return f'<path d="M{cx},{cy - r} L{cx + r * .62:.1f},{cy} L{cx},{cy + r} L{cx - r * .62:.1f},{cy} Z" fill="{warna}"/>'
def lebar_di(y):
    """Kira-kira setengah lebar salawaku pada ketinggian y (untuk menaruh tatahan di dekat tepi)."""
    t = abs(y - 402) / 290
    return 50 + 22 * t ** 1.6
tatahan = ''.join(ketupat(262 + sisi * (lebar_di(y) - 14), y, 6) for y in range(150, 670, 26) for sisi in (-1, 1))
pita = (f'<path d="M196,118 Q262,96 328,118 L330,132 Q262,110 194,132 Z" fill="{MERAH}"/>'
        f'<path d="M194,676 Q262,698 330,676 L332,690 Q262,712 192,690 Z" fill="{MERAH}"/>'
        f'<circle cx="262" cy="98" r="9" fill="{PUTIH}"/><circle cx="262" cy="708" r="9" fill="{PUTIH}"/>'
        + ketupat(262, 140, 11, EMAS) + ketupat(262, 666, 11, EMAS))
bulu_merah = ''.join(f'<path d="M262,74 Q{262 + d * 1.4},{40 - abs(d) * .2} {262 + d * 2.2},{22 + abs(d) * .3}" stroke="{MERAH}" stroke-width="5" fill="none" stroke-linecap="round"/>'
                     for d in (-30, -15, 0, 15, 30))
PUSTAKA = f'''  <svg class="lempeng-svg" viewBox="0 0 520 780" aria-hidden="true">
    <defs>
      <linearGradient id="kilau" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="140" y2="70" gradientTransform="translate(230 80)">
        <stop offset="0" style="stop-color:var(--kilau)" stop-opacity="0"/>
        <stop offset=".42" style="stop-color:var(--kilau)" stop-opacity="0"/>
        <stop offset=".5" style="stop-color:var(--kilau)" stop-opacity=".35"/>
        <stop offset=".58" style="stop-color:var(--kilau)" stop-opacity="0"/>
        <stop offset="1" style="stop-color:var(--kilau)" stop-opacity="0"/>
      </linearGradient>
      <clipPath id="atap-klip"><path d="{TEPI}"/></clipPath>
      <!-- Bilah keris, dipakai pola "Keris" di editor gambar -->
      <path id="bilah" d="{BILAH}"/>
    </defs>
    <g class="lapis" data-d=".25"><circle cx="262" cy="380" r="236" fill="var(--bulan)"/></g>
    <g class="lapis" data-d=".6" fill="none" stroke="var(--g1)" stroke-width="1.5" stroke-linecap="round" opacity=".8">
      <!-- Ombak Laut Banda di kaki salawaku -->
      <path d="M-40,706 C40,692 90,716 160,704 S280,690 340,704 S460,716 560,704"/>
      <path d="M20,736 C90,726 140,744 210,734 S330,722 400,734 S500,744 580,734"/>
      <path d="M-40,190 C40,176 90,202 160,190 S280,176 340,190"/>
    </g>
    <g class="lapis" data-d="1">
      <!-- Salawaku, perisai cakalele dari Maluku: kayu hitam bertatah kerang putih, berpita merah.
           Tulisannya dalam aksara Alifuru, dari atas ke bawah: A L I F U R U. -->
      <g id="lempeng" role="presentation">
        <path d="{TEPI}" fill="var(--lempeng-isi)" stroke="var(--kayu)" stroke-width="4"/>
        <path d="{TEPI}" fill="none" stroke="{EMAS}" stroke-width="1.4" stroke-dasharray="3 6" opacity=".7" transform="translate(262 402) scale(.9 .95) translate(-262 -402)"/>
        {pita}{tatahan}
        <g clip-path="url(#atap-klip)">{tulisan}
          <rect x="180" y="60" width="164" height="690" fill="url(#kilau)" opacity=".9"/>
        </g>
      </g>
    </g>
  </svg>
'''
potong('  <svg class="keris-svg" viewBox="0 0 520 820" aria-hidden="true">', '  <svg class="gunung"', PUSTAKA + '  <svg class="gunung"')

# Interaksi hero
rep("  // Hero: keris memiring dan berkilau mengikuti tetikus, kabut dan bulan bergeser (paralaks)",
    "  // Hero: salawaku memiring dan berkilau mengikuti tetikus, kabut dan bulan bergeser (paralaks)")
rep("  const keris = document.getElementById('keris');", "  const keris = document.getElementById('lempeng');")
rep("  // Klik keris: kilau menyapu bilah dari pangkal ke ujung", "  // Klik salawaku: kilau menyapu dari atas ke bawah")
rep("keris.style.transform = `rotate(${(cx * 6).toFixed(2)}deg)`;", "keris.style.transform = `rotate(${(cx * 4).toFixed(2)}deg)`;")
rep("sapu = (1 - (1 - p) ** 3) * 460;", "sapu = -60 + (1 - (1 - p) ** 3) * 720;")
rep("    l.value = 'Aksara Jawa';", "    l.value = 'Alifuru';")

# Nav dan judul
rep('<li class="basa"><a href="../sunda/" title="Alih aksara Sunda">Aksara Sunda</a></li>',
    '<li class="basa"><a href="../gayo/" title="Alih aksara Gayo">Aksara Gayo</a></li>')
rep('<a class="merek" href="#alat"><span class="aks" aria-hidden="true">ꦗ</span>Alih aksara Jawa</a>',
    f'<a class="merek" href="#alat"><span class="aks" aria-hidden="true">{KA}</span>Alih aksara Alifuru</a>')
rep('<li class="teks"><a href="#paribasan">Paribasan</a></li>', '<li class="teks"><a href="#kata-maluku">Kata Maluku</a></li>')
rep('<p class="salam"><span class="aks" lang="jv-Java">ꦱꦸꦒꦼꦁ ꦫꦮꦸꦃ</span> Sugeng rawuh</p>',
    f'<p class="salam"><span class="aks" lang="{LANG}">{SALAM}</span> Salam</p>')
rep('<h1>Alih aksara <i>Jawa</i></h1>', '<h1>Alih aksara <i>Alifuru</i></h1>')
rep('<a href="#paribasan">Paribasan</a><a href="#huruf">Huruf</a><a href="#tanya">Tanya jawab</a><a class="ganti-basa" href="../sunda/">Aksara Sunda</a>',
    '<a href="#kata-maluku">Kata Maluku</a><a href="#huruf">Huruf</a><a href="#tanya">Tanya jawab</a><a class="ganti-basa" href="../gayo/">Aksara Gayo</a>')
rep('<p class="lead">Ketik dalam huruf Latin, aksara Jawa langsung muncul, lengkap dengan pasangan dan sandhangan. Bisa juga sebaliknya, dari aksara ke Latin.</p>',
    '<p class="lead">Aksara Alifuru dari Maluku, dengan huruf yang diambil dari ragam hias orang Alifuru di Pulau Seram. Ketik dalam huruf Latin, aksaranya langsung muncul, huruf demi huruf. <a href="#belum-unicode">Belum ada di Unicode</a>, jadi tulisannya hanya tampil dengan font Nunusaku buatan situs ini.</p>')
seg = json.loads(subprocess.check_output(['node', '-e', 'const K=require(%s);console.log(JSON.stringify(K.analisis("Alifuru").map(s=>[s.a,s.l])))' % json.dumps(MESIN)]))
spans = ''.join(f'<span data-l="{l}">{a}</span>' if l.strip() else ' ' for a, l in seg)
potong('<button type="button" class="hero-aks aks" id="hero-aks" aria-label="Tulis Aksara Jawa di kotak Latin">', '</button>',
       f'<button type="button" class="hero-aks aks" id="hero-aks" aria-label="Tulis Alifuru di kotak Latin">{spans}</button>')

# ---------------- Alat ----------------
potong('<button type="button" id="tik-swara-hp"', '</button>', '')
potong('        <button type="button" id="tik-swara"', '</button>\n', '')
rep('''<textarea id="latin" spellcheck="false" autocomplete="off">Sugeng rawuh ing tanah Jawa.
Alon-alon waton kelakon.</textarea>''',
    '''<textarea id="latin" spellcheck="false" autocomplete="off">Ale rasa beta rasa.
Sagu salempeng dipatah dua.</textarea>''')
rep('<button type="button" id="pb-acak" class="hanya-maju">Paribasan acak</button>', '<button type="button" id="pb-acak" class="hanya-maju">Kata acak</button>')
potong('      <p class="cat hanya-balik">Tempel tulisan aksara Jawa di sini.', '</p>\n      <p class="cat hanya-maju">',
       '      <p class="cat hanya-balik">Tempel tulisan aksara Alifuru yang disalin dari situs ini. Awal kalimat otomatis diberi huruf kapital.</p>\n      <p class="cat hanya-maju">')
potong('<p class="cat hanya-maju">e = pepet', '</p>',
       f'<p class="cat hanya-maju">Aksara Alifuru adalah alfabet: satu huruf Latin ditulis dengan satu simbol, tanpa huruf besar-kecil. '
       f'Bunyi ng dan ny ditulis dengan dua huruf. Huruf c, q, v, x, z tidak ada dan di sini ditulis s, k, f, ks, j: <b>cinta</b> → <span class="aks">{C_CINTA}</span>. '
       f'Angka 0 sampai 9 punya simbol sendiri, begitu pula bilangan <b>10</b> → <span class="aks">{C_10}</span>. Tanda baca tetap.</p>')
rep('<span id="lbl-kanan">Aksara Jawa</span> <span class="aks hanya-maju" aria-hidden="true">ꦲꦏ꧀ꦱꦫ ꦗꦮ</span>',
    f'<span id="lbl-kanan">Aksara Alifuru</span> <span class="aks hanya-maju" aria-hidden="true">{JUDUL}</span>')
rep('<div class="seg hanya-maju" role="group" aria-label="Spasi antarkata">', '<div class="seg hanya-maju" role="group" aria-label="Spasi antarkata" style="display:none">')
rep('<div class="seg" role="group" aria-label="Spasi antarkata" id="g-spasi-baris">', '<div class="seg" role="group" aria-label="Spasi antarkata" id="g-spasi-baris" style="display:none">')
rep('<div id="hasil" class="aks" lang="jv-Java" aria-live="polite"></div>', f'<div id="hasil" class="aks" lang="{LANG}" aria-live="polite"></div>')
rep('<p><b>Mau menulis aksara Jawa di aplikasi lain?</b> Pasang font aksara Jawa, misalnya Noto Sans Javanese, agar pasangannya tampil seperti di sini. Untuk WhatsApp atau Instagram, jadikan gambar saja.</p>\n        <a class="sekunder" href="https://fonts.google.com/noto/specimen/Noto+Sans+Javanese">Font Noto</a>',
    '<p><b>Mau menulis aksara Alifuru di aplikasi lain?</b> Aksara ini belum ada di Unicode, jadi teks yang disalin hanya tampil bila font Nunusaku terpasang; tanpa font itu tampil kotak-kotak. Untuk WhatsApp atau Instagram, jadikan gambar saja.</p>\n        <a class="sekunder" href="fonts/Nunusaku-Regular.ttf" download>Unduh font Nunusaku</a>')
rep("#tik-swara .aks{font-size:18px;line-height:1;margin-left:2px;color:var(--aksen)}\n", '')
rep(".swara-cepat{font-family:'Aksara Alifuru',sans-serif!important}\n", '')
rep('  #tik-e,#tik-swara,#hapus{display:none}\n  .swara-cepat{min-width:44px;padding:0 8px;font-size:18px}\n', '  #hapus{display:none}\n')
s = s.replace('Sorot atau sentuh suku kata untuk melihat cara membacanya.', 'Sorot atau sentuh huruf untuk melihat cara membacanya.')

# Skrip alat
rep("  const { alihAksara, analisis, balik, NGLEGENA } = window.AksaraJawa;",
    "  const { alihAksara, analisis, balik, HURUF, ANGKA, ABJAD, SERAPAN } = window.AksaraAlifuru;")
s = s.replace("'aksj-'", "'aksaf-'")
rep("encodeURIComponent('Alih aksara Jawa')", "encodeURIComponent('Alih aksara Alifuru')")
rep("$('lbl-kiri').textContent = a === 'maju' ? 'Tulisan Latin' : 'Aksara Jawa';", "$('lbl-kiri').textContent = a === 'maju' ? 'Tulisan Latin' : 'Aksara Alifuru';")
rep("$('lbl-kanan').textContent = a === 'maju' ? 'Aksara Jawa' : 'Tulisan Latin';", "$('lbl-kanan').textContent = a === 'maju' ? 'Aksara Alifuru' : 'Tulisan Latin';")
rep("    hasil.lang = a === 'maju' ? 'jv-Java' : 'jv';\n    latin.lang = a === 'maju' ? 'jv' : 'jv-Java';",
    f"    hasil.lang = a === 'maju' ? '{LANG}' : '{LANG_LATN}';\n    latin.lang = a === 'maju' ? '{LANG_LATN}' : '{LANG}';")
rep("  const CONTOH = ['Sugeng énjing', 'Yogyakarta', 'Surakarta', 'Semarang', 'sastra', 'kraton', 'Indonésia', 'Ajining dhiri dumunung ana ing lathi'];",
    "  const CONTOH = ['Maluku', 'Seram', 'Masohi', 'Ambon', 'Nunusaku', 'Cakalele', 'Salawaku', 'Pela gandong', 'Baileo', 'Papeda', 'Kapata'];")
rep("  setSpasi(ambil('spasi') === 'ya');", "  setSpasi(true);")

HURUF_JS = r'''  const tile = (aks, lat, nama, sisipan = lat) =>
    `<button type="button" class="tile" data-s="${sisipan}"><span class="aks">${aks}</span><b>${lat}</b>${nama ? `<small>${nama}</small>` : ''}</button>`;
  $('g-wyanjana').innerHTML = ABJAD.map(l => tile(HURUF[l], l.toUpperCase(), '', l)).join('');
  $('g-ngimbang').innerHTML = Object.keys(ANGKA).map(n => tile(ANGKA[n], n, '')).join('');
  $('g-sandhangan').innerHTML = Object.entries(SERAPAN).map(([l, g]) => tile([...g].map(h => HURUF[h]).join(''), l.toUpperCase(), `ditulis ${g}`, l)).join('');
  document.querySelector('.ref').addEventListener('click', e => {
    const b = e.target.closest('.tile'); if (!b || !b.dataset.s) return;
    sisip(b.dataset.s);
  });
'''
potong("  const SANDHANGAN = [['ꦏꦶ', 'ki', 'wulu']", "    sisip((b.closest('#g-swara, #g-murda') ? '^' : '') + b.dataset.s);\n  });\n", HURUF_JS)
rep("$('status').textContent = arah === 'maju' ? 'Tersalin. Pasang font aksara Jawa agar pasangan tampil, atau pakai Buat gambar.' : 'Tersalin';",
    "$('status').textContent = arah === 'maju' ? 'Tersalin. Teks tampil sebagai aksara Alifuru hanya bila font Nunusaku terpasang, atau pakai Buat gambar.' : 'Tersalin';")
potong("  // Aksara gedhé:", "  // Tombol é di atas kotak", "  // Tombol é di atas kotak")

# ---------------- Kata-kata Maluku (pengganti paribasan) ----------------
KATA_DATA = [
    {'l': 'Ale rasa beta rasa', 'a': 'Ungkapan Maluku: "kamu rasa, saya rasa". Susah dan senang orang lain ikut dirasakan, semangat yang sama dengan pela gandong.',
     's': 'Ungkapan'},
    {'l': 'Cakalele', 'a': 'Tari perang Maluku. Penari laki-laki berpakaian merah membawa parang di tangan kanan dan salawaku di tangan kiri, bergerak lincah diiringi tifa dan gong.',
     's': 'Tari'},
    {'l': 'Salawaku', 'a': 'Perisai kayu Maluku yang panjang dan ramping, dihias tatahan kerang atau logam. Salawaku dipakai bersama parang dalam tari cakalele.',
     's': 'Perisai'},
    {'l': 'Pela gandong', 'a': 'Ikatan persaudaraan antara dua negeri (desa adat) atau lebih di Maluku, sering lintas agama. Negeri yang ber-pela saling membantu seperti saudara kandung.',
     's': 'Adat'},
    {'l': 'Nunusaku', 'a': 'Tempat asal-usul dalam cerita lisan orang Alifuru di Pulau Seram, tempat tiga sungai, Eti, Tala, dan Sapalewa, bermula. Font aksara Alifuru di situs ini dinamai dari Nunusaku.',
     's': 'Cerita asal-usul'},
    {'l': 'Sagu salempeng dipatah dua', 'a': 'Ungkapan Maluku: sepotong sagu dipatah dua. Sedikit apa pun yang dimiliki, tetap dibagi dengan saudara.',
     's': 'Ungkapan'},
]
for k in KATA_DATA:
    k['x'] = af(k['l'])[0]
kartu = '\n'.join(
    f'''    <figure class="kutip" data-i="{i}">
      <blockquote><p class="aks" lang="{LANG}">{html.escape(k['x'])}</p><p class="l" lang="{LANG_LATN}">{html.escape(k['l'])}</p></blockquote>
      <p class="arti">{html.escape(k['a'])}</p>
      <figcaption>{html.escape(k['s'])}</figcaption>
      <div class="row"><button type="button" data-aksi="tulis">Tulis di alat</button><button type="button" data-aksi="gambar">Jadikan gambar</button></div>
    </figure>''' for i, k in enumerate(KATA_DATA))
KATA_HTML = f'''<section class="kt" id="kata-maluku"><div class="wrap">
  <div class="pb-kepala">
    <p class="kicker"><span class="aks" aria-hidden="true">{KATA_A}</span> Bumi raja-raja</p>
    <h2>Kata-kata Maluku</h2>
    <p class="isi">Tari, perisai, adat, cerita, dan ungkapan dari Maluku, ditulis dalam aksara Alifuru. Klik <b>Tulis di alat</b> untuk melihat uraian tiap hurufnya.</p>
  </div>
  <div class="kutip-daftar">
{kartu}
  </div>
</div></section>'''
potong('<section class="pb" id="paribasan"><div class="wrap">', '</div></section>', KATA_HTML)

KATA_CSS = '''
/* Kata-kata Maluku */
.kt{padding:clamp(56px,8vw,96px) 0 clamp(24px,4vw,40px)}
.kutip-daftar{columns:3 300px;column-gap:16px;margin-top:28px}
.kutip{margin:0 0 16px;break-inside:avoid;background:var(--card);border:1px solid var(--line);border-radius:18px;padding:22px 22px 18px;display:flex;flex-direction:column;gap:10px}
.kutip blockquote{margin:0}
.kutip .aks{font-size:30px;line-height:1.6;color:var(--aks);margin:0;overflow-wrap:anywhere}
.kutip .l{font:italic 400 19px/1.45 var(--serif);color:var(--ink);margin:6px 0 0}
.kutip .arti{margin:0;color:var(--soft);font-size:15px}
.kutip figcaption{font-size:13px;color:var(--aksen);font-weight:600}
.kutip .row{margin-top:auto;padding-top:6px}
'''
rep('/* Arah & uraian */', KATA_CSS + '\n/* Arah & uraian */')

KATA_JS = '''<script>
{
  // Kata-kata Maluku: tulis ke alat atau jadikan gambar
  const $ = id => document.getElementById(id);
  const DATA = %s;
  const isi = t => { const l = $('latin'); if ($('arah-balik').getAttribute('aria-pressed') === 'true') $('arah-maju').click(); l.value = t; l.dispatchEvent(new Event('input', { bubbles: true })); };
  document.querySelector('.kutip-daftar').addEventListener('click', e => {
    const b = e.target.closest('button[data-aksi]'); if (!b) return;
    const t = DATA[b.closest('.kutip').dataset.i];
    if (b.dataset.aksi === 'tulis') { isi(t); $('alat').scrollIntoView({ behavior: 'smooth', block: 'start' }); }
    else { window.editorAksara?.muat(t, { pasangan: true, spasi: true }); $('gambar').scrollIntoView({ behavior: 'smooth', block: 'start' }); }
  });
  // Tombol "Kata acak" di alat alih aksara
  $('pb-acak').addEventListener('click', () => isi(DATA[Math.floor(Math.random() * DATA.length)]));
}
</script>''' % json.dumps([k['l'] for k in KATA_DATA], ensure_ascii=False)
potong('<script>\n{\n  // Lorem ipsum paribasan Jawa', '</script>', KATA_JS)

# ---------------- Huruf ----------------
HURUF_HTML = f'''<section class="ref" id="huruf"><div class="wrap">
  <div class="judul">
    <h2>Huruf aksara Alifuru</h2>
    <span class="aks" aria-hidden="true">{JUDUL}</span>
    <p class="cat">Klik huruf untuk menambahkannya ke kotak Latin.</p>
    <p class="cat">Bentuk huruf dijiplak apa adanya dari tabel aksara Alifuru yang beredar luas. Kodenya di Area Penggunaan Pribadi Unicode, karena aksara Alifuru belum ada di Unicode.</p>
  </div>
  <h3>Huruf <span class="aks" aria-hidden="true">{HURUF_A}</span><small>21 huruf, tanpa huruf besar-kecil</small></h3>
  <div class="grid" id="g-wyanjana"></div>
  <h3>Angka <span class="aks" aria-hidden="true">{ANGKA_A}</span><small>0 sampai 9, dan 10 yang punya simbol sendiri</small></h3>
  <div class="grid" id="g-ngimbang"></div>
  <h3>Huruf serapan <span class="aks" aria-hidden="true">{SERAPAN_A}</span><small>c, q, v, x, z tidak ada di tabel; di situs ini ditulis s, k, f, ks, j</small></h3>
  <div class="grid" id="g-sandhangan"></div>
</div></section>'''
potong('<section class="ref" id="huruf"><div class="wrap">', '</div></section>', HURUF_HTML)

# ---------------- Tanya jawab ----------------
A_ = lambda t: f'<span class="aks" lang="{LANG}">{t}</span>'
SUMBER_HTML = ('Sumber: M. Thaha Pattiiha, '
               '<a href="https://alifurusupamaraina.blogspot.com/2018/07/bahasa-tana-aksara-alifuru-dan-nasib.html">Bahasa Tana, Aksara Alifuru, dan Nasib Bahasa Lokal di Maluku</a> (2018); '
               '<a href="https://id.wikipedia.org/wiki/Aksara_Alifuru">Wikipedia: Aksara Alifuru</a>; '
               'tabel huruf "ALIFURU" yang beredar di internet, antara lain di <a href="https://aksaratube.blogspot.com/2018/03/aksara-alifuru-dari-maluku.html">aksaratube</a> (2018).')
FAQ = [
    ('Apa itu aksara Alifuru?',
     'Aksara Alifuru adalah aksara dari Maluku yang bentuk hurufnya diambil dari simbol dan ragam hias orang Alifuru, penduduk asli Pulau Seram dan pulau-pulau di sekitarnya. Aksara ini berupa alfabet: setiap huruf Latin punya satu simbol, ditulis dari kiri ke kanan. Tabelnya memuat 21 huruf dan angka 0 sampai 10. Aksara Alifuru biasanya dikaitkan dengan bahasa tana, bahasa yang dipakai dalam upacara adat, dan pernah diajarkan serta dijadikan hiasan dinding oleh sebuah SMK di Masohi, Maluku Tengah.',
     'Aksara Alifuru adalah aksara dari Maluku yang bentuk hurufnya diambil dari simbol dan ragam hias orang Alifuru, penduduk asli Pulau Seram dan pulau-pulau di sekitarnya. Aksara ini berupa <b>alfabet</b>: setiap huruf Latin punya satu simbol, ditulis dari kiri ke kanan. Tabelnya memuat 21 huruf dan angka 0 sampai 10. Aksara Alifuru biasanya dikaitkan dengan <i>bahasa tana</i>, bahasa yang dipakai dalam upacara adat, dan pernah diajarkan serta dijadikan hiasan dinding oleh sebuah SMK di Masohi, Maluku Tengah.'),
    ('Kenapa teks yang disalin tampil kotak-kotak?',
     'Aksara Alifuru belum ada di Unicode, standar huruf komputer. Hurufnya ditaruh di Area Penggunaan Pribadi (Private Use Area) U+E180–U+E194, angkanya di U+E1A0–U+E1AA, dan hanya tampil dengan font Nunusaku buatan situs ini. Di perangkat lain teksnya tampil sebagai kotak. Untuk dibagikan ke WhatsApp atau Instagram, jadikan gambar dengan editor gambar. Fontnya bisa diunduh gratis dengan lisensi SIL Open Font License 1.1.',
     'Aksara Alifuru belum ada di <b>Unicode</b>, standar huruf komputer. Hurufnya ditaruh di Area Penggunaan Pribadi (<i>Private Use Area</i>) U+E180–U+E194, angkanya di U+E1A0–U+E1AA, dan hanya tampil dengan font <b>Nunusaku</b> buatan situs ini. Di perangkat lain teksnya tampil sebagai kotak. Untuk dibagikan ke WhatsApp atau Instagram, jadikan gambar dengan <a href="#gambar">editor gambar</a>. Fontnya bisa <a href="fonts/Nunusaku-Regular.ttf" download>diunduh gratis</a> dengan lisensi SIL Open Font License 1.1.'),
    ('Apakah aksara Alifuru aksara kuno?',
     'Kemungkinan besar tidak. Orang Alifuru dikenal dengan tradisi lisan, misalnya kapata, dan tidak ada naskah, prasasti, atau benda lama yang ditulis dengan aksara ini. Simbol-simbolnya memang mirip tanda dan ragam hias Alifuru, tetapi menyusunnya menjadi alfabet adalah kreasi baru. Penulis Maluku M. Thaha Pattiiha (2018) menyebutnya ciptaan yang tidak bisa dipertanggungjawabkan secara sejarah, meski patut dihargai sebagai karya seni dan kerajinan. Situs ini menyajikan aksara Alifuru seperti tabel yang beredar, sebagai aksara kreasi modern, bukan sebagai aksara kuno.',
     'Kemungkinan besar tidak. Orang Alifuru dikenal dengan tradisi lisan, misalnya <i>kapata</i>, dan tidak ada naskah, prasasti, atau benda lama yang ditulis dengan aksara ini. Simbol-simbolnya memang mirip tanda dan ragam hias Alifuru, tetapi menyusunnya menjadi alfabet adalah kreasi baru. Penulis Maluku M. Thaha Pattiiha (<a href="https://alifurusupamaraina.blogspot.com/2018/07/bahasa-tana-aksara-alifuru-dan-nasib.html">2018</a>) menyebutnya ciptaan yang tidak bisa dipertanggungjawabkan secara sejarah, meski patut dihargai sebagai karya seni dan kerajinan. Situs ini menyajikan aksara Alifuru seperti tabel yang beredar, sebagai <b>aksara kreasi modern</b>, bukan sebagai aksara kuno.'),
    ('Bagaimana cara mengubah tulisan Latin ke aksara Alifuru?',
     'Ketik atau tempel tulisan Latin di kotak alih aksara. Aksara Alifuru langsung muncul di sebelahnya, satu simbol untuk setiap huruf. Sorot atau sentuh simbol untuk melihat hurufnya. Untuk arah sebaliknya, pilih Aksara → Latin.',
     'Ketik atau tempel tulisan Latin di <a href="#alat">kotak alih aksara</a>. Aksara Alifuru langsung muncul di sebelahnya, satu simbol untuk setiap huruf: <i>Maluku</i> ' + A_(C_MALUKU) + '. Sorot atau sentuh simbol untuk melihat hurufnya. Untuk arah sebaliknya, pilih <b>Aksara → Latin</b>.'),
    ('Bagaimana dengan huruf c, q, v, x, dan z?',
     'Tabel aksara Alifuru tidak memuat huruf C, Q, V, X, dan Z. Di situs ini huruf c ditulis s, q ditulis k, v ditulis f, x ditulis ks, dan z ditulis j, mengikuti cara kata-kata itu sering diucapkan. Ini aturan situs ini, bukan bagian dari tabel aslinya.',
     'Tabel aksara Alifuru tidak memuat huruf C, Q, V, X, dan Z. Di situs ini huruf <b>c</b> ditulis s, <b>q</b> ditulis k, <b>v</b> ditulis f, <b>x</b> ditulis ks, dan <b>z</b> ditulis j, mengikuti cara kata-kata itu sering diucapkan: <i>cinta</i> ' + A_(C_CINTA) + ', <i>zaman</i> ' + A_(C_ZAMAN) + '. Ini aturan situs ini, bukan bagian dari tabel aslinya.'),
    ('Apakah aksara Alifuru punya angka?',
     'Ya. Tabelnya memuat angka 0 sampai 9 dan satu simbol untuk 10. Di situs ini bilangan ditulis angka demi angka, kecuali bilangan 10 yang memakai simbolnya sendiri. Tanda baca dibiarkan seperti huruf Latin.',
     'Ya. Tabelnya memuat angka 0 sampai 9 dan satu simbol untuk 10. Di situs ini bilangan ditulis angka demi angka, <i>2026</i> ' + A_(C_2026) + ', kecuali bilangan <b>10</b> yang memakai simbolnya sendiri ' + A_(C_10) + '. Tanda baca dibiarkan seperti huruf Latin.'),
    ('Dari mana bentuk huruf di situs ini?',
     'Font Nunusaku dibuat oleh Mahesa Muhammad Elba dengan menjiplak bentuk huruf apa adanya dari tabel huruf "ALIFURU" yang beredar luas di internet, yang juga dipakai pada pajangan aksara Alifuru buatan SMK di Masohi. Nama font diambil dari Nunusaku, tempat asal-usul dalam cerita lisan orang Seram. Font ini berlisensi SIL Open Font License 1.1.',
     'Font <b>Nunusaku</b> dibuat oleh Mahesa Muhammad Elba dengan menjiplak bentuk huruf apa adanya dari tabel huruf "ALIFURU" yang beredar luas di internet, yang juga dipakai pada pajangan aksara Alifuru buatan SMK di Masohi. Nama font diambil dari Nunusaku, tempat asal-usul dalam cerita lisan orang Seram. Font ini berlisensi SIL Open Font License 1.1.<br><small>' + SUMBER_HTML + '</small>'),
    ('Apakah alih aksara Alifuru ini gratis dan aman?',
     'Ya, gratis. Semua proses berjalan di browser, jadi teks yang diketik dan foto yang diunggah tidak dikirim ke server.',
     'Ya, gratis. Semua proses berjalan di browser, jadi teks yang diketik dan foto yang diunggah tidak dikirim ke server.'),
]
PEMBUAT_TANYA = 'Siapa yang membuat alih aksara Alifuru ini?'
PEMBUAT_TEKS = ('Situs ini dibuat oleh Mahesa Muhammad Elba, yang juga membuat alih aksara Sunda, Jawa, Kawi, Bali, Batak, Rejang, Lontara, Burung, Jawi, Minangkabau, Pallawa, Incung, Bima, Kanayatn, Bilang-bilang, Sumbawa, Sunda Kuno, Lota, dan Gayo, '
                'serta font Sunda Pasangan, Tambo Alam, Yupa, Tanjung Tanah, Sangaji Kai, Adil Talino, Elong Maliung, Lawas, Pakuan, Kelimutu, Lut Tawar, dan Nunusaku.')

daftar = []
for i, (q, _, h) in enumerate(FAQ):
    idnya = ' id="belum-unicode"' if i == 1 else ''
    daftar.append(f'''    <details{idnya}{' open' if i in (0, 1, 2) else ''}>
      <summary><h3>{q}</h3></summary>
      <p>{h}</p>
    </details>''')
lama_pembuat = re.search(r'    <details>\n      <summary><h3>Siapa yang membuat alih aksara Jawa ini\?</h3></summary>.*?</details>', s, re.S).group(0)
baru_pembuat = lama_pembuat.replace('Siapa yang membuat alih aksara Jawa ini?', PEMBUAT_TANYA).replace(
    'yang juga membuat alat alih aksara dan font untuk aksara Nusantara lain di',
    'yang juga membuat alih aksara ' + ', '.join(f'<a href="../{k}/">{n}</a>' for k, n in [
        ('sunda', 'Sunda'), ('jawa', 'Jawa'), ('kawi', 'Kawi'), ('bali', 'Bali'), ('batak', 'Batak'), ('rejang', 'Rejang'), ('lontara', 'Lontara'),
        ('burung', 'Burung'), ('jawi', 'Jawi'), ('minang', 'Minangkabau'), ('pallawa', 'Pallawa'), ('incung', 'Incung'), ('bima', 'Bima'),
        ('kanayatn', 'Kanayatn'), ('bilang', 'Bilang-bilang'), ('sumbawa', 'Sumbawa'), ('sunda-kuno', 'Sunda Kuno'), ('lota', 'Lota')]) + ', dan <a href="../gayo/">Gayo</a>, serta font')
assert baru_pembuat != lama_pembuat
TANYA_HTML = f'''<section class="tanya" id="tanya"><div class="wrap">
  <div class="judul">
    <h2>Tanya jawab seputar aksara Alifuru</h2>
    <span class="aks" aria-hidden="true">{TANYA_A}</span>
  </div>
  <div class="daftar-tanya">
{chr(10).join(daftar)}
{baru_pembuat}
  </div>
</div></section>'''
potong('<section class="tanya" id="tanya"><div class="wrap">', '</div></section>', TANYA_HTML)
rep('</body>', '''<script>
{
  const buka = () => { if (location.hash === '#belum-unicode') document.getElementById('belum-unicode').open = true; };
  addEventListener('hashchange', buka); buka();
  document.addEventListener('click', e => { if (e.target.closest('a[href="#belum-unicode"]')) document.getElementById('belum-unicode').open = true; });
}
</script>
</body>''')

# JSON-LD
ld_awal = s.index('<script type="application/ld+json">') + len('<script type="application/ld+json">')
ld_akhir = s.index('</script>', ld_awal)
ld = json.loads(s[ld_awal:ld_akhir])
for node in ld['@graph']:
    if node['@type'] == 'Person':
        node['url'] = 'https://aksara.terus.in/alifuru/'; node['image'] = 'https://aksara.terus.in/alifuru/ikon/mahesa.jpg'
    if node['@type'] == 'WebApplication':
        node['@id'] = 'https://aksara.terus.in/alifuru/#aplikasi'; node['name'] = 'Alih Aksara Alifuru'
        node['url'] = 'https://aksara.terus.in/alifuru/'; node['description'] = DESK; node['image'] = 'https://aksara.terus.in/alifuru/og.png'
        node['featureList'] = ['Alih aksara Latin ke aksara Alifuru', 'Alih aksara Alifuru ke Latin', '21 huruf dan angka 0 sampai 10',
                               'Uraian tiap huruf', 'Editor gambar aksara Alifuru', 'Kata-kata budaya Maluku', 'Font Nunusaku']
    if node['@type'] == 'FAQPage':
        node['@id'] = 'https://aksara.terus.in/alifuru/#tanya'
        node['mainEntity'] = [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': t}} for q, t, _ in FAQ] + [
            {'@type': 'Question', 'name': PEMBUAT_TANYA, 'acceptedAnswer': {'@type': 'Answer', 'text': PEMBUAT_TEKS}}]
s = s[:ld_awal] + '\n' + json.dumps(ld, ensure_ascii=False, indent=1) + '\n' + s[ld_akhir:]

# ---------------- Footer ----------------
rep('<div class="pamit aks" lang="jv-Java">ꦩꦠꦸꦂ ꦤꦸꦮꦸꦤ꧀<small>Matur nuwun</small></div>\n    <p class="nuhun">kepada Allah dan semua pihak yang mendukung project ini.</p>',
    f'<div class="pamit aks" lang="{LANG}">{TERIMA}<small>Danke</small></div>\n    <p class="nuhun">kepada Allah dan semua pihak yang mendukung project ini.</p>')
rep('Aksara Jawa di halaman ini ditampilkan dengan font <a href="https://fonts.google.com/noto/specimen/Noto+Sans+Javanese">Noto Sans Javanese</a> (SIL Open Font License 1.1).\n    Ingin menulis aksara lain? Buka <a href="../sunda/">alih aksara Sunda</a>, <a href="../kawi/">alih aksara Kawi</a>, <a href="../bali/">alih aksara Bali</a>, <a href="../batak/">alih aksara Batak</a>, <a href="../rejang/">alih aksara Rejang</a>, <a href="../lontara/">alih aksara Lontara</a>, atau lihat semua aksara di <a href="../">aksara.terus.in</a>.',
    'Aksara Alifuru di halaman ini ditampilkan dengan font <a href="fonts/Nunusaku-Regular.ttf" download>Nunusaku</a> (SIL Open Font License 1.1) di Area Penggunaan Pribadi Unicode.\n    Ingin menulis aksara lain? Buka alih aksara <a href="../gayo/">Gayo</a>, <a href="../lota/">Lota</a>, <a href="../lontara/">Lontara</a>, <a href="../bima/">Bima</a>, <a href="../sunda/">Sunda</a>, <a href="../jawa/">Jawa</a>, <a href="../bali/">Bali</a>, <a href="../batak/">Batak</a>, atau lihat semua aksara di <a href="../">aksara.terus.in</a>.')
rep('<small class="kredit">Font Noto Sans Javanese © The Noto Project Authors, SIL Open Font License 1.1.</small>',
    '<small class="kredit">Font Nunusaku © 2026 Mahesa Muhammad Elba, SIL Open Font License 1.1.</small>')
s = s.replace('Tulis%20aksara%20Jawa%20lengkap%20dengan%20pasangannya', 'Tulis%20aksara%20Alifuru%20dari%20Maluku')
s = s.replace('aksara.terus.in%2Fjawa%2F', 'aksara.terus.in%2Falifuru%2F')

# ---------------- Editor gambar ----------------
s = s.replace('AksaraJawa', 'AksaraAlifuru')
rep('<p class="isi">Teks yang disalin ke WhatsApp atau Instagram biasanya kehilangan pasangannya.', '<p class="isi">Aksara Alifuru belum ada di Unicode, jadi teks yang disalin ke WhatsApp atau Instagram tampil kotak-kotak. Agar tetap berbentuk aksara Alifuru,')
rep('Agar tetap berbentuk aksara Alifuru, Jadikan gambar saja:', 'Agar tetap berbentuk aksara Alifuru, jadikan gambar:')
rep("garisSumber.forEach(runs => baris.push({ runs: runs.map(r => ({ t: r.t.replace(/\\^/g, ''), font: huruf(r) })),",
    "garisSumber.forEach(runs => baris.push({ runs: runs.map(r => ({ t: AksaraAlifuru.latinRapi(r.t), font: huruf(r) })),")
rep("src: 'Sugeng rawuh', jenis: 'aksara'", "src: 'Alifuru', jenis: 'aksara'")
rep("st.lapis.push(lapisBaru({ src: 'Sugeng rawuh',", "st.lapis.push(lapisBaru({ src: 'Pela gandong',")
rep("lapisBaru({ src: 'Alon-alon\\nwaton kelakon.', jenis: 'dua', ukuran: 96, ukuranLatin: 34, y: .46 })",
    "lapisBaru({ src: 'Ale rasa\\nbeta rasa', jenis: 'dua', ukuran: 80, ukuranLatin: 32, y: .46 })")
rep("pasangan: true, spasi: false, manual: false", "pasangan: true, spasi: true, manual: false")
rep("  const HURUF_POLA = 'ꦲꦤꦕꦫꦏꦢꦠꦱꦮꦭꦥꦝꦗꦪꦚꦩꦒꦧꦛꦔ';", "  const HURUF_POLA = '" + ''.join('\\u%04X' % c for c in range(0xE180, 0xE195)) + "';")
s = s.replace("measureText('ꦗ')", f"measureText('{KA}')").replace("ctx.fillText('ꦗ',", f"ctx.fillText('{KA}',")
rep("const KETERANGAN = 'Ditulis dengan aksara Jawa di aksara.terus.in/jawa';", "const KETERANGAN = 'Ditulis dengan aksara Alifuru di aksara.terus.in/alifuru';")
rep("document.fonts.load('400 100px \"Aksara Alifuru\"', 'ꦗꦮ'),", f"document.fonts.load('400 100px \"Aksara Alifuru\"', '{KA}'),")
rep("document.fonts.load('700 100px \"Aksara Alifuru\"', 'ꦗ'),", f"document.fonts.load('700 100px \"Aksara Alifuru\"', '{KA}'),")
rep('<button type="button" id="g-tik-swara" class="aks" title="Aksara murda/swara untuk kata ini" aria-label="Tulis kata ini dengan aksara murda atau swara">ꦄ</button>', '')
potong("  $('g-tik-swara').addEventListener('click',", "\n", '')

# Sisa: judul, teks umum
s = s.replace('Alih aksara Jawa', 'Alih aksara Alifuru').replace('alih aksara Jawa ini', 'alih aksara Alifuru ini')
s = s.replace('* https://aksara.terus.in/jawa', '* https://aksara.terus.in/alifuru')
s = s.replace('aksara Jawa', 'aksara Alifuru').replace('Aksara Jawa', 'Aksara Alifuru')
s = s.replace('aksara <a href="../jawa/">Alifuru</a>', 'aksara <a href="../jawa/">Jawa</a>')
s = s.replace('lang="jv-Java"', f'lang="{LANG}"')

# Pemenggalan baris di editor (tulisan selalu berspasi, jadi aturan suku kata tidak terpakai)
rep('const LEKAT = /[\\uA9C0\\u{11F42}\\u{11F02}]/u;', 'const LEKAT = /\\uE17F/u;')
rep('&& !LEKAT.test(akhir)) kata.push(', '&& !LEKAT.test(g)) kata.push(')

rep('<span class="aks" aria-hidden="true">ꦒꦩ꧀ꦧꦂ</span> Bagikan ke media sosial', f'<span class="aks" aria-hidden="true">{GAMBAR_A}</span> Bagikan ke media sosial')
rep("'%cꦲꦏ꧀ꦱꦫ ꦗꦮ%c", f"'%c{JUDUL}%c")
rep('/* Paribasan */', '/* Kepala bagian kata Maluku */')
sisa = re.findall('[ꦀ-꧟]+', s)
assert not sisa, ('masih ada aksara Jawa', sisa[:10])
import motif
rep('h3 small{margin-left:auto;font:400 13px var(--sans);color:var(--soft)}',
    'h3 small{margin-left:auto;font:400 13px var(--sans);color:var(--soft)}\nh3 .aks{flex-shrink:0}\n@media (max-width:640px){h3:has(small){flex-wrap:wrap;row-gap:4px}h3 small{flex-basis:100%;margin-left:0}}')
s = motif.pasang(s, 'alifuru', '#16201f')
# Tidak ada é dalam aksara Alifuru: tombol sisip é disembunyikan
rep('.lead{', '.lead a{color:var(--aksen)}\n#tik-e,#tik-e-hp{display:none!important}\n.lead{')
assert not re.search(r'AksaraGayo|LutTawar|aksara\.terus\.in/gayo/[^"]|E140-E15F|Rasi Gayo', s), 'sisa Gayo'
# Kalimat pembuat diseragamkan: tidak mendaftar aksara satu per satu agar tidak usang setiap ada aksara baru
def _seragam_pembuat(s):
    import re as _re
    return _re.sub(r'yang juga membuat .*?\.(?=[\s"<])', lambda m: ('yang juga membuat alat alih aksara dan font untuk aksara Nusantara lain di <a href="/">aksara.terus.in</a>.' if '<' in m.group(0) else 'yang juga membuat alat alih aksara dan font untuk aksara Nusantara lain di aksara.terus.in.'), s)

s = _seragam_pembuat(s)
open(TUJUAN, 'w').write(s)
import versi
versi.pasang()
print('selesai', len(s))
