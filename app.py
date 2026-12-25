from flask import Flask, send_from_directory, redirect

app = Flask(__name__)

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

@app.route("/about")
def about():
    return "<h1>MANIMARSH</h1><a href='/'>صفحه اصلی</a>"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
