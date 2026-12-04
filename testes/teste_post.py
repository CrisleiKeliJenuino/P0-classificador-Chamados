from api import app
from unittest.mock import patch

def teste_post_classificar():
    cliente = app.test_client()

    with patch("api.classificar_com_llm") as mock_llm:
        mock_llm.return_value = "Problemas de Acesso"

        resposta = cliente.post(
            "/classificar",
            json={"descricao": "Não consigo acessar meu e-mail"}
        )

        assert resposta.status_code == 200
        assert resposta.json["categoria"] == "Problemas de Acesso"