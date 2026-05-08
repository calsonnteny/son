# ============================================================
#  DATA DIRIMU — Edit bagian ini sesuai informasimu!
# ============================================================

PROFILE = {
    # --- BIODATA UTAMA ---
    "name": "Nama Lengkapmu",
    "nickname": "Panggilanmu",
    "title": "Full Stack Developer",          # Jabatan / profesi
    "tagline": "Membangun hal-hal yang bermakna, satu baris kode.",
    "about": (
        "Halo! Aku adalah seorang pengembang yang passionate dalam menciptakan "
        "solusi digital yang elegan dan fungsional. Dengan pengalaman di bidang "
        "pengembangan web, aku selalu berusaha memberikan hasil terbaik dalam "
        "setiap proyek yang kukerjakan."
    ),
    "location": "Sidoarjo, Jawa Timur",
    "email": "emailmu@gmail.com",
    "avatar": "avatar.jpg",                   # Taruh foto di static/images/

    # --- SOSIAL MEDIA ---
    "social": {
        "github":    "https://github.com/usernamemu",
        "linkedin":  "https://linkedin.com/in/usernamemu",
        "instagram": "https://instagram.com/usernamemu",
        "twitter":   "",                       # Kosongkan jika tidak ada
    },

    # --- SKILLS ---
    # level: 1-100 (persentase)
    "skills": [
        {"name": "Python",        "level": 85, "category": "Backend"},
        {"name": "Flask / Django","level": 75, "category": "Backend"},
        {"name": "JavaScript",    "level": 70, "category": "Frontend"},
        {"name": "HTML & CSS",    "level": 80, "category": "Frontend"},
        {"name": "MySQL / SQLite","level": 65, "category": "Database"},
        {"name": "Git & GitHub",  "level": 75, "category": "Tools"},
        {"name": "REST API",      "level": 70, "category": "Backend"},
        {"name": "Linux",         "level": 60, "category": "Tools"},
    ],

    # --- PENGALAMAN ---
    "experiences": [
        {
            "role":    "Backend Developer",
            "company": "Nama Perusahaan / Freelance",
            "period":  "Jan 2024 – Sekarang",
            "desc":    "Mengembangkan REST API menggunakan Python & Flask untuk sistem manajemen internal.",
        },
        {
            "role":    "Web Developer Intern",
            "company": "Startup XYZ",
            "period":  "Jul 2023 – Des 2023",
            "desc":    "Membangun fitur frontend dan backend untuk aplikasi e-commerce menggunakan Django.",
        },
        {
            "role":    "Freelance Developer",
            "company": "Self-Employed",
            "period":  "2022 – 2023",
            "desc":    "Mengerjakan berbagai proyek website untuk klien UMKM lokal.",
        },
    ],

    # --- PENDIDIKAN ---
    "education": [
        {
            "degree":  "S1 Teknik Informatika",
            "school":  "Universitas Contoh",
            "period":  "2020 – 2024",
            "desc":    "Fokus pada pengembangan perangkat lunak dan sistem informasi.",
        },
    ],
}
