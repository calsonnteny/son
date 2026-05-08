# 🚀 Portfolio Pribadi — Python Flask

Website portofolio pribadi yang dibangun dengan **Python + Flask**, desain dark editorial modern.

---

## 📁 Struktur Proyek

```
portfolio/
├── app.py              ← Server Flask utama
├── data/
│   └── profile.py      ← ✏️  EDIT INI — Data dirimu
├── templates/
│   ├── base.html       ← Layout utama
│   └── index.html      ← Semua section halaman
├── static/
│   ├── css/style.css   ← Styling
│   ├── js/main.js      ← Interaktivitas
│   └── images/         ← ⬅️  Taruh foto di sini (avatar.jpg)
├── requirements.txt
├── Procfile            ← Untuk deployment
└── README.md
```

---

## ⚙️ Cara Menjalankan (Lokal)

### 1. Clone / Download proyek ini

### 2. Buat virtual environment
```bash
python -m venv venv
source venv/bin/activate        # Mac / Linux
venv\Scripts\activate           # Windows
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Edit data dirimu
Buka `data/profile.py` dan isi semua field sesuai informasimu.

### 5. Tambahkan foto profil
Taruh file foto di `static/images/avatar.jpg`
(format: JPG/PNG, ukuran ideal: 300x300 piksel)

### 6. Jalankan!
```bash
python app.py
```

Buka browser → `http://localhost:5000`

---

## 🌐 Deploy ke Internet (Gratis)

### Option A: Render.com ⭐ (Rekomendasi)
1. Daftar di [render.com](https://render.com)
2. New → Web Service → Connect GitHub repo
3. Build Command: `pip install -r requirements.txt`
4. Start Command: `gunicorn app:app`
5. Deploy! Website langsung dapat URL publik.

### Option B: Railway.app
1. Daftar di [railway.app](https://railway.app)
2. New Project → Deploy from GitHub
3. Otomatis terdeteksi sebagai Python app
4. Deploy!

### Option C: Vercel (dengan adapter)
Perlu tambahan konfigurasi `vercel.json`.

---

## ✏️ Cara Kustomisasi

### Mengubah data profil
Edit file `data/profile.py` — semua konten ada di sana!

### Menambah section baru
1. Tambahkan data baru di `data/profile.py`
2. Kirim ke template di `app.py` (variabel di `render_template`)
3. Tambah HTML section di `templates/index.html`
4. Tambah CSS di `static/css/style.css`

### Mengubah warna
Edit CSS variables di bagian `:root` pada `static/css/style.css`:
```css
:root {
  --accent:  #c9a96e;   /* Warna emas — ganti sesuai selera */
  --bg:      #0a0a0a;   /* Warna background */
  ...
}
```

---

## 🛠️ Tech Stack

| Teknologi | Fungsi |
|-----------|--------|
| Python 3.10+ | Backend language |
| Flask 3.x | Web framework |
| Jinja2 | HTML templating |
| Vanilla CSS | Styling & animasi |
| Vanilla JS | Interaktivitas |
| Gunicorn | Production server |

---

## 📸 Fitur

- ✅ Dark editorial design
- ✅ Animasi scroll reveal
- ✅ Skill bar dengan animasi
- ✅ Counter statistik animasi
- ✅ Responsive (mobile-friendly)
- ✅ Burger menu untuk mobile
- ✅ Siap di-deploy ke cloud

---

Dibuat dengan ❤️ menggunakan Python + Flask
