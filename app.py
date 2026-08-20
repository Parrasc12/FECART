import os
from flask import Flask, jsonify, render_template, request

app = Flask(__name__)
app.secret_key = os.environ.get("SESSION_SECRET", "dev-secret-key-change-in-production")

ALLOWED_SOURCE_TYPES = {"pdf", "txt", "md", "image", "url", "video", "note", "paste"}
MAX_SOURCE_SIZE_MB = 25


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/health")
def health():
    return jsonify({"status": "ok", "product": "Lumen", "mode": "demo"})


@app.route("/api/sources/validate", methods=["POST"])
def validate_source():
    data = request.get_json(silent=True) or {}
    source_type = data.get("type", "paste")
    size_mb = float(data.get("sizeMb", 0) or 0)
    if source_type not in ALLOWED_SOURCE_TYPES:
        return jsonify({"ok": False, "message": "Tipo de fonte não suportado."}), 400
    if size_mb > MAX_SOURCE_SIZE_MB:
        return jsonify({"ok": False, "message": f"Arquivo acima do limite de {MAX_SOURCE_SIZE_MB} MB."}), 400
    return jsonify({"ok": True, "message": "Fonte aceita para processamento em modo demo."})


@app.route("/api/ai/respond", methods=["POST"])
def ai_respond():
    data = request.get_json(silent=True) or {}
    question = (data.get("question") or "").strip()
    if not question:
        return jsonify({"error": "Digite uma pergunta para consultar suas fontes."}), 400
    return jsonify({
        "answer": "Com base nas fontes selecionadas, a principal oportunidade está em reduzir o tempo até o primeiro insight, organizar evidências e transformar conteúdo em decisões acionáveis. Não encontrei evidência suficiente para estimar receita sem novas fontes financeiras.",
        "citations": ["src-1", "src-2"],
        "confidence": "alta para adoção qualitativa; limitada para projeções financeiras",
    })


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
