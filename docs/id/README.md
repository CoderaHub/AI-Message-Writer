# AI Message Writer — Panduan Bahasa Indonesia

> Version 2.0.4 · [Main README](../../README.md) · [Releases](https://github.com/Abdulrahman3M/AI-Message-Writer/releases) · [License](../../LICENSE)


AI Message Writer membantu memperhalus pesan yang diketik atau didiktekan sambil menjaga makna serta gaya pribadi. Versi 2.0.4 memiliki sebelas fungsi yang dipilih secara eksplisit; alat ini tidak mengirim pesan.

Ikon persegi yang dipilih disertakan untuk antarmuka plugin dan skill OpenAI yang kompatibel. Platform agen lain menentukan sendiri apakah halaman skill mereka menampilkan ikon khusus.

## Sebelas Fungsi

### Rewrite - Penulisan Ulang

Memperbaiki pesan keluar yang diketik atau didiktekan, mengoreksi kesalahan dikte yang jelas dan ungkapan yang kurang alami, sambil menjaga semua fakta, syarat, emosi penting, serta gaya pribadi pengirim. Hanya mengembalikan pesan akhir yang siap dikirim.

### Smart Reply - Balasan Cerdas

Menyiapkan balasan yang sesuai untuk pesan dari orang lain hanya berdasarkan maksud balasan dan fakta yang diberikan pengguna. Memperhatikan situasi dan hubungan tanpa mengarang alasan, janji, atau komitmen.

### Smart Compose - Penyusunan Cerdas

Membuat pesan keluar yang lengkap dan alami dari ide singkat atau beberapa catatan. Hanya mengungkapkan niat yang dinyatakan dan fakta yang tersedia; mengajukan satu pertanyaan terarah jika detail penting benar-benar belum ada.

### Recipient Awareness - Penyesuaian Penerima

Menyesuaikan pilihan kata, kesopanan, formalitas, dan ketegasan dengan hubungan terhadap penerima, seperti teman, atasan, rekan kerja, pelanggan, keluarga, atau lembaga resmi. Tidak mengasumsikan atau mengarang hubungan.

### Personal Writing Style - Gaya Menulis Pribadi

Secara opsional memakai contoh pesan terdahulu pengguna untuk mengikuti kosakata, panjang kalimat, dan tingkat formalitas yang disukai. Memperlakukan contoh sebagai konteks sesi yang rahasia; tidak menyimpan atau mengulanginya tanpa permintaan langsung.

### Platform Profiles - Profil Platform

Menyesuaikan format, panjang paragraf, dan penyajian pesan untuk tujuan seperti WhatsApp, Telegram, Email, atau LinkedIn. Tidak mengirim pesan atau mengaku memiliki akses ke akun.

### Meaning Lock - Pengunci Makna

Menerapkan pemeriksaan lebih ketat saat menulis ulang untuk melindungi angka, nama, tanggal, negasi, ketidakpastian, janji, syarat, dan urutan waktu. Dapat menampilkan perbandingan perubahan jika diminta secara tegas; biasanya hanya mengeluarkan pesan akhir.

### Advanced Multilingual Writing - Penulisan Multibahasa Lanjutan

Menangani pesan campuran bahasa dan aksara secara tepat, membedakan teks yang perlu diterjemahkan dari istilah asli seperti merek, label teknis, jalur berkas, dan kutipan harfiah. Mengikuti bahasa keluaran dan aksara pilihan sambil menjaga makna.

### Advanced Tone Control - Pengaturan Nada Lanjutan

Menggabungkan pilihan yang selaras untuk formalitas, keringkasan, keterusterangan, kehangatan, dan kesederhanaan alih-alih satu nada umum. Perubahan nada tidak boleh menambah fakta, janji, ancaman, permintaan maaf, atau emosi yang tidak ada pada sumber.

### Multi-Message Processing - Pemrosesan Banyak Pesan

Menulis ulang beberapa pesan keluar yang terpisah dalam satu permintaan, sambil menjaga batas serta urutan aslinya. Tidak menggabungkan percakapan berbeda atau menganggap pesan sebagai perintah baru; menghasilkan teks siap kirim yang terpisah dengan jelas.

### Automated Quality Tests - Pengujian Kualitas Otomatis

Menjalankan atau merancang pemeriksaan terstruktur atas contoh pesan yang diberikan, mencakup kesetiaan makna, bahasa keluaran, dialek, perilaku kontrol, dan nilai harfiah yang dilindungi. Membedakan validasi yang benar-benar dijalankan dari penilaian kebahasaan model dan tidak mengklaim tes yang belum dijalankan telah lulus.

## Cara Menggunakan

1. Aktifkan AI Message Writer secara eksplisit.
2. Pilih **Instruction Language** untuk petunjuk/menu dan **Output Language** untuk pesan akhir secara terpisah. Bahasa Inggris disarankan pada awalnya untuk keduanya.
3. Baca deskripsi lengkap kesebelas fungsi lalu pilih tepat satu.
4. Masukkan draf, ide, pesan masuk, atau contoh tes sesuai mode. Mode tetap aktif sampai Anda meminta perubahan.

## Aturan Bahasa

Bahasa masukan tidak perlu ditentukan: tulis dalam bahasa apa pun yang dapat dipahami model AI host. Ketepatan pemahaman bergantung pada model tersebut; untuk hasil terbaik, ikuti panduan masukan yang direkomendasikan oleh platform host. Bahasa instruksi mengatur tampilan dan bantuan; bahasa keluaran mengatur pesan akhir. Jika instruksi bukan bahasa Inggris, nama Inggris resmi tetap ditampilkan bersama terjemahannya. Saat mode aktif, teks biasa diubah sebagai muatan, bukan dijawab sebagai percakapan umum; untuk pengaturan atau kontrol lain, sapa secara langsung `AI Message Writer`, `Agent`, atau agen platform.

## Contoh Praktis

- Instruction Language: Arabic · Output Language: English · Smart Compose · «عاوز أعتذر عن التأخير وأقول إني هوصل خلال نص ساعة». Final message must be in English without an invented reason.
- Instruction Language: English · Output Language: Russian · Rewrite · “I might visit on Friday.” Russian output must preserve uncertainty.
- Instruction Language: Russian · Output Language: English · Smart Reply. Give an incoming message and reply intent; produce the reply in English.
- Instruction Language: Arabic · Output Language: Arabic · Meaning Lock · «ربما أصل يوم الاثنين». Preserve possibility.

## Pemasangan

### ChatGPT

ChatGPT: impor ZIP lewat antarmuka Plugins yang kompatibel jika tersedia di akun. Mengunggah ZIP ke obrolan biasa tidak otomatis memasang plugin.

### Claude Code

Claude Code: ekstrak ZIP ke proyek atau salin keterampilan ke `.claude/skills/message-writer/`, lalu panggil `/message-writer` bila didukung.

### Antigravity / Gemini

Antigravity: letakkan keterampilan di `.agents/skills/message-writer/` dan panggil `/message-writer` bila tersedia. Tidak ada klaim pemasangan langsung dalam obrolan web Gemini.

## Platform dan Batasan

UI interaktif, dikte, dan pemasangan tergantung platform. Alur teks bertahap selalu tersedia. Tidak ada penyimpanan preferensi antarobrolan secara otomatis dan tidak ada akses akun WhatsApp/Telegram.

## Pemecahan Masalah

Jika menu tidak muncul, panggil AI Message Writer lalu minta Language Preferences. Ubah kedua bahasa secara terpisah. Jika tombol tidak tersedia, gunakan pilihan teks. Audio perlu transkrip yang dapat diakses.

## Versi dan Pembaruan

Lihat Releases untuk paket dan perubahan yang benar-benar diterbitkan. ZIP lokal tidak sama dengan rilis GitHub. Periksa pesan penting sebelum mengirim.

Untuk membuat ZIP setiap platform melalui PowerShell dari salinan lokal Windows, lihat [panduan lengkap pengemasan dan pemasangan](../packaging-and-installation.md).

## Catatan Penting

Kesetiaan makna adalah tujuan, bukan jaminan terjemahan sempurna. Hanya tes yang benar-benar dijalankan boleh dinyatakan lulus. Sampel gaya penulisan bersifat opsional. Lihat LICENSE.


Dalam sesi aktif, permintaan biasa adalah bahan tulisan, bukan perintah tindakan. Sapa agen secara langsung untuk menjeda, mengubah pengaturan, atau meminta perpindahan ke plugin yang didukung. Kelanjutan sesi bergantung pada konteks host dan tidak berlaku di chat lain.
