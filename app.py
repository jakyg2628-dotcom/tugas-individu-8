import secrets
from functools import wraps

from flask import (Flask, abort, flash, redirect, render_template, request,
                   session, url_for)
from flask_jwt_extended import (JWTManager, create_access_token, get_jwt,
                                get_jwt_identity, jwt_required)
from werkzeug.security import check_password_hash

from config import Config
from data import MAHASISWA, USERS, get_mahasiswa

# Vercel mencari objek bernama `app` di file app.py
app = Flask(__name__)
app.config.from_object(Config)
jwt = JWTManager(app)


# ------------------------------------------------------------ Decorator
def login_required(f):
    @wraps(f)
    def wrapper(*args, **kwargs):
        if "username" not in session:
            flash("Silakan login dahulu", "warning")
            return redirect(url_for("login"))
        return f(*args, **kwargs)
    return wrapper


def role_required(*roles):
    def decorator(f):
        @wraps(f)
        def wrapper(*args, **kwargs):
            if session.get("role") not in roles:
                abort(403)
            return f(*args, **kwargs)
        return wrapper
    return decorator


# ------------------------------------------------------------------ CSRF
def csrf_token():
    if "_csrf" not in session:
        session["_csrf"] = secrets.token_hex(16)
    return session["_csrf"]


app.jinja_env.globals["csrf_token"] = csrf_token


@app.before_request
def verify_csrf():
    if request.method == "POST" and not request.path.startswith("/api/"):
        sent = request.form.get("_csrf", "")
        if not sent or not secrets.compare_digest(sent, session.get("_csrf", "")):
            abort(400)


# ---------------------------------------------------------------- Halaman
@app.route("/")
def index():
    if "username" in session:
        return redirect(url_for("beranda"))
    return redirect(url_for("login"))


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        u = request.form.get("username", "").strip().lower()
        p = request.form.get("password", "")
        user = USERS.get(u)
        if user and check_password_hash(user["password"], p):
            session.clear()
            session.permanent = True
            session["username"] = u
            session["role"] = user["role"]
            session["nama"] = user["nama"]
            session["nim"] = user["nim"]
            flash("Login berhasil", "success")
            return redirect(url_for("beranda"))
        # Pesan umum: jangan beri tahu mana yang salah
        flash("Username atau password salah", "danger")
    return render_template("login.html")


@app.route("/logout")
def logout():
    session.clear()
    flash("Anda sudah logout", "info")
    return redirect(url_for("login"))


@app.route("/beranda")
@login_required
def beranda():
    """Admin -> dashboard semua mahasiswa; mahasiswa -> profil sendiri."""
    if session["role"] == "admin":
        return redirect(url_for("admin_dashboard"))
    return redirect(url_for("profil"))


@app.route("/profil")
@login_required
@role_required("mahasiswa")
def profil():
    mhs = get_mahasiswa(session["nim"])
    if not mhs:
        abort(404)
    return render_template("profil.html", m=mhs, own=True)


@app.route("/admin")
@login_required
@role_required("admin")
def admin_dashboard():
    q = request.args.get("q", "").strip().lower()
    prodi = request.args.get("prodi", "")
    data = [m for m in MAHASISWA
            if (not q or q in m["nama"].lower() or q in m["nim"])
            and (not prodi or m["prodi"] == prodi)]
    stats = {
        "total": len(MAHASISWA),
        "prodi": len({m["prodi"] for m in MAHASISWA}),
        "ipk": round(sum(m["ipk"] for m in MAHASISWA) / len(MAHASISWA), 2),
    }
    daftar_prodi = sorted({m["prodi"] for m in MAHASISWA})
    return render_template("dashboard.html", data=data, stats=stats,
                           q=q, prodi=prodi, daftar_prodi=daftar_prodi)


@app.route("/admin/mahasiswa/<nim>")
@login_required
@role_required("admin")
def admin_detail(nim):
    mhs = get_mahasiswa(nim)
    if not mhs:
        abort(404)
    return render_template("profil.html", m=mhs, own=False)


# -------------------------------------------------------------- API (JWT)
@app.post("/api/login")
def api_login():
    data = request.get_json(silent=True) or {}
    user = USERS.get(str(data.get("username", "")).lower())
    if not user or not check_password_hash(user["password"], data.get("password", "")):
        return {"msg": "Login gagal"}, 401
    token = create_access_token(
        identity=data["username"].lower(),
        additional_claims={"role": user["role"], "nim": user["nim"]},
    )
    return {"access_token": token, "token_type": "Bearer", "expires_in": 3600}


@app.get("/api/profil")
@jwt_required()
def api_profil():
    """Profil milik pemilik token (mahasiswa). Admin tidak punya profil."""
    claims = get_jwt()
    mhs = get_mahasiswa(claims.get("nim")) if claims.get("nim") else None
    if not mhs:
        return {"msg": "Akun ini tidak memiliki profil mahasiswa"}, 404
    return {"username": get_jwt_identity(), "role": claims["role"], "profil": mhs}


@app.get("/api/mahasiswa")
@jwt_required()
def api_mahasiswa():
    """Daftar semua mahasiswa: hanya peran admin (otorisasi -> 403)."""
    if get_jwt().get("role") != "admin":
        return {"msg": "Forbidden: khusus admin"}, 403
    return {"total": len(MAHASISWA), "data": MAHASISWA}


# ----------------------------------------------------------- Error handler
@app.errorhandler(400)
def bad_request(e):
    return render_template("error.html", kode=400,
                           pesan="Permintaan tidak valid. Muat ulang halaman lalu coba lagi."), 400


@app.errorhandler(403)
def forbidden(e):
    return render_template("error.html", kode=403,
                           pesan="Anda tidak punya izin untuk membuka halaman ini."), 403


@app.errorhandler(404)
def not_found(e):
    if request.path.startswith("/api/"):
        return {"msg": "Tidak ditemukan"}, 404
    return render_template("error.html", kode=404, pesan="Halaman tidak ditemukan."), 404


if __name__ == "__main__":
    app.run(debug=True)
