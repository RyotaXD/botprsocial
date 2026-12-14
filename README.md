# PR.SOCIAL Instagram Automation (`botprsocial`)

Script otomatisasi tugas **Instagram** (Follow, Like, dan Comment) untuk platform **PR.SOCIAL** berbasis Python & Cython dengan eksekusi langsung melalui endpoint GraphQL Instagram, dashboard terminal real-time, serta sistem aktivasi lisensi per perangkat.

---

## Fitur Utama

* **Eksekusi GraphQL Instagram:** Mendukung tugas `Follow`, `Like`, dan `Comment` secara otomatis dengan ekstraksi token & `doc_id` dinamis.
* **Dashboard Terminal Live:** Menampilkan status pengerjaan bertahap (`Start → Eksekusi → Jeda → Verifikasi`), saldo aktif, saldo pending, durasi runtime, dan riwayat sesi.
* **Auto-Retry & Anti-Idle:** Penanganan otomatis saat rate-limit (`429`), pergantian akun utama (`409`), penyegaran sesi, serta dukungan `termux-wake-lock` agar tetap berjalan saat layar HP mati.
* **Proteksi Lisensi Device ID:** Sistem aktivasi berbasis Device ID unik dengan pilihan paket durasi dan konfirmasi langsung ke WhatsApp Admin.
* **Compiled C-Extension (`.so`):** Kode inti dikompilasi menjadi ekstensi native (`botprsocial.cpython-*.so`) untuk menjaga keamanan dan performa di Termux maupun Linux.

---

## Paket Lisensi & Order

| Durasi | Harga |
| :--- | :--- |
| **7 Days** | Rp 15.000 (`15K`) |
| **30 Days** | Rp 25.000 (`25K`) |

1. Jalankan script dengan perintah `python run.py`.
2. Pilih menu **`2` (Beli / Request Lisensi ke Admin)**, pilih durasi paket, dan masukkan username kamu.
3. Sistem akan otomatis mengarahkan ke WhatsApp Admin (`62895428421402`) beserta **ID Request** dan **Device ID** untuk aktivasi.
4. Setelah mendapatkan **License Key**, pilih menu **`1` (Aktivasi / Login dengan License Key)**.

---

## Instalasi & Build (Termux)

Pastikan package compiler C (`clang`) sudah terpasang di Termux sebelum melakukan build:

```bash
pkg update && pkg upgrade -y
pkg install python clang git -y
```

Clone repository ini lalu instal dependensi dan compile ekstensi Cython-nya:

```bash
git clone [https://github.com/RyotaXD/botprsocial.git](https://github.com/RyotaXD/botprsocial.git)
cd botprsocial
pip install -r requirements.txt setuptools
python setup.py build_ext --inplace
```

---

## Cara Menjalankan

Setelah proses build selesai dan file `botprsocial.cpython-*.so` terbentuk, jalankan launcher:

```bash
python run.py
```

### Daftar Perintah di Menu Utama

| Perintah | Keterangan |
| :--- | :--- |
| `start` | Memulai worker otomatisasi tugas Instagram |
| `info` | Menampilkan status akun PR.SOCIAL, Instagram, saldo, dan pengaturan |
| `relog` | Memperbarui cookie login PR.SOCIAL |
| `reig` | Memperbarui cookie login Instagram |
| `check` | Melihat riwayat tugas (`history.log`) dan log debug (`debug_ig.log`) |
| `reset` | Menghapus cache `social_account_id` |
| `clear` | Membersihkan tampilan layar terminal |
| `exit` | Keluar dari program |

---

## Persiapan Cookie

* **Cookie PR.SOCIAL:** Login ke `https://pr.social/dashboard` melalui browser, lalu salin header `Cookie` dari DevTools / Network Inspector.
* **Cookie Instagram:** Gunakan **Kiwi Browser** atau **Chrome** dengan ekstensi **CookieDough**, login ke akun Instagram yang terdaftar di PR.SOCIAL, lalu salin seluruh cookie-nya.

---

## Author

* **GitHub:** https://github.com/RyotaXD
