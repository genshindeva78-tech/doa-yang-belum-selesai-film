# Profil Suara — Doa yang Belum Selesai

Resep terkunci dari pemilik (12 Des 2026). Jangan mengarang nada sendiri. Suara dasar hanya edge-tts Bahasa Indonesia: `id-ID-ArdiNeural` (laki-laki) dan `id-ID-GadisNeural` (perempuan). Suara Jawa/Sunda/Melayu dilarang.

Pengolahan FFmpeg dari MP3 24 kHz:
`asetrate=24000*<pitch>,aresample=48000,atempo=<tempo>/<pitch>`

Catatan kesalahan lama: memakai `asetrate=44100*...` pada MP3 24 kHz mempercepat dan menaikkan nada semua tokoh — itu sebabnya contoh awal terdengar aneh.

| Suara | Dasar | Pitch | Tempo | Lainnya |
|---|---|---|---|---|
| Arga 23 tahun, dialog biasa | ArdiNeural | 0.94 | 0.98 | resep laki-laki dewasa disetujui pemilik |
| Arga berdoa/monolog batin | ArdiNeural | 0.94 | 0.92 | jeda antar kalimat diperpanjang; lebih pelan dan berat, bukan lebih tinggi |
| Narator | ArdiNeural | 1.00 | 1.00 | normal, terpisah dari Arga |
| Ibu/keluarga perempuan dewasa | GadisNeural | 0.90 | 0.92 | bass +2 |
| Perempuan muda | GadisNeural | 1.04 | 1.00 | |
| Laki-laki tua | ArdiNeural | 0.88 | 0.92 | bass +3 |
| Remaja laki-laki | ArdiNeural | 1.24 | 1.06 | hanya remaja, JANGAN untuk Arga dewasa |
| Remaja perempuan | GadisNeural | 1.12 | 1.05 | |

Aturan: umur suara mengikuti umur tokoh. Dewasa normal/berat, remaja baru dimudakan. Suara terpilih tidak dipercepat demi tabel — tabel yang menyesuaikan. Urutan produksi: audio dulu, hening ujung TTS dipangkas, durasi nyata diukur, frame mengikuti audio.

Contoh enam tokoh dibuat ulang dengan resep ini 12 Des 2026, menunggu penilaian pemilik sebelum dikunci. Fikri (sebaya Arga, suara telepon) belum ada resep terkunci; contoh memakai Ardi pitch 1.00 tempo 1.03 sebagai pembeda dewasa, menunggu keputusan pemilik.

## Resep koneksi edge-tts di mesin ini (terbukti 12 Des 2026)
Masalah SSL/proxy sudah pernah terpecahkan; jangan ganti suara atau pindah layanan. Obatnya dua:
1. Bundel CA egress untuk verifikasi SSL: konteks SSL diarahkan ke `/run/hatch/egress-tls/ca-bundle.pem`, dipasang menggantikan `SSL_CTX` bawaan edge-tts, koneksi lewat proxy dari env `https_proxy`.
2. Longgarkan satu pemeriksaan header aiohttp di venv proyek: cek header Connection yang semula harus persis `"upgrade"` diubah menjadi mengandung `"upgrade"` — proxy egress menulis ulang header itu.

Scriptnya: `tools/tts.py`. Uji satu baris pendek dulu sebelum audio penuh.
