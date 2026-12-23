from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <!DOCTYPE html>
    <html lang="fa" dir="rtl">
    <head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>ARASH PRESIDENT</title>
    <style>
    *{box-sizing:border-box}
    body{margin:0;background:#080e1b;color:white;font-family:Tahoma;text-align:center}
    header{padding:25px;background:#111c30;color:#42d9ff;font-size:25px;font-weight:bold}
    main{padding:100px 20px}
    h1{font-size:48px;color:#42d9ff}
    p{color:#bdc9dc;line-height:2}
    .card{max-width:650px;margin:35px auto;background:#14223a;padding:30px;border-radius:20px}
    a{display:inline-block;background:#12b9e8;color:#071321;padding:15px 30px;border-radius:10px;text-decoration:none;font-weight:bold}
    footer{padding:25px;color:#8192aa}
    </style>
    </head>
    <body>
    <header>ARASH PRESIDENT</header>
    <main>
    <h1>رئیس کشور تو هستی!</h1>
    <p>کشورت را بساز، اقتصاد را مدیریت کن و آینده را تغییر بده.</p>
    <div class="card">
    <h2>به دنیای ریاست جمهوری خوش آمدی</h2>
    <p>مدیریت اقتصاد، ساخت مدرسه و بیمارستان، رضایت مردم و انتخابات.</p>
    <a href="/about">درباره بازی</a><br><br><a href="/download">دانلود بازی ARASH PRESIDENT (APK)</a>
    </div>
    </main>
    <footer>ARASH PRESIDENT | 2026</footer>
    </body>
    </html>
    """

@app.route("/download")
def download():
    from flask import send_from_directory
    return send_from_directory(app.root_path, "ARASH-PRESIDENT.apk", as_attachment=True)

@app.route("/about")
def about():
    return "<h1 style='text-align:center'>ARASH PRESIDENT</h1><p style='text-align:center'>یک بازی مدیریتی ایرانی در حال توسعه</p><p style='text-align:center'><a href='/'>صفحه اصلی</a></p>"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
