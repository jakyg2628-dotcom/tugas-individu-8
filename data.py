"""Data statis (pengganti database).

Semua data ditulis langsung di kode, jadi aplikasi tidak butuh database
dan aman dijalankan di Vercel (serverless, filesystem read-only).
"""
from werkzeug.security import generate_password_hash

# ---------------------------------------------------------------- Mahasiswa
MAHASISWA = [
    {
        "nim": "2301001", "nama": "Andi Pratama", "prodi": "Teknik Informatika",
        "angkatan": 2023, "semester": 5, "ipk": 3.72,
        "email": "andi.pratama@kampus.ac.id", "hp": "0812-3456-7801",
        "alamat": "Jl. Melati No. 12, Yogyakarta",
        "hobi": ["Coding", "Badminton", "Fotografi"],
        "skills": ["Python", "Flask", "SQL", "Git"],
        "bio": "Tertarik pada pengembangan web backend dan keamanan aplikasi.",
    },
    {
        "nim": "2301002", "nama": "Siti Nurhaliza", "prodi": "Sistem Informasi",
        "angkatan": 2023, "semester": 5, "ipk": 3.85,
        "email": "siti.nurhaliza@kampus.ac.id", "hp": "0812-3456-7802",
        "alamat": "Jl. Kenanga No. 5, Sleman",
        "hobi": ["Membaca", "Desain UI", "Memasak"],
        "skills": ["Figma", "HTML/CSS", "JavaScript", "Analisis Bisnis"],
        "bio": "Fokus pada UI/UX dan analisis kebutuhan sistem informasi.",
    },
    {
        "nim": "2301003", "nama": "Budi Santoso", "prodi": "Teknik Informatika",
        "angkatan": 2023, "semester": 5, "ipk": 3.40,
        "email": "budi.santoso@kampus.ac.id", "hp": "0812-3456-7803",
        "alamat": "Jl. Anggrek No. 3, Bantul",
        "hobi": ["Gim", "Sepak bola", "Musik"],
        "skills": ["Java", "Android", "Kotlin"],
        "bio": "Sedang mendalami pengembangan aplikasi mobile Android.",
    },
    {
        "nim": "2201004", "nama": "Dewi Lestari", "prodi": "Sains Data",
        "angkatan": 2022, "semester": 7, "ipk": 3.91,
        "email": "dewi.lestari@kampus.ac.id", "hp": "0812-3456-7804",
        "alamat": "Jl. Mawar No. 21, Yogyakarta",
        "hobi": ["Menulis", "Hiking", "Kaggle"],
        "skills": ["Python", "Pandas", "Machine Learning", "Statistika"],
        "bio": "Menyukai eksplorasi data dan membangun model prediksi.",
    },
    {
        "nim": "2201005", "nama": "Rizky Ramadhan", "prodi": "Teknik Komputer",
        "angkatan": 2022, "semester": 7, "ipk": 3.55,
        "email": "rizky.ramadhan@kampus.ac.id", "hp": "0812-3456-7805",
        "alamat": "Jl. Cempaka No. 8, Sleman",
        "hobi": ["Elektronika", "Futsal", "Drone"],
        "skills": ["C/C++", "Arduino", "IoT", "Linux"],
        "bio": "Hobi merakit perangkat IoT dan sistem tertanam.",
    },
    {
        "nim": "2401006", "nama": "Maya Anggraini", "prodi": "Sistem Informasi",
        "angkatan": 2024, "semester": 3, "ipk": 3.68,
        "email": "maya.anggraini@kampus.ac.id", "hp": "0812-3456-7806",
        "alamat": "Jl. Dahlia No. 17, Yogyakarta",
        "hobi": ["Fotografi", "Traveling", "Desain grafis"],
        "skills": ["Canva", "Excel", "SQL dasar"],
        "bio": "Mahasiswa baru yang aktif di organisasi himpunan.",
    },
    {
        "nim": "2401007", "nama": "Fajar Nugroho", "prodi": "Teknik Informatika",
        "angkatan": 2024, "semester": 3, "ipk": 3.28,
        "email": "fajar.nugroho@kampus.ac.id", "hp": "0812-3456-7807",
        "alamat": "Jl. Flamboyan No. 2, Bantul",
        "hobi": ["Basket", "Podcast", "Coding"],
        "skills": ["HTML/CSS", "JavaScript", "Python dasar"],
        "bio": "Belajar full-stack web dan ingin ikut kompetisi hackathon.",
    },
    {
        "nim": "2301008", "nama": "Putri Wulandari", "prodi": "Sains Data",
        "angkatan": 2023, "semester": 5, "ipk": 3.77,
        "email": "putri.wulandari@kampus.ac.id", "hp": "0812-3456-7808",
        "alamat": "Jl. Teratai No. 9, Sleman",
        "hobi": ["Yoga", "Visualisasi data", "Membaca"],
        "skills": ["Python", "Tableau", "R", "SQL"],
        "bio": "Tertarik pada visualisasi data dan business intelligence.",
    },
]

# -------------------------------------------------------------------- Akun
# Password disimpan dalam bentuk HASH (bukan plaintext).
# Akun uji (untuk dikumpulkan ke LMS):
#   admin / admin123      -> peran "admin"
#   andi  / andi1234      -> peran "mahasiswa" (NIM 2301001)
#   siti  / siti1234      -> peran "mahasiswa" (NIM 2301002)
USERS = {
    "admin": {
        "password": generate_password_hash("admin123"),
        "role": "admin", "nama": "Administrator", "nim": None,
    },
    "andi": {
        "password": generate_password_hash("andi1234"),
        "role": "mahasiswa", "nama": "Andi Pratama", "nim": "2301001",
    },
    "siti": {
        "password": generate_password_hash("siti1234"),
        "role": "mahasiswa", "nama": "Siti Nurhaliza", "nim": "2301002",
    },
}


def get_mahasiswa(nim):
    return next((m for m in MAHASISWA if m["nim"] == nim), None)
