from api import app

from unittest.mock import patch

def teste_json_invalido():
    cliente = app.test_client()

    resposta = cliente.post(
        "/classificar",
        data="isto não é um json",
        content_type="application/json"
    )

    assert resposta.status_code == 400


def teste_descricao_vazia():
    cliente = app.test_client()

    resposta = cliente.post(
        "/classificar",
        json={"descricao": ""}
    )

    assert resposta.status_code == 400

def teste_falha_llm():
    cliente = app.test_client()

    with patch("api.classificar_com_llm") as mock_llm:
        mock_llm.side_effect = Exception("Connection error")

        resposta = cliente.post(
            "/classificar",
            json={"descricao": "Não consigo acessar o sistema"}
        )

    assert resposta.status_code == 500
    assert "erro" in resposta.json