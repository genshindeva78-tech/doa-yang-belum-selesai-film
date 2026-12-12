# CATALOG — Pustaka Blender Doa yang Belum Selesai

Katalog yang menjaga konsistensi antaradegan. Cek katalog ini setiap memilih gerakan kamera, lokasi, props, dan pencahayaan. Isi bertambah seiring pustaka bersama dibangun; yang belum dibangun ditandai ⏳.

## Gerakan kamera
- Slow dolly-in: konflik batin menguat. Kecepatan tidak pernah nol.
- Dolly+arc dengan target ikut menggeser: shot narasi panjang, dipecah beat 2–4,5 detik.
- Over-the-shoulder: layar laptop, WA, lamaran, proyek film AI.
- Wide shot ruang kosong di sekitar Arga: kesepian. Medium/close-up: penolakan, menahan tangis, doa.
- Dilarang: kamera parkir, zoom berlebihan, camera shake, whip pan, transisi cepat, gerakan dicuplik lalu direnggangkan.

## Lokasi (aset dipakai ulang, keadaan bervariasi)
- Kamar Arga: malam hujan / pagi / sore / gelap (±70% film) — referensi `docs/img/kamar-arga-malam-hujan.svg`, `lokasi-kamar-arga-pagi.svg`
- Tempat wudu; tempat salat-doa (ruangannya TIDAK DISEBUT, keputusan pemilik) ⏳
- Ruang tengah + TV; dapur ⏳
- Jalan depan rumah pagi/malam — `docs/img/lokasi-jalan-depan-rumah.svg`
- Perusahaan: eksterior, penerimaan, ruang tunggu ⏳; ruang wawancara — `docs/img/lokasi-ruang-wawancara.svg`
- Layar: HP, laptop, TV (isi layar sederhana dan konsisten)

## Props berulang
Laptop + folder proyek film, HP notifikasi, dokumen lamaran/CV/map, kalender bertanda, daftar pencarian pekerjaan, catatan kecil, gelas air, jam 23.47/06.18. Referensi: `docs/img/properti-laptop-lamaran.svg`.

## Pencahayaan per fase
Malam biru keabu-abuan + lampu redup; pagi krem/abu hangat; proyek film AI cahaya monitor netral; wawancara kantor netral simetris. Pengaturan awal: Eevee 8 TAA samples, SSR ON, GTAO/bloom/motion blur OFF, sRGB, Standard, exposure -0.84.

## Gerakan tokoh
Hierarki pivot + IK dua tulang, keyframe Bezier, napas/kedip/gaze. Berpindah selalu langkah kaki + lutut + ayunan lengan + bob, tidak pernah meluncur. Mulut dari amplitudo wav barisnya sendiri. Tidak ada pose ditahan >0,4 detik tanpa gerakan terbaca.
