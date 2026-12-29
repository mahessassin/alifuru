# Alih Aksara Alifuru

Kode sumber situs **[aksara.terus.in/alifuru](https://aksara.terus.in/alifuru/)**: alat gratis untuk menulis aksara Alifuru dari Maluku.

Aksara Alifuru adalah alfabet yang bentuk hurufnya diambil dari simbol dan ragam hias orang Alifuru di Pulau Seram. Satu huruf Latin ditulis dengan satu simbol, dari kiri ke kanan: 21 huruf (A B D E F G H I J K L M N O P R S T U W Y) dan angka 0 sampai 10. Tidak ada bukti tulisan lama yang memakai aksara ini; penulis Maluku M. Thaha Pattiiha (2018) menyebutnya kreasi baru. Situs ini menyajikannya sebagai aksara kreasi modern. Huruf c, q, v, x, z tidak ada di tabelnya dan di situs ini ditulis s, k, f, ks, j.

Aksara Alifuru **belum ada di Unicode**. Hurufnya ditaruh di Area Penggunaan Pribadi (Private Use Area) dan hanya tampil dengan font **Nunusaku** buatan situs ini. Di perangkat tanpa font itu, teks yang disalin tampil sebagai kotak.

- **Alih aksara**: ubah tulisan Latin ke aksara Alifuru dan sebaliknya.
- **Editor gambar**: jadikan tulisan sebagai gambar untuk media sosial.
- **Dokumen**: tulis dokumen beraksara Alifuru, sisipkan gambar, lalu cetak atau simpan PDF.
- **Kata-kata Maluku**: tari, perisai, adat, cerita, dan ungkapan dari Maluku.

## Font Nunusaku

| Kode | Isi |
|---|---|
| U+E180–U+E194 | huruf a, b, d, e, f, g, h, i, j, k, l, m, n, o, p, r, s, t, u, w, y |
| U+E1A0–U+E1A9 | angka 0 sampai 9 |
| U+E1AA | angka 10 |

Bentuk hurufnya dijiplak apa adanya dari tabel huruf "ALIFURU" yang beredar luas di internet (versi merah): tiap glyph dipotong dari gambar tabel, diperbesar, lalu dijadikan vektor dengan potrace (`_alat/jiplak.py` → `_alat/jiplak/*.svg`). Fontnya dirakit oleh `_alat/buat-font.py` dengan FontForge (`fontforge -lang=py -script _alat/buat-font.py`). Rentang U+E180 dipilih agar tidak bertabrakan dengan font Tambo Alam (U+E000–U+E01F), Adil Talino (U+E100–U+E12F), dan Lut Tawar (U+E140–U+E15F). Nama font diambil dari Nunusaku, tempat asal-usul dalam cerita lisan orang Seram.

## Cara kerja

Situs ini hanya berisi HTML, CSS, dan JavaScript biasa. Mesin alih aksara ada di `transliterasi.js` (`AksaraAlifuru.alihAksara(teks)`, `AksaraAlifuru.analisis(teks)`, `AksaraAlifuru.balik(aksara)`). `index.html` dibangun oleh `_alat/buat-alifuru.py` dari halaman [Alih Aksara Jawa](https://github.com/mahessassin/jawa), dan `dokumen/index.html` oleh `_alat/buat-dokumen.py` dari halaman Dokumen [Alih Aksara Kawi](https://github.com/mahessassin/kawi). Ubah skrip itu, jangan berkas HTML-nya langsung. Semua pengolahan teks terjadi di browser pengguna.

## Lisensi

- **Kode program**: MIT
- **Materi dan tulisan**: CC BY-NC-SA 4.0
- **Font Nunusaku**: SIL Open Font License 1.1

Rinciannya ada di [LICENSE](LICENSE).

Dibuat oleh **Mahesa Muhammad Elba**.
