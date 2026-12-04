from unittest.mock import patch

from llm import classificar_com_llm

def teste_classificar_com_llm():
    with patch("llm.client.chat.completions.create") as mock_llm:
        mock_llm.return_value.choices[0].message.content = "Problemas de Impressão"

        resultado = classificar_com_llm("Minha impressora não funciona")

        assert resultado == "Problemas de Impressão"