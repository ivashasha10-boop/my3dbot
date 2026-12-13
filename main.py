import os
from flask import Flask, request

app = Flask(__name__)

HTML = """
<html><head><meta charset='utf-8'><meta name='viewport' content='width=device-width, initial-scale=1'>
<title>My3dbot - 3D модели</title>
<style>
body{font-family:Arial;background:#7c3aed;color:white;text-align:center;padding:20px;margin:0}
.box{background:white;color:#333;max-width:500px;margin:20px auto;padding:25px;border-radius:20px;box-shadow:0 10px 30px rgba(0,0,0,0.3)}
input{width:90%;padding:14px;border-radius:12px;border:2px solid #7c3aed;font-size:16px}
button{background:#facc15;border:none;padding:13px 25px;border-radius:12px;font-size:18px;font-weight:bold;margin-top:12px;cursor:pointer}
.card{margin-top:20px;background:#fef3c7;padding:16px;border-radius:15px}
.small{opacity:0.8;font-size:14px}
</style></head>
<body>
<h1>🐝 My3dbot</h1>
<p>Напиши слово — получи 3D-модель!</p>
<div class='box'>
<form method='POST'>
<input name='prompt' placeholder='Например: пчёлка, дракон, машинка' required>
<br><button type='submit'>✨ Сделать 3D-модель</button>
</form>
{result}
</div>
<p class='small'>Сделано Иваном • My3dbot © 2026</p>
</body></html>
"""

@app.route('/', methods=['GET','POST'])
def home():
    result = ""
    if request.method == 'POST':
        prompt = request.form.get('prompt','')
        result = f"<div class='card'><h2>Готово! ✅</h2><p>Твоя модель: <b>{prompt}</b></p><p>🐝 Скоро тут будет кнопка скачать STL файл!</p></div>"
    return HTML.replace("{result}", result)

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)
