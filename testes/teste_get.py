from api import app

def teste_get_nao_permitido():
    cliente = app.test_client()
    resposta = cliente.get("/classificar")
    assert resposta.status_code == 405