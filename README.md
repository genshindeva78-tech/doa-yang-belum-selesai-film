# Doa yang Belum Selesai

Film drama manusia — **Doa yang Belum Selesai**, *Perjalanan Menemukan Arah di Tengah Ketidakpastian*. Animasi 3D Blender bergaya low-poly sinematik, satu film naratif landscape untuk YouTube: seorang pemuda 23 tahun yang belum bekerja, berdoa di tengah malam, dan tetap berusaha tanpa tahu apakah pintunya akan terbuka. Tema film ini: **belum selesai bukan berarti berhenti.**

![Kamar Arga pada malam hujan — tempat cerita dimulai, doa yang belum selesai](docs/img/kamar-arga-malam-hujan.svg)

![Arga di jendela hujan — gambar kunci film](docs/img/arga-jendela-hujan.svg)

*Gambar di repo ini adalah **ILLUSTRATIVE VISUALIZATION** untuk film fiksi, bukan foto asli, bukan materi arsip, dan bukan frame final render Blender. Wajah dan pakaian Arga pada gambar konsep ini belum dikunci; identitas final tokoh diputuskan pemilik sebelum pustaka visual dibangun.*

> Jangan membuat penonton sekadar melihat kesedihan Arga. Buat mereka memahami kesunyian yang sedang ia jalani.

## Filmnya

Arga, 23 tahun, belum mendapatkan pekerjaan. Malam itu hujan turun perlahan di luar jendela kamarnya, dan ia berdoa — bukan meminta menjadi orang kaya, hanya ingin bekerja, punya penghasilan sendiri, dan berhenti terus-menerus meminta kepada orang tua. Ia melihat teman-temannya sudah bekerja, sudah bisa membeli kebutuhan sendiri dan membantu keluarga, dan bertanya pada dirinya apakah ia tertinggal terlalu jauh.

Sambil terus mengirim lamaran dan menelan penolakan, Arga membangun proyek film AI — sesuatu yang mungkin bisa menjadi jalan masa depannya, mungkin juga tidak. Ia belajar bahwa sabar bukan berarti diam: ia mencatat lamarannya, mengatur pencariannya, dan menjalankan dua jalan bersamaan. Telepon dari Fikri, teman lama yang dulu juga berkali-kali gagal, mengingatkannya untuk tidak terlalu keras pada diri sendiri. Lalu sebuah pesan rekrutmen datang: wawancara staf operasional gudang. Arga datang, menjawab dengan jujur termasuk soal film AI-nya — dan cerita berakhir sebelum hasilnya diketahui. Ia masih takut jika kembali ditolak, tetapi untuk pertama kalinya ia merasa pintu yang selama ini ia ketuk mungkin saja terbuka. Ia belum tahu apakah dirinya akan dipersilakan masuk.

Tokoh: **Arga** (23 tahun; belum bekerja, membuat film AI, melamar staf operasional gudang), **Narator** (suara batin film ini, 86% naskah), **Anggota Keluarga** (menasihati, tidak kasar — identitasnya menunggu keputusan pemilik), **Fikri** (teman lama di perusahaan logistik; dulu pernah menganggur dan berkali-kali gagal), **Pewawancara** dan **Petugas Perusahaan**, **Pelamar Lain** di ruang tunggu, dan pelamar latar yang hidup.

Naskahnya mengikuti teks cerita kata demi kata, urut tanpa disingkat: 628 adegan, 10.058 kata terucap. Cerita ini fiksi — tidak ada visual yang dilabeli sebagai arsip atau foto asli. Adegan doa tidak dibuat seperti film fantasi: tanpa cahaya surgawi, sosok gaib, atau visualisasi Tuhan; cukup gerakan salat, tangan terangkat, ekspresi, dan keheningan malam.

Status 12 Des 2026: Tahap 1 bedah naskah selesai; menunggu keputusan pemilik (identitas anggota keluarga, suara narator, wajah/pakaian Arga, konfirmasi durasi) sebelum casting suara dan demo 1 menit.

## Format

| Item | Nilai |
| --- | --- |
| Orientasi | Landscape 16:9 |
| Resolusi | 1920 × 1080 px |
| Frame rate | 30 fps |
| Durasi | ~80 menit (perkiraan dari tempo suara terukur 125 kata/menit; bukan 52:56 pada 190 kata/menit di file naskah) |
| Gaya visual | Cinematic Low-Poly 3D — Intimate Realistic Human Drama |
| Teknik | Animasi 3D Blender low-poly, Eevee 8 sampel, script Python (bpy) |
| Suara | Narasi + dialog Bahasa Indonesia (edge-tts: ArdiNeural + GadisNeural, profil tiap tokoh dikunci pemilik) |
| Naskah | 628 adegan, 10.058 kata terucap (8.693 narasi + 1.365 dialog), Prolog + Bab 1–6, ending terbuka |
| Paket | 28 paket momen alami @ ~3 menit; 2–3 paket sekali, sesudah paket sebelumnya dinilai |
| Render | Laptop pemilik (Blender 5.3.1, GeForce 940MX), mesin mandor otomatis per potongan ~1 menit, MP4 dirakit dan diverifikasi otomatis; paket di atas 95 MB di-encode ulang lebih padat tanpa render ulang |

## What is in the box

| Bagian | Isi |
| --- | --- |
| `CONCEPT.md` | Master konsep film: gaya, prinsip adaptasi, sistem produksi, struktur naskah, keputusan menunggu pemilik |
| `docs/CHARACTER-BIBLE.md` | Bible karakter: tokoh, identitas visual, casting suara; yang tidak disebut naskah ditandai |
| `docs/VISUAL-GUIDE.md` | Panduan gaya visual: karakter, lingkungan, warna mengikuti emosi, enam fase, kamera, audio |
| `docs/concepts/cinematic-low-poly-intimate-drama.md` | Konsep visual lengkap |
| `docs/concepts/doa-yang-belum-selesai-plan.md` | Rencana cerita dan produksi mengikuti naskah 628 adegan, tabel 28 paket |
| `skills/` | 9 skill kerja film 3D (router, setup, strategy, script, storyboard, voice, build, render, qa) |
| `library/blender/CATALOG.md` | Katalog gerakan kamera, lokasi, props, pencahayaan, gerakan tokoh |
| `examples/` | Contoh prompt dan shot list adegan pembuka |
| `storyboard/prolog.md` | Storyboard prolog paket 1–3 |
| `docs/ringkasan-produksi.md` | Bedah naskah Tahap 1: tokoh, lokasi, paket, hal ambigu, usulan demo, beban render |
| `docs/img/` | 6 gambar referensi: kamar Arga malam hujan, Arga di jendela hujan, kamar Arga pagi, ruang wawancara, jalan depan rumah, properti laptop lamaran. Referensi karakter lain menyusul sesudah identitasnya diputuskan pemilik |
| `THIRD_PARTY.md` | Catatan materi dan alat pihak ketiga |
| `LICENSE` | MIT (2026, Deva); cerita dan naskah milik Deva, tidak ikut dilisensikan |

## Cara memakai

Repo ini adalah **kerangka konsep dan produksi film**, bukan kode filmnya. Alur kerjanya:

1. **Baca `CONCEPT.md`** — pahami master konsep dan keputusan yang menunggu pemilik.
2. **Baca `docs/VISUAL-GUIDE.md` dan `docs/CHARACTER-BIBLE.md`** — patuhi gaya, warna, dan identitas tokoh.
3. **Ikuti skill di `skills/`** berurutan: `film3d-drama` (router) → `film3d-setup` → `film3d-strategy` → `film3d-script` → `film3d-storyboard` → `film3d-voice` → `film3d-build` → `film3d-render` → `film3d-qa`.
4. **Cek katalog** di `library/blender/CATALOG.md` setiap memilih gerakan kamera, lokasi, atau props.
5. **Baca gambar referensi** di `docs/img/` — inilah wajah dan tempat yang harus konsisten di semua adegan.
6. **Audio dulu.** Semua dialog dan narasi direkam dari naskah, durasi tiap baris diukur, baru jumlah frame adegan dikunci dari durasi audio itu.
7. **Contoh bergerak dulu.** Sebelum paket dikirim ke laptop, satu contoh video bergerak 30–45 detik ditonton dan disetujui pemilik. Lembar kontak berisi foto diam **tidak cukup**.
8. **Render di laptop.** Paket dikirim sebagai ZIP (adegan + audio final + mesin mandor `ANTRI-RENDER.bat`); laptop me-render per potongan ~1 menit, memverifikasi jumlah frame, merakit MP4 paket, lalu paket-paket final digabung menjadi satu film utuh.

## Prinsip yang tidak boleh dilanggar

- **Konsistensi tokoh dan lokasi.** Karakter dan lokasi dibuat sekali sebagai pustaka bersama lalu dipakai ulang; tidak pernah digambar ulang dari nol tiap adegan.
- **Suara terkunci, Bahasa Indonesia saja.** Hanya edge-tts ArdiNeural/GadisNeural dengan profil yang dikunci pemilik; tidak memakai ElevenLabs, suara Google, atau suara daerah.
- **Tanpa subtitle terbakar.** Gambar film bersih; file `.ass` disimpan terpisah untuk subtitle YouTube yang bisa dinyalakan/dimatikan.
- **Contoh bergerak disetujui dulu sebelum paket render.** Tidak ada paket yang berangkat ke laptop sebelum contoh bergeraknya dinilai.
- **Anti-macet.** Shot 2–4,5 detik, kamera tidak pernah parkir, tokoh berpindah selalu dengan langkah kaki, mulut mengikuti amplitudo suara barisnya sendiri.
- **Adegan doa tanpa efek fantasi.** Tanpa cahaya surgawi, sosok gaib, atau visualisasi Tuhan.
- **Jangan mengarang.** Hal yang tidak disebut naskah ditandai tidak disebut dan ditanyakan ke pemilik.

## Struktur folder

```
doa-yang-belum-selesai-film/
├── README.md
├── CONCEPT.md
├── LICENSE
├── THIRD_PARTY.md
├── .gitignore
├── docs/
│   ├── CHARACTER-BIBLE.md
│   ├── VISUAL-GUIDE.md
│   ├── ringkasan-produksi.md
│   ├── concepts/
│   │   ├── cinematic-low-poly-intimate-drama.md
│   │   └── doa-yang-belum-selesai-plan.md
│   └── img/              # 6 gambar referensi karakter, lokasi, properti
├── skills/
│   ├── film3d-drama/SKILL.md      # router — skill mana yang dipakai
│   ├── film3d-setup/SKILL.md
│   ├── film3d-strategy/SKILL.md
│   ├── film3d-script/SKILL.md
│   ├── film3d-storyboard/SKILL.md
│   ├── film3d-voice/SKILL.md
│   ├── film3d-build/SKILL.md
│   ├── film3d-render/SKILL.md
│   └── film3d-qa/SKILL.md
├── library/
│   └── blender/
│       └── CATALOG.md
├── examples/
│   ├── prompts.md
│   └── scene-001-malam-hujan.md
└── storyboard/
    └── prolog.md
```

File produksi filmnya — naskah 628 adegan, script Blender, audio, dan paket laptop — dikerjakan dan disimpan di luar repo ini sampai tahapnya tiba; yang masuk repo adalah konsep, rencana, referensi, dan catatan produksi.

## Roadmap

- [x] Kerangka repo: CONCEPT, character bible, visual guide, skill, katalog, examples, storyboard
- [x] Naskah lengkap 628 adegan diterima (12 Des 2026)
- [x] Bedah naskah Tahap 1: tokoh, lokasi, usulan 28 paket, hal ambigu (12 Des 2026)
- [x] Gambar referensi awal: kamar malam hujan, Arga di jendela, kamar pagi, ruang wawancara, jalan depan rumah, laptop lamaran
- [ ] Keputusan pemilik: identitas anggota keluarga, suara narator vs Arga, wajah/pakaian Arga, konfirmasi durasi ~80 menit
- [ ] Referensi karakter lengkap (anggota keluarga, Fikri, pewawancara, pelamar lain)
- [ ] Uji dengar dan kunci suara tiap tokoh (edge-tts ArdiNeural/GadisNeural)
- [ ] Pustaka bersama: karakter berartikulasi, lokasi utama, contoh warna disetujui
- [ ] Demo 1 menit dialog (usulan adegan 394–402 + contoh bergerak 1–8)
- [ ] Paket 1 sebagai uji kalibrasi, lalu paket 2–28 (2–3 paket sekali, sesudah paket sebelumnya dinilai)
- [ ] Desain suara dan musik final (piano minimalis, ambience, mixing akhir)
- [ ] Finalisasi dan verifikasi film utuh (~80 menit, perkiraan)

## Lisensi

MIT — lihat `LICENSE`. © 2026 Deva. Cerita dan naskah *Doa yang Belum Selesai* milik Deva dan tidak ikut dilisensikan untuk dipakai ulang. Materi dan alat pihak ketiga dicatat di [`THIRD_PARTY.md`](THIRD_PARTY.md).
