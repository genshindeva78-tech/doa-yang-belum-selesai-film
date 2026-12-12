# Rencana Produksi

## Tahap kerja

0. **Tanya dulu** — cerita, format, suasana, ruang drive, repo. Selesai: naskah 628 adegan diterima, drive C: laptop tersisa ±20 GB, repo baru khusus film ini.
1. **Bedah naskah** — selesai; lihat `ringkasan-produksi.md`. Usulan 28 paket momen alami, durasi nyata ±80:28 pada 125 kata/menit.
2. **Suara** — casting dulu, pemilik memilih. Hanya edge-tts Indonesia `id-ID-ArdiNeural` (laki-laki) dan `id-ID-GadisNeural` (perempuan), profil per tokoh lewat pengolahan FFmpeg (pitch/tempo), dikunci di `profil-suara.md`. Audio dibuat dulu, durasi nyata diukur, frame mengikuti audio. Tanpa subtitle terbakar; `.ass` terpisah opsional.
3. **Pustaka bersama dan contoh visual** — sistem karakter berartikulasi, identitas tokoh terkunci tertulis, lokasi utama + variasi keadaan, material prosedural, props berulang, cuaca, pencahayaan, tokoh latar hidup. Contoh warna luar/dalam ditunjukkan dan menunggu kata "pas" pemilik. Maksimal dua putaran perbaikan visual.
4. **Demo 1 menit dialog** — wajib sebelum produksi, dari naskah asli, mewakili materi tersulit (narasi panjang + luar/hujan). Usulan: dialog adegan 394–402 ± contoh bergerak 1–8.
5. **Produksi per paket** — momen alami ±3 menit (2:30–3:45), 2–3 paket sekali jalan, paket pertama uji kalibrasi. Tiap paket: audio per baris, bangun yang baru saja, frame contoh + lembar kontak dilihat sungguhan, **contoh bergerak 30–45 detik disetujui pemilik**, tes frame di laptop dinyatakan lolos, baru kemas.
6. **Paket render laptop: mesin mandor otomatis** — ZIP berisi `scenes/*.blend`, audio WAV final tiap paket, `.ass` terpisah bila ada, `mesin.ps1`, `data.json` (peta durasi/frame persis), tombol `.bat` (TES-1-FRAME, ANTRI-RENDER, UJI-2-SEKALIGUS), `BACA-DULU.txt`. Mandor me-render per potongan ±1 menit, memverifikasi PNG dan frame MP4 (ffprobe) sebelum menghapus PNG, menjilid CRF 16 + AAC 192k faststart tanpa membakar subtitle, pengaman ukuran otomatis CRF 18/20/22 bila di atas 95 MB, mencetak kemajuan dan perkiraan selesai dari kecepatan nyata, lanjut paket berikutnya sendiri. Antre satu-satu: render bersamaan terukur 41% lebih lambat di GPU yang sama.
7. **Merakit dan verifikasi** — MP4 per paket diperiksa sungguhan (ffprobe, decode penuh, audio, lembar kontak), lalu penyambungan antar paket jadi video utuh dikerjakan asisten tanpa render ulang.

## Pembagian render

- Blender Eevee film 3D: render final di laptop pemilik (GeForce 940MX, ±2,0–2,5 detik/frame pada 1920×1080 30 fps Eevee 8 samples — angka acuan terukur proyek sebelumnya).
- Server asisten kecil tanpa GPU: hanya script, frame contoh, pratinjau kasar berlabel jujur.
- Satu laptop satu GPU: satu render jalan, asisten menyiapkan paket berikutnya.

## Aturan hemat token

Satu proyek satu chat ringkas; satu pekerja per tugas; tidak membaca naskah utuh berulang; pakai ulang pustaka/script; maksimal dua putaran perbaikan visual sebelum pemilik menilai; status hanya saat selesai, macet, atau butuh keputusan. Biaya nyata paket pertama diukur sebelum menjanjikan total.
