# MarkItDown GUI

Antarmuka web lokal untuk [MarkItDown](https://github.com/microsoft/markitdown) — tool konversi dokumen ke Markdown dari Microsoft.

---

## Persyaratan

-   Python 3.10 atau lebih baru
-   pip

---

## Instalasi

**1. Clone atau download project ini**

```bash
git clone https://github.com/microsoft/markitdown.git
```

Atau download manual, ekstrak ke folder pilihan.

**2. Install dependencies**

```bash
pip install markitdown flask pillow
```

**3. Struktur folder**

Pastikan folder terlihat seperti ini:

```
markitdown-gui/
├── app.py
├── index.html
└── static/
    └── favicon.png   (opsional)
```

---

## Cara Menjalankan

```bash
python app.py
```

Lalu buka browser dan akses:

```
http://127.0.0.1:5000
```

---

## Cara Pemakaian

1. **Upload file** — klik area drop zone atau seret file ke dalamnya
2. **Klik tombol** `Konversi → Markdown`
3. **Lihat hasil** di panel kanan
4. **Salin** hasil markdown dengan tombol `Salin`, atau
5. **Unduh** sebagai file `.md` dengan tombol `Unduh .md`
6. **Hapus file** dengan tombol `Hapus file` untuk upload ulang

---

## Format yang Didukung

| Format     | Keterangan                    |
| ---------- | ----------------------------- |
| PDF        | Dokumen PDF                   |
| DOCX       | Microsoft Word                |
| PPTX       | Microsoft PowerPoint          |
| XLSX       | Microsoft Excel               |
| HTML / HTM | Halaman web                   |
| CSV        | Data tabel                    |
| JSON       | Data terstruktur              |
| XML        | Data markup                   |
| ZIP        | Konversi isi file di dalamnya |
| EPUB       | E-book                        |
| MSG        | Email Outlook                 |

> **Catatan:** Format gambar (JPG/PNG) dan audio (WAV/MP3) membutuhkan API key AI untuk dapat dikonversi. Tanpa API key, hasil akan kosong.

---

## Menghentikan Server

Tekan `CTRL+C` di terminal.

---

## Referensi

-   [MarkItDown — Microsoft](https://github.com/microsoft/markitdown)
-   [Flask Documentation](https://flask.palletsprojects.com)
