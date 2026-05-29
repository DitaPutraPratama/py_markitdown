from flask import Flask, request, jsonify, render_template_string
import os, tempfile
from markitdown import MarkItDown

app = Flask(__name__)
md = MarkItDown()

HTML = open(os.path.join(os.path.dirname(__file__), "index.html")).read()

@app.route("/")
def index():
    return render_template_string(HTML)

@app.route("/convert", methods=["POST"])
def convert():
    if "file" not in request.files:
        return jsonify({"error": "Tidak ada file"}), 400

    f = request.files["file"]
    if f.filename == "":
        return jsonify({"error": "Nama file kosong"}), 400

    suffix = os.path.splitext(f.filename)[1]
    with tempfile.NamedTemporaryFile(delete=False, suffix=suffix) as tmp:
        f.save(tmp.name)
        tmp_path = tmp.name

    try:
        result = md.convert(tmp_path)
        return jsonify({"markdown": result.text_content, "filename": f.filename})
    except Exception as e:
        return jsonify({"error": str(e)}), 500
    finally:
        os.unlink(tmp_path)

if __name__ == "__main__":
    app.run(debug=True, port=5000)