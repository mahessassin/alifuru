/*!
 * Alih aksara Alifuru: mesin alih aksara Latin ⇄ aksara Alifuru (Maluku)
 * © 2026 Mahesa Muhammad Elba
 * https://aksara.terus.in/alifuru
 */
// Aksara Alifuru adalah aksara alfabet dari Maluku yang bentuknya diambil dari ragam hias orang Alifuru di Pulau
// Seram. Satu huruf Latin = satu simbol, ditulis dari kiri ke kanan. Tabelnya memuat 21 huruf (A B D E F G H I J K
// L M N O P R S T U W Y) dan angka 0 sampai 10. Huruf c, q, v, x, z tidak ada: di situs ini ditulis s, k, f, ks, j.
// Tidak ada huruf besar-kecil. Bunyi ng dan ny ditulis dengan dua huruf, n + g dan n + y.
// Aksara ini BELUM ada di Unicode: hurufnya ditaruh di Area Penggunaan Pribadi U+E180–U+E194 (angka U+E1A0–U+E1AA)
// dan hanya tampil dengan font Nunusaku. Tanda baca tetap Latin.
(function (root) {
  const ABJAD = ['a', 'b', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'r', 's', 't', 'u', 'w', 'y'];
  const VOKAL = ['a', 'e', 'i', 'o', 'u'];
  const HURUF = {};
  ABJAD.forEach((l, i) => { HURUF[l] = String.fromCharCode(0xE180 + i); });
  const ANGKA = {};
  for (let i = 0; i <= 10; i++) ANGKA[i] = String.fromCharCode(0xE1A0 + i);
  const SERAPAN = { c: 's', q: 'k', v: 'f', x: 'ks', z: 'j' };

  const TOKEN = /\^|\d+|[a-z]|[\s\S]/gi;

  function siapkan(teks) {
    return String(teks).normalize('NFD').replace(/[\u0300-\u036f]/g, '').normalize('NFC')
      .replace(/[əƏ]/g, 'e').replace(/[ŋŊ]/g, 'ng').replace(/[ɲƝ]/g, 'ny')
      .replace(/[’‘`]/g, "'");
  }
  const latinRapi = t => t.replace(/\^/g, '');

  // Memecah teks menjadi huruf: [{a: aksara, l: bacaan Latin, k: keterangan}]
  // Bilangan 10 punya simbol sendiri; bilangan lain ditulis angka demi angka.
  function analisis(teks) {
    const t = siapkan(teks).match(TOKEN) || [];
    const seg = [];
    for (const x of t) {
      const kecil = x.toLowerCase();
      if (x === '^') continue;
      if (/^\d+$/.test(x)) {
        if (x === '10') seg.push({ a: ANGKA[10], l: x, k: 'angka sepuluh' });
        else for (const d of x) seg.push({ a: ANGKA[d], l: d, k: `angka ${d}` });
      }
      else if (kecil in HURUF) seg.push({ a: HURUF[kecil], l: x, k: VOKAL.includes(kecil) ? `huruf vokal ${kecil}` : `huruf ${kecil}` });
      else if (kecil in SERAPAN) {
        const ganti = SERAPAN[kecil];
        seg.push({ a: [...ganti].map(h => HURUF[h]).join(''), l: x, k: `huruf ${kecil} tidak ada, ditulis ${ganti}` });
      }
      else seg.push({ a: x, l: x, k: '' });
    }
    return seg;
  }

  function alihAksara(teks, opsi) {
    return analisis(teks, opsi).map(s => s.a).join('');
  }

  // Aksara → Latin. Awal kalimat diberi huruf kapital.
  const BALIK = {};
  for (const [l, a] of Object.entries(HURUF)) BALIK[a] = l;
  for (const [n, a] of Object.entries(ANGKA)) BALIK[a] = n;
  function balik(teks) {
    const out = [...String(teks).normalize('NFC')].map(c => BALIK[c] ?? c).join('');
    return out.replace(/(^|[.!?]\s*|\n\s*)(\p{Ll})/gu, (m, a, b) => a + b.toUpperCase());
  }

  const TENTANG = Object.freeze({
    nama: 'Alih aksara Alifuru',
    pembuat: 'Mahesa Muhammad Elba',
    situs: 'https://aksara.terus.in/alifuru',
    hakCipta: '© 2026 Mahesa Muhammad Elba'
  });

  root.AksaraAlifuru = { alihAksara, analisis, balik, siapkan, latinRapi, HURUF, ANGKA, ABJAD, VOKAL, SERAPAN, TENTANG };
  if (typeof module !== 'undefined') module.exports = root.AksaraAlifuru;
})(typeof window !== 'undefined' ? window : globalThis);
