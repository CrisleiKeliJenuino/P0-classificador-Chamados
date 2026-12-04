from flask import Flask, request, jsonify

from llm import classificar_com_llm

app = Flask(__name__)

@app.route('/classificar', methods=['POST'])
def classificar():
    dados = request.get_json(silent=True)

    if not isinstance(dados, dict):
        return jsonify({
            "erro": "Dados inválidos. Envie um JSON válido."
        }), 400

    descricao = dados.get("descricao")

    if not isinstance(descricao, str) or not descricao.strip():
        return jsonify({
            "erro": "Informe uma descrição válida."
        }), 400

    try:
        categoria = classificar_com_llm(descricao)
    except Exception:
        return jsonify({
            "erro": "Não foi possível classificar o chamado. Tente novamente."
        }), 500

    return jsonify({
        "descricao": descricao,
        "categoria": categoria
    }), 200

if __name__ == '__main__':
    app.run(host="0.0.0.0", port=5000)