# Profil Suara — Doa yang Belum Selesai

Suara hanya Bahasa Indonesia edge-tts: `id-ID-ArdiNeural` (laki-laki) dan `id-ID-GadisNeural` (perempuan). Profil per tokoh dibuat dengan FFmpeg pitch/tempo dari dua suara dasar itu. Contoh dikirim ke pemilik satu-satu; resep dikunci sesudah dipilih. Suara terpilih tidak dipercepat demi tabel — tabel yang menyesuaikan.

| Suara | Dasar | Pitch | Tempo | Status |
|---|---|---|---|---|
| Narator (terpisah dari Arga, keputusan pemilik 12 Des 2026) | Ardi | 1.00 | 1.00 | contoh 01, menunggu persetujuan |
| Arga (dialog + doa) | Ardi | 0.94 | 1.00 | contoh 02–03, menunggu persetujuan |
| Fikri (suara telepon) | Ardi | 1.08 | 1.00 | contoh 04, menunggu persetujuan |
| Anggota keluarga (suara luar frame) | Gadis | 0.90 | 1.00 | contoh 05 usulan ibu, menunggu keputusan pemilik |
| Pewawancara (suara) | Gadis | 1.04 | 1.00 | contoh 06 usulan, menunggu keputusan pemilik |

Urutan produksi: audio dibuat dulu, hening ujung TTS dipangkas, durasi nyata tiap baris diukur, frame mengikuti audio (detik × fps).

## Resep koneksi edge-tts di mesin ini (terbukti 12 Des 2026)
Masalah SSL/proxy sudah pernah terpecahkan; jangan ganti suara atau pindah layanan. Obatnya dua:
1. Bundel CA egress untuk verifikasi SSL: konteks SSL diarahkan ke `/run/hatch/egress-tls/ca-bundle.pem` dan dipasang menggantikan `SSL_CTX` bawaan edge-tts, koneksi lewat proxy dari env `https_proxy`.
2. Longgarkan satu pemeriksaan header aiohttp di venv proyek: di `aiohttp/client.py`, cek header Connection yang semula harus persis `"upgrade"` diubah menjadi mengandung `"upgrade"` — proxy egress menulis ulang header itu sehingga handshake websocket ditolak sebagai "Invalid connection header".

Scriptnya: `tools/tts.py`. Uji satu baris pendek dulu sebelum membuat audio penuh. Bukti uji 12 Des 2026: satu baris Ardi keluar 21 KB, 3,48 detik; enam contoh casting sesudahnya berhasil semua.
