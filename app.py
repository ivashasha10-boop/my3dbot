import html
import os
from flask import Flask, request, send_file

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html lang="ru">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>My3dbot - 3D модели</title>
  <style>
    body{font-family:Arial,sans-serif;background:#7c3aed;color:white;text-align:center;padding:20px;margin:0}
    .box{background:white;color:#333;max-width:500px;margin:20px auto;padding:25px;border-radius:20px;box-shadow:0 10px 30px rgba(0,0,0,0.3)}
    input{width:90%;padding:14px;border-radius:12px;border:2px solid #7c3aed;font-size:16px;box-sizing:border-box}
    button{background:#facc15;border:none;padding:13px 25px;border-radius:12px;font-size:18px;font-weight:bold;margin-top:12px;cursor:pointer}
    .card{margin-top:20px;background:#fef3c7;padding:16px;border-radius:15px}
    .btn-dl{display:inline-block;margin-top:12px;background:#7c3aed;color:white;text-decoration:none;padding:12px 22px;border-radius:12px;font-weight:bold;font-size:16px}
    .small{opacity:0.8;font-size:14px}
  </style>
</head>
<body>
  <h1>🐝 My3dbot</h1>
  <p>Напиши слово — получи 3D-модель!</p>
  <div class="box">
    <form method="POST">
      <input name="prompt" placeholder="Например: куб, пирамида, подставка" required>
      <br><button type="submit">✨ Сделать 3D-модель</button>
    </form>
    {result}
  </div>
  <p class="small">Сделано Иваном • My3dbot © 2026</p>
</body>
</html>
"""


def write_triangle(f, n, v1, v2, v3):
    f.write(f"  facet normal {n[0]} {n[1]} {n[2]}\n")
    f.write("    outer loop\n")
    for v in (v1, v2, v3):
        f.write(f"      vertex {v[0]} {v[1]} {v[2]}\n")
    f.write("    endloop\n")
    f.write("  endfacet\n")


def make_stl_file(shape: str, filepath: str):
    s = 25.0
    with open(filepath, "w", encoding="utf-8") as f:
        f.write(f"solid {shape}\n")

        if "пирамид" in shape:
            # Пирамида с квадратным основанием
            p0 = (0.0, 0.0, 0.0)
            p1 = (s, 0.0, 0.0)
            p2 = (s, s, 0.0)
            p3 = (0.0, s, 0.0)
            top = (s / 2, s / 2, s)
            faces = [
                ((0, 0, -1), p0, p2, p1),
                ((0, 0, -1), p0, p3, p2),
                ((0, -1, 0.5), p0, p1, top),
                ((1, 0, 0.5), p1, p2, top),
                ((0, 1, 0.5), p2, p3, top),
                ((-1, 0, 0.5), p3, p0, top),
            ]
        else:
            # По умолчанию делаем куб (или плоскую подставку, если написать "подставка")
            h = 5.0 if "подставк" in shape else s
            p000, p100, p110, p010 = (0, 0, 0), (s, 0, 0), (s, s, 0), (0, s, 0)
            p001, p101, p111, p011 = (0, 0, h), (s, 0, h), (s, s, h), (0, s, h)
            faces = [
                ((0, 0, -1), p000, p010, p110), ((0, 0, -1), p000, p110, p100),
                ((0, 0, 1), p001, p101, p111), ((0, 0, 1), p001, p111, p011),
                ((0, -1, 0), p000, p100, p101), ((0, -1, 0), p000, p101, p001),
                ((0, 1, 0), p010, p011, p111), ((0, 1, 0), p010, p111, p110),
                ((-1, 0, 0), p000, p001, p011), ((-1, 0, 0), p000, p011, p010),
                ((1, 0, 0), p100, p110, p111), ((1, 0, 0), p100, p111, p101),
            ]

        for n, v1, v2, v3 in faces:
            write_triangle(f, n, v1, v2, v3)

        f.write(f"endsolid {shape}\n")


@app.route("/", methods=["GET", "POST"])
def home():
    result = ""
    if request.method == "POST":
        prompt = request.form.get("prompt", "").strip()
        safe_prompt = html.escape(prompt)
        shape_key = prompt.lower()
        result = (
            f"<div class='card'>"
            f"<h2>Готово! ✅</h2>"
            f"<p>Твоя модель: <b>{safe_prompt}</b></p>"
            f"<a class='btn-dl' href='/download?shape={html.escape(shape_key)}'>⬇️ Скачать STL файл</a>"
            f"</div>"
        )
    return HTML.replace("{result}", result)


@app.route("/download")
def download_stl():
    shape = request.args.get("shape", "cube").strip().lower()
    filepath = "/tmp/model.stl"
    make_stl_file(shape, filepath)
    return send_file(filepath, as_attachment=True, download_name="my3dbot_model.stl")


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)
