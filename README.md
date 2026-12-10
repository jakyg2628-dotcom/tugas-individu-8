# Profil Mahasiswa (tanpa database)

Tugas Individu 8 – Autentikasi, Otorisasi & Deployment (Flask).
Data mahasiswa ditulis di `data.py`, jadi **tidak butuh database** dan langsung jalan di Vercel.

## Fitur (sesuai tugas)
1. Login & logout berbasis session, password ter-hash (scrypt).
2. Dua peran: `admin` dan `mahasiswa`, dengan decorator `login_required` dan `role_required` (403 jika peran tidak sesuai).
3. API terlindungi JWT: `POST /api/login`, `GET /api/profil`, `GET /api/mahasiswa` (khusus admin).
4. Rahasia dari environment variable (`.env` tidak di-push, ada `.env.example`).
5. Siap deploy ke Vercel (HTTPS otomatis).

## Akun uji
| Username | Password | Peran |
|---|---|---|
| admin | admin123 | admin |
| andi | andi1234 | mahasiswa |
| siti | siti1234 | mahasiswa |

## Jalankan lokal
```bash
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env        # lalu isi SECRET_KEY & JWT_SECRET_KEY
python app.py
```
Buat kunci acak: `python -c "import secrets; print(secrets.token_hex(32))"`

## Deploy ke Vercel
1. Push folder ini ke GitHub (pastikan `.env` tidak ikut).
2. Buka vercel.com → **Add New → Project** → pilih repository.
3. Framework akan terdeteksi sebagai Flask. Biarkan pengaturan bawaan.
4. Buka **Environment Variables**, tambahkan `SECRET_KEY` dan `JWT_SECRET_KEY` (nilai acak berbeda).
5. Klik **Deploy**. Aplikasi bisa diakses di `https://nama-proyek.vercel.app`.

Jika lupa mengisi variabel lalu muncul error, isi di *Settings → Environment Variables* kemudian **Redeploy**.

## Uji API
```bash
curl -X POST https://APP.vercel.app/api/login -H "Content-Type: application/json" \
     -d '{"username":"andi","password":"andi1234"}'
curl https://APP.vercel.app/api/profil -H "Authorization: Bearer <TOKEN>"
curl https://APP.vercel.app/api/mahasiswa -H "Authorization: Bearer <TOKEN_ADMIN>"   # mahasiswa → 403
```

## Struktur
```
app.py  config.py  data.py  requirements.txt  vercel.json
templates/ (base, login, dashboard, profil, error)
```
