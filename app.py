from flask import Flask, send_from_directory, redirect, request, Response
import sqlite3, os, hmac
from datetime import datetime

app = Flask(__name__)

DB_PATH = os.environ.get("STATS_DB", "stats.db")

def record_event(event, page):
    with sqlite3.connect(DB_PATH) as db:
        db.execute("""
            CREATE TABLE IF NOT EXISTS events (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                event TEXT NOT NULL,
                page TEXT NOT NULL,
                created_at TEXT NOT NULL
            )
        """)
        db.execute(
            "INSERT INTO events(event,page,created_at) VALUES(?,?,?)",
            (event, page, datetime.utcnow().isoformat())
        )

def admin_required():
    user = os.environ.get("ADMIN_USER")
    password = os.environ.get("ADMIN_PASSWORD")
    auth = request.authorization

    if not user or not password:
        return False

    return bool(
        auth
        and hmac.compare_digest(auth.username or "", user)
        and hmac.compare_digest(auth.password or "", password)
    )

@app.route("/admin")
def admin():
    if not admin_required():
        return Response(
            "ورود مدیر لازم است",
            401,
            {"WWW-Authenticate": 'Basic realm="MANIMARSH ADMIN"'}
        )

    with sqlite3.connect(DB_PATH) as db:
        total = db.execute(
            "SELECT COUNT(*) FROM events WHERE event='view'"
        ).fetchone()[0]

        downloads = db.execute(
            "SELECT COUNT(*) FROM events WHERE event='download'"
        ).fetchone()[0]

        daily = db.execute(
            """SELECT COUNT(*) FROM events
            WHERE event='view' AND date(created_at)=date('now')"""
        ).fetchone()[0]

        monthly = db.execute(
            """SELECT COUNT(*) FROM events
            WHERE event='view'
            AND strftime('%Y-%m',created_at)=strftime('%Y-%m','now')"""
        ).fetchone()[0]

        popular = db.execute(
            """SELECT page,COUNT(*) AS n FROM events
            WHERE event='download' GROUP BY page
            ORDER BY n DESC"""
        ).fetchall()

    rows = "".join(
        f"<tr><td>{page}</td><td>{count}</td></tr>"
        for page, count in popular
    )

    return f"""
    <!DOCTYPE html>
    <html lang="fa" dir="rtl">
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>MANIMARSH ADMIN</title>
    <style>
    body{{background:#080e1b;color:white;font-family:Tahoma;padding:25px}}
    h1,h2{{color:#42d9ff}}
    .grid{{display:grid;grid-template-columns:repeat(auto-fit,minmax(160px,1fr));gap:15px}}
    .card{{background:#14223a;padding:25px;border-radius:15px}}
    .number{{font-size:30px;color:#42d9ff}}
    table{{width:100%;margin-top:20px;background:#14223a;padding:15px}}
    td{{padding:12px;border-bottom:1px solid #263d5e}}
    </style>
    <h1>MANIMARSH ADMIN</h1>
    <p>داشبورد مدیریت سایت</p>
    <div class="grid">
      <div class="card">کل بازدیدها<div class="number">{total}</div></div>
      <div class="card">بازدید امروز<div class="number">{daily}</div></div>
      <div class="card">بازدید ماه<div class="number">{monthly}</div></div>
      <div class="card">دانلودها<div class="number">{downloads}</div></div>
    </div>
    <h2>دانلود بازی‌ها</h2>
    <table>{rows}</table>
    <h2>درآمد تبلیغات</h2>
    <p>۰ تومان — هنوز شبکه تبلیغاتی متصل نشده است.</p>
    </html>
    """



@app.route("/")
def home():
    return """
<!DOCTYPE html>
<html lang="fa" dir="rtl">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>MANIMARSH</title>
<style>
*{box-sizing:border-box}
body{margin:0;background:#080e1b;color:white;font-family:Tahoma}
header{text-align:center;padding:35px 15px;background:#111c30;border-bottom:2px solid #12b9e8}
header h1{color:#42d9ff;font-size:36px;margin:0}
header p{color:#bdc9dc}
nav{display:flex;justify-content:center;gap:12px;padding:20px;flex-wrap:wrap}
nav a,.download{background:#12b9e8;color:#071321;padding:13px 22px;border-radius:10px;text-decoration:none;font-weight:bold}
section{padding:35px 20px;max-width:1000px;margin:auto}
h2{color:#42d9ff;border-bottom:1px solid #263d5e;padding-bottom:15px}
.games{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:20px}
.card{background:#14223a;border:1px solid #263d5e;border-radius:18px;padding:25px;text-align:center}
.card h3{font-size:21px;color:#fff}
.card p{color:#bdc9dc;line-height:2}
.download{display:block;margin-top:20px}
.disabled{background:#45546a;color:#cbd5e1;pointer-events:none}
footer{text-align:center;padding:30px;color:#8192aa}
</style>

<style>
.studio-credit {
  color: #8da7ff;
  font-size: 13px;
  margin: 8px 0 14px;
}
.studio-credit strong {
  color: #00d9ff;
  letter-spacing: 1px;
}
</style>

</head>
<body>
<header>
<h1>MANIMARSH</h1>
<p>مرکز رسمی بازی‌های ساخته‌شده توسط آرش</p>
</header>
<nav>
<a href="/register">ثبت‌نام</a>
<a href="/login">ورود</a>
<a href="#windows">بازی‌های ویندوز</a>
<a href="#mobile">بازی‌های موبایل</a>
</nav>
<section id="windows">
<h2>بازی‌های ویندوز</h2>
<div class="games">
<div class="card">
<h3>ARASH LIFE: ULTRA REALITY</h3>
<p class="studio-credit">ساخته شده توسط <strong>MANIMARSH</strong></p>
<p>شبیه‌ساز زندگی فوق‌واقع‌گرایانه در کشوری با چندین شهر بزرگ.</p>
<p>گرافیک سینمایی | دوربین اول‌شخص و سوم‌شخص</p>
<a class="download disabled">در حال ساخت</a>
</div>
<div class="card">
<h3>ARASH CITY ONLINE</h3>
<p class="studio-credit">ساخته شده توسط <strong>MANIMARSH</strong></p>
<p>بازی جهان‌باز کامپیوتری</p>
<a class="download disabled">به‌زودی</a>
</div>
<div class="card">
<h3>TIRBAR</h3>
<p class="studio-credit">ساخته شده توسط <strong>MANIMARSH</strong></p>
<p>بازی فوتبال و مبارزه</p>
<a class="download disabled">به‌زودی</a>
</div>
</div>
</section>
<section id="mobile">
<h2>بازی‌های موبایل</h2>
<div class="games">
<div class="card">
<h3>ARASH PRESIDENT</h3>
<p class="studio-credit">ساخته شده توسط <strong>MANIMARSH</strong></p>
<p>بازی مدیریت کشور، اقتصاد و شهرسازی</p>
<a class="download" href="/download">دانلود بازی APK</a>
</div>
<div class="card">
<h3>ARASH RACING TURBO</h3>
<p class="studio-credit">ساخته شده توسط <strong>MANIMARSH</strong></p>
<p>بازی مسابقه‌ای اندروید با نام اختصاصی MANIMARSH</p>
<a class="download" href="/download-racing">دانلود ARASH RACING TURBO</a>
</div>
<div class="card">
<h3>ARASH OPEN WORLD 200</h3>
<p class="studio-credit">ساخته شده توسط <strong>MANIMARSH</strong></p>
<p>بازی جهان‌باز سه‌بعدی برای اندروید از MANIMARSH</p>
<p>نسخه 1.0 | حجم 143 مگابایت</p>
<a class="download" href="/download-open-world-200">دانلود ARASH OPEN WORLD 200</a>
</div>
<div class="card">
<h3>ARASH CITY ULTRA</h3>
<p class="studio-credit">ساخته شده توسط <strong>MANIMARSH</strong></p>
<p>بازی جهان‌باز شهری و نقش‌آفرینی سه‌بعدی از MANIMARSH</p>
<p>نسخه آزمایشی 1.0 | اندروید ARM64 | حجم 27 مگابایت</p>
<a class="download" href="/download-arash-city">دانلود ARASH CITY ULTRA</a>
</div>
<div class="card">
<h3>MANIMARSH MESSENGER</h3>
<p class="studio-credit">ساخته شده توسط <strong>MANIMARSH</strong></p>
<p>پیام‌رسان اختصاصی MANIMARSH با قابلیت گفتگو و تماس صوتی</p>
<p>نسخه 1.0.0 | اندروید | حجم 177.6 مگابایت</p>
<a class="download" href="/download-manimarsh-messenger">دانلود MANIMARSH MESSENGER</a>
</div>

</div>
</section>
<footer>MANIMARSH | 2026ساخته شده توسط MANIMARSH | MANIMARSH GAME STUDIO</footer>
</body>
</html>
"""

@app.route("/download")
def download():
    return send_from_directory(app.root_path, "ARASH-PRESIDENT.apk", as_attachment=True)


@app.route("/download-racing")
def download_racing():
    return send_from_directory(app.root_path, "ARASH-RACING-TURBO.apk", as_attachment=True)

@app.route("/download-open-world-200")
def download_open_world_200():
    return redirect(
        "https://github.com/arashnajibi9657-rgb/ARASH-PRESIDENT-WEBSITE/releases/download/v1.0-open-world-200/ARASH-OPEN-WORLD-200.apk",
        code=302
    )



@app.route("/download-arash-city")
def download_arash_city():
    return redirect(
        "https://github.com/arashnajibi9657-rgb/ARASH-PRESIDENT-WEBSITE/releases/download/arash-city-ultra-v1.0.0/ARASH_CITY_ULTRA.apk",
        code=302
    )

@app.route("/download-manimarsh-messenger")
def download_manimarsh_messenger():
    return redirect(
        "https://github.com/arashnajibi9657-rgb/ARASH-PRESIDENT-WEBSITE/releases/download/manimarsh-messenger-v1.0.0/MANIMARSH-MESSENGER.apk",
        code=302
    )


@app.route("/about")
def about():
    return "<h1>MANIMARSH</h1><a href='/'>صفحه اصلی</a>"


# ===== MANIMARSH PUBLIC AND PRIVATE ANALYTICS =====
import uuid
from flask import jsonify, make_response
from functools import wraps

def record_event(event, page, visitor_id=None):
    with sqlite3.connect(DB_PATH) as db:
        db.execute("""
            CREATE TABLE IF NOT EXISTS events (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                event TEXT NOT NULL,
                page TEXT NOT NULL,
                created_at TEXT NOT NULL,
                visitor_id TEXT
            )
        """)
        columns = [row[1] for row in db.execute("PRAGMA table_info(events)")]
        if "visitor_id" not in columns:
            db.execute("ALTER TABLE events ADD COLUMN visitor_id TEXT")

        db.execute(
            "INSERT INTO events(event,page,created_at,visitor_id) VALUES(?,?,?,?)",
            (event, page, datetime.utcnow().isoformat(), visitor_id)
        )

def analytics_counts():
    with sqlite3.connect(DB_PATH) as db:
        total = db.execute(
            "SELECT COUNT(*) FROM events WHERE event='view'"
        ).fetchone()[0]
        today = db.execute(
            "SELECT COUNT(*) FROM events WHERE event='view' AND date(created_at)=date('now')"
        ).fetchone()[0]
        downloads = db.execute(
            "SELECT COUNT(*) FROM events WHERE event='download'"
        ).fetchone()[0]
        visitors = db.execute(
            "SELECT COUNT(DISTINCT visitor_id) FROM events WHERE event='view' AND visitor_id IS NOT NULL"
        ).fetchone()[0]
    return {
        "total_views": total,
        "today_views": today,
        "unique_visitors": visitors,
        "downloads": downloads
    }

@app.route("/api/public-stats")
def public_stats():
    return jsonify(analytics_counts())

@app.route("/admin/data")
def private_stats_data():
    if not admin_required():
        return Response(
            "ورود مدیر لازم است",
            401,
            {"WWW-Authenticate": 'Basic realm="MANIMARSH ADMIN"'}
        )

    with sqlite3.connect(DB_PATH) as db:
        popular = db.execute("""
            SELECT page, COUNT(*) FROM events
            WHERE event='download'
            GROUP BY page ORDER BY COUNT(*) DESC
        """).fetchall()

        recent = db.execute("""
            SELECT event, page, created_at
            FROM events ORDER BY id DESC LIMIT 30
        """).fetchall()

    return jsonify({
        "summary": analytics_counts(),
        "popular_downloads": popular,
        "recent_events": recent
    })

# Track page visits and downloads without collecting IP addresses.
def install_tracking(endpoint, event, page):
    original = app.view_functions[endpoint]

    @wraps(original)
    def tracked(*args, **kwargs):
        visitor_id = request.cookies.get("manimarsh_visitor")
        new_visitor = not visitor_id
        if new_visitor:
            visitor_id = str(uuid.uuid4())

        record_event(event, page, visitor_id)
        result = make_response(original(*args, **kwargs))

        if new_visitor:
            result.set_cookie(
                "manimarsh_visitor",
                visitor_id,
                max_age=31536000,
                httponly=True,
                secure=True,
                samesite="Lax"
            )
        return result

    app.view_functions[endpoint] = tracked

install_tracking("home", "view", "/")
install_tracking("download", "download", "ARASH PRESIDENT")
install_tracking("download_racing", "download", "ARASH RACING TURBO")
install_tracking("download_open_world_200", "download", "ARASH OPEN WORLD 200")
install_tracking("download_arash_city", "download", "ARASH CITY ULTRA")
install_tracking("download_manimarsh_messenger", "download", "MANIMARSH MESSENGER")

# Add a public statistics panel to the homepage.
_original_home = app.view_functions["home"]

@wraps(_original_home)
def home_with_public_stats(*args, **kwargs):
    response = make_response(_original_home(*args, **kwargs))
    html = response.get_data(as_text=True)
    panel = """
<section style="max-width:1000px;margin:25px auto;padding:25px 20px">
<h2>آمار زنده MANIMARSH</h2>
<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(140px,1fr));gap:12px">
<div class="card">کل بازدیدها <h3 id="ms-total">...</h3></div>
<div class="card">بازدید امروز <h3 id="ms-today">...</h3></div>
<div class="card">بازدیدکنندگان یکتا <h3 id="ms-visitors">...</h3></div>
<div class="card">دانلودها <h3 id="ms-downloads">...</h3></div>
</div>
<p style="color:#8192aa;font-size:12px">آمار تقریبی و بدون نمایش اطلاعات شخصی</p>
</section>
<script>
fetch('/api/public-stats').then(r=>r.json()).then(s=>{
document.getElementById('ms-total').textContent=s.total_views;
document.getElementById('ms-today').textContent=s.today_views;
document.getElementById('ms-visitors').textContent=s.unique_visitors;
document.getElementById('ms-downloads').textContent=s.downloads;
}).catch(()=>{});
</script>
"""
    if "</body>" in html:
        html = html.replace("</body>", panel + "</body>", 1)
    response.set_data(html)
    return response

app.view_functions["home"] = home_with_public_stats
# ===== END ANALYTICS =====


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)


# ===== MANIMARSH USER AUTHENTICATION =====

import os
import re
import secrets
import hmac
import psycopg

from flask import (
    render_template_string, session, url_for
)
from werkzeug.security import generate_password_hash, check_password_hash

app.secret_key = os.environ.get("SECRET_KEY") or secrets.token_hex(32)
app.config["SESSION_COOKIE_HTTPONLY"] = True
app.config["SESSION_COOKIE_SAMESITE"] = "Lax"
app.config["SESSION_COOKIE_SECURE"] = True

DATABASE_URL = os.environ.get("DATABASE_URL", "")

def user_db():
    if not DATABASE_URL:
        raise RuntimeError("DATABASE_URL is not configured")

    return psycopg.connect(
        DATABASE_URL,
        sslmode=os.environ.get("PGSSLMODE", "require"),
        connect_timeout=10
    )

def ensure_users_table(db):
    db.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id BIGSERIAL PRIMARY KEY,
            username VARCHAR(30) NOT NULL,
            email VARCHAR(254) NOT NULL,
            password_hash TEXT NOT NULL,
            created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
        )
    """)
    db.execute("""
        CREATE UNIQUE INDEX IF NOT EXISTS users_username_lower_idx
        ON users (LOWER(username))
    """)
    db.execute("""
        CREATE UNIQUE INDEX IF NOT EXISTS users_email_lower_idx
        ON users (LOWER(email))
    """)

def csrf_value():
    if "csrf_token" not in session:
        session["csrf_token"] = secrets.token_urlsafe(32)
    return session["csrf_token"]

def valid_csrf():
    supplied = request.form.get("csrf_token", "")
    expected = session.get("csrf_token", "")
    return bool(expected) and hmac.compare_digest(supplied, expected)

AUTH_STYLE = """
<style>
*{box-sizing:border-box}
body{margin:0;background:#080e1b;color:white;font-family:Tahoma}
.auth{max-width:440px;margin:65px auto;padding:30px;background:#14223a;
border:1px solid #263d5e;border-radius:18px}
h1{color:#42d9ff;text-align:center}
input{width:100%;padding:14px;margin:10px 0;border:1px solid #38516f;
border-radius:9px;background:#080e1b;color:white;font-size:15px}
button{width:100%;padding:14px;margin-top:15px;border:0;border-radius:9px;
background:#12b9e8;color:#071321;font-weight:bold;font-size:16px;cursor:pointer}
a{color:#42d9ff}
p{line-height:2}
.error{color:#ff8b8b}
</style>
"""

def auth_page(title, body):
    return render_template_string("""
    <!DOCTYPE html>
    <html lang="fa" dir="rtl">
    <head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>{{ title }} | MANIMARSH</title>
    """ + AUTH_STYLE + """
    </head>
    <body>
    <main class="auth">
    <h1>MANIMARSH</h1>
    """ + body + """
    <p><a href="/">بازگشت به سایت</a></p>
    </main>
    </body>
    </html>
    """, title=title)

REGISTER_HTML = """
<h2>ساخت حساب کاربری</h2>
{% if error %}<p class="error">{{ error }}</p>{% endif %}
<form method="POST">
<input type="hidden" name="csrf_token" value="{{ csrf }}">
<input name="username" placeholder="نام کاربری" minlength="3"
maxlength="30" required autocomplete="username">
<input name="email" type="email" placeholder="ایمیل" maxlength="254"
required autocomplete="email">
<input name="password" type="password" placeholder="رمز عبور"
minlength="10" required autocomplete="new-password">
<input name="confirm" type="password" placeholder="تکرار رمز عبور"
minlength="10" required autocomplete="new-password">
<button type="submit">ثبت‌نام</button>
</form>
<p>حساب داری؟ <a href="/login">ورود به حساب</a></p>
"""

LOGIN_HTML = """
<h2>ورود به حساب</h2>
{% if error %}<p class="error">{{ error }}</p>{% endif %}
<form method="POST">
<input type="hidden" name="csrf_token" value="{{ csrf }}">
<input name="identity" placeholder="نام کاربری یا ایمیل" required
autocomplete="username">
<input name="password" type="password" placeholder="رمز عبور"
required autocomplete="current-password">
<button type="submit">ورود</button>
</form>
<p>حساب نداری؟ <a href="/register">ثبت‌نام کن</a></p>
"""

@app.route("/register", methods=["GET", "POST"])
def register():
    error = None

    if request.method == "POST":
        if not valid_csrf():
            return "درخواست نامعتبر است. صفحه را دوباره باز کن.", 400

        username = request.form.get("username", "").strip()
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")
        confirm = request.form.get("confirm", "")

        if not re.fullmatch(r"[A-Za-z0-9_]{3,30}", username):
            error = "نام کاربری باید ۳ تا ۳۰ کاراکتر انگلیسی، عدد یا _ باشد."
        elif not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", email):
            error = "ایمیل معتبر وارد کن."
        elif len(password) < 10:
            error = "رمز عبور باید حداقل ۱۰ کاراکتر باشد."
        elif password != confirm:
            error = "تکرار رمز عبور مطابقت ندارد."
        else:
            try:
                password_hash = generate_password_hash(password)

                with user_db() as db:
                    ensure_users_table(db)
                    db.execute(
                        """INSERT INTO users
                        (username, email, password_hash)
                        VALUES (%s, %s, %s)""",
                        (username, email, password_hash)
                    )

                session.clear()
                return redirect(url_for("login"))

            except psycopg.errors.UniqueViolation:
                error = "این نام کاربری یا ایمیل قبلاً ثبت شده است."
            except Exception:
                app.logger.exception("Registration failed")
                error = "ثبت‌نام موقتاً امکان‌پذیر نیست."

    return auth_page(
        "ثبت‌نام",
        render_template_string(
            REGISTER_HTML, error=error, csrf=csrf_value()
        )
    )

@app.route("/login", methods=["GET", "POST"])
def login():
    error = None

    if request.method == "POST":
        if not valid_csrf():
            return "درخواست نامعتبر است. صفحه را دوباره باز کن.", 400

        identity = request.form.get("identity", "").strip()
        password = request.form.get("password", "")

        try:
            with user_db() as db:
                ensure_users_table(db)
                user = db.execute(
                    """SELECT id, username, password_hash FROM users
                    WHERE LOWER(username)=LOWER(%s)
                    OR LOWER(email)=LOWER(%s) LIMIT 1""",
                    (identity, identity)
                ).fetchone()

            if user and check_password_hash(user[2], password):
                session.clear()
                session["user_id"] = user[0]
                session["username"] = user[1]
                return redirect(url_for("profile"))

            error = "نام کاربری، ایمیل یا رمز عبور اشتباه است."

        except Exception:
            app.logger.exception("Login failed")
            error = "ورود موقتاً امکان‌پذیر نیست."

    return auth_page(
        "ورود",
        render_template_string(
            LOGIN_HTML, error=error, csrf=csrf_value()
        )
    )

@app.route("/profile")
def profile():
    if not session.get("user_id"):
        return redirect(url_for("login"))

    try:
        with user_db() as db:
            ensure_users_table(db)
            user = db.execute(
                """SELECT username, email, created_at
                FROM users WHERE id=%s""",
                (session["user_id"],)
            ).fetchone()

        if not user:
            session.clear()
            return redirect(url_for("login"))

        return auth_page("پروفایل", f"""
        <h2>حساب کاربری من</h2>
        <p>نام کاربری: {user[0]}</p>
        <p>ایمیل: {user[1]}</p>
        <p>تاریخ عضویت: {user[2]}</p>
        <a href="/logout">خروج از حساب</a>
        """)

    except Exception:
        app.logger.exception("Profile failed")
        return "خطا در دریافت اطلاعات حساب.", 503

@app.route("/logout", methods=["GET", "POST"])
def logout():
    session.clear()
    return redirect(url_for("home"))


# ===== TEMPORARY DATABASE DIAGNOSTIC =====
@app.route("/_internal/db-check", methods=["POST"])
def temporary_db_check():
    supplied = request.headers.get("X-Diagnostic-Key", "")
    expected = os.environ.get("DIAGNOSTIC_KEY", "")

    if not expected:
        return "DIAGNOSTIC_KEY MISSING ON SERVER", 503

    if not hmac.compare_digest(supplied, expected):
        return "DIAGNOSTIC_KEY MISMATCH", 403

    try:
        with user_db() as db:
            ensure_users_table(db)
            db.execute("SELECT 1")
        return "POSTGRESQL CONNECTED\nUSERS TABLE READY", 200

    except Exception as exc:
        app.logger.exception("Temporary database diagnostic failed")
        return "DATABASE FAILED: " + type(exc).__name__, 500
