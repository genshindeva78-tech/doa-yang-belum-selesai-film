# Doa yang Belum Selesai

Film drama manusia animasi 3D low-poly sinematik (Blender) — *Perjalanan Menemukan Arah di Tengah Ketidakpastian*.

![Kamar Arga pada malam hujan — tempat cerita dimulai, doa yang belum selesai](docs/img/kamar-arga-malam-hujan.svg)

![Arga di jendela hujan — gambar kunci film](docs/img/arga-jendela-hujan.svg)

*Gambar di repo ini adalah **ILLUSTRATIVE VISUALIZATION** untuk film fiksi, bukan foto asli, bukan materi arsip, dan bukan frame final render Blender. Wajah dan pakaian Arga pada gambar konsep ini belum dikunci; identitas final tokoh diputuskan pemilik sebelum pustaka visual dibangun.*

Arga, 23 tahun, belum mendapatkan pekerjaan. Ia melihat teman-temannya sudah berjalan lebih dahulu, merasa tertinggal, belum bisa membantu keluarga, dan berusaha membangun proyek film AI sambil terus mengirim lamaran — tanpa tahu apakah semuanya akan menjadi jalan hidupnya. Cerita ini tidak memberikan kemenangan besar di akhir: Arga melewati wawancara, tetapi hasilnya belum diketahui. Ia bahkan masih takut jika kembali ditolak.

> Jangan membuat penonton sekadar melihat kesedihan Arga. Buat mereka memahami kesunyian yang sedang ia jalani.

Ini bukan animasi low-poly biasa. Ini film drama manusia yang kebetulan menggunakan teknik animasi 3D low-poly: penyutradaraan, pencahayaan, ekspresi, dan gerakan kamera yang realistis, dengan bentuk visual low-poly stilasi yang rapi — bevel lembut, tekstur prosedural, cahaya lembut, latar terisi. Bukan fotorealistik, dan low-poly-nya tidak boleh membuat cerita terasa seperti animasi game atau kartun.

## Angka produksi (terverifikasi dari naskah)

- Naskah adegan: 628 adegan, 10.058 kata terucap (8.693 narasi + 1.365 dialog).
- Durasi dasar pada tempo suara nyata 125 kata/menit: **±80 menit 28 detik** (bukan 52:56 pada 190 kata/menit di file naskah).
- Format: film landscape YouTube 1920×1080, 30 fps, Eevee.
- Produksi per paket momen alami ±3 menit: usulan **28 paket** (rata-rata ±2:52).
- Render final di laptop pemilik (ASUS, Blender 5.3.1, GeForce 940MX), antre satu-satu dengan mesin mandor otomatis. Perkiraan total render ±80–101 jam — perkiraan, dikoreksi dari paket pertama sebagai kalibrasi.
- Gambar film bersih: **tanpa subtitle terbakar**. File `.ass` terpisah hanya untuk subtitle YouTube opsional.

## Prinsip produksi

1. **Konsistensi nomor satu.** Adegan dibangun dengan script Python di Blender; karakter dan lokasi dibuat sekali sebagai pustaka bersama lalu dipakai ulang di semua adegan. Karakter tidak pernah digambar ulang dari nol tiap adegan.
2. **Suara dulu, gambar mengikuti.** Dialog dan narasi direkam per baris (edge-tts Indonesia: Ardi dan Gadis, profil per tokoh dikunci pemilik), durasi nyata diukur, jumlah frame mengikuti audio persis.
3. **Contoh bergerak wajib.** Tidak ada paket dikirim untuk render final sebelum contoh bergerak 30–45 detik ditonton dan disetujui pemilik. Lembar kontak foto diam tidak cukup.
4. **Anti-macet.** Shot 2–4,5 detik, kamera tidak pernah parkir, tokoh berpindah selalu dengan langkah kaki, mulut mengikuti amplitudo suara barisnya sendiri.
5. **Adegan doa tanpa efek fantasi.** Tanpa cahaya surgawi, sosok gaib, atau visualisasi Tuhan. Cukup gerakan salat, tangan terangkat, ekspresi, air mata, dan suasana malam.
6. **Mesin mandor otomatis.** Satu klik di laptop: render, jilid, pasang suara, verifikasi jumlah frame, hapus PNG terverifikasi, lanjut paket berikutnya sendiri. Resume aman bila listrik mati atau jendela tertutup.

## Dokumen

- [Konsep visual](docs/konsep-visual.md) — gaya, warna, kamera, audio, enam fase cerita.
- [Rencana produksi](docs/produksi.md) — tahap kerja, paket, mesin mandor, pembagian render.
- [Ringkasan produksi](docs/ringkasan-produksi.md) — bedah naskah: tokoh, lokasi, tabel 28 paket, hal ambigu, usulan demo.

## Status

Tahap 1 (bedah naskah) selesai 12 Desember 2026. Menunggu keputusan pemilik: identitas anggota keluarga, suara narator vs suara Arga, wajah/pakaian Arga, dan konfirmasi target durasi ±80 menit. Demo 1 menit dan pustaka visual menyusul sesudah keputusan itu.

Yang masuk repo ini: script pembangun adegan dan pustaka bersama, profil suara, catatan produksi, contoh warna, lembar kontak kecil, petunjuk render. Yang tidak: frame PNG, ZIP besar, kredensial, file pribadi.
