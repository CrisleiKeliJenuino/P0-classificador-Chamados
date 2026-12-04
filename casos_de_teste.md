# Casos de Teste — Classificador Inteligente de Chamados de TI

## 1. Testes de classificação

O classificador utiliza um modelo de linguagem (LLM) para interpretar a descrição do chamado e retornar uma das três categorias disponíveis:

- Problemas de Acesso;
- Problemas de Impressão;
- Outros Problemas.

Os testes abaixo fazem parte do histórico de desenvolvimento e não devem ser confundidos com a validação real realizada posteriormente no ambiente Devel.

| Nº | Descrição | Categoria esperada | Situação histórica |
|---|---|---|---|
| 01 | Minha impressra não imprime | Problemas de Impressão | Falhou na versão anterior |
| 02 | Minha impressora não imprime | Problemas de Impressão | Passou na versão anterior |
| 03 | Não consigo fazer login no sistema | Problemas de Acesso | Passou na versão anterior |

## 2. Testes da API REST — Flask

| Nº | Descrição do teste | Resultado esperado | Situação |
|---|---|---|---|
| 04 | Enviar chamado válido via POST | HTTP 200 e retorno da descrição e categoria | Passou |
| 05 | Enviar descrição vazia via POST | HTTP 400 e mensagem de validação | Passou |
| 06 | Enviar JSON inválido ou ausente | HTTP 400 e mensagem de erro | Passou |
| 07 | Acessar endpoint com método GET | HTTP 405 — Método não permitido | Passou |
| 08 | Simular falha na comunicação com o LLM | HTTP 500 e mensagem de erro | Passou |

**Observação:** os testes automatizados da API utilizam mocks para simular o comportamento do LLM. Dessa forma, verificam as respostas da aplicação sem depender da disponibilidade do serviço institucional.

## 3. Testes automatizados

Os testes foram executados com Pytest:

```powershell
python -m pytest testes -v
```

**Resultado:** 6 testes aprovados.

Os testes automatizados verificam o comportamento da aplicação em diferentes situações, mas não substituem a validação da comunicação real com o modelo de linguagem.

## 4. Histórico de erros encontrados durante o desenvolvimento

### Erro 01 — Importação do Flask
- **Problema:** utilização de `flash` em vez de `flask`.
- **Solução:** corrigida a importação da biblioteca.

### Erro 02 — Variável request não definida
- **Problema:** erro HTTP 500 causado pela ausência da importação de `request`.
- **Solução:** adicionada a importação correta.

### Erro 03 — Variável descricao não definida
- **Problema:** a API tentava classificar uma descrição antes de extrair seu valor do JSON.
- **Solução:** adicionada a leitura do campo `descricao` e sua validação.

### Erro 04 — Timeout do Gunicorn
- **Problema:** durante a primeira validação real no Devel, o worker do Gunicorn atingiu o limite de tempo antes de receber a resposta do LLM.
- **Identificação:** análise dos logs, que apresentaram a mensagem `WORKER TIMEOUT`.
- **Solução:** o tempo limite do Gunicorn foi ampliado para 360 segundos no Dockerfile. A imagem foi reconstruída e implantada novamente.
- **Resultado:** após a correção, os três testes reais foram concluídos com sucesso.

## 5. Melhorias futuras

- Avaliar a qualidade das respostas do modelo em uma variedade maior de descrições de chamados.
- Aprimorar o tratamento de erros e a comunicação com o modelo.
- Estudar a ampliação das categorias de chamados de TI.
- Melhorar o monitoramento e a confiabilidade da aplicação.

## 6. Status do projeto

- [x] Integração com LLM implementada.
- [x] API REST desenvolvida com Flask.
- [x] Testes automatizados executados com sucesso (6 aprovados).
- [x] Imagem Docker construída e enviada ao ambiente Devel.
- [x] Container iniciado com Gunicorn.
- [x] Timeout do Gunicorn ajustado após análise dos logs.
- [x] Validação real da classificação com o LLM institucional.
- [x] Três classificações reais aprovadas no ambiente Devel.

## 7. Validação real no ambiente Devel

Foram realizados três testes reais utilizando a API implantada no Devel e o modelo LLM institucional.

| Nº | Descrição do chamado | Categoria retornada | Resultado |
|---|---|---|---|
| 01 | Computador sem acesso à internet | Problemas de Acesso | Aprovado |
| 02 | Impressora não imprime | Problemas de Impressão | Aprovado |
| 03 | Ventoinha fazendo barulho | Outros Problemas | Aprovado |

**Resultado:** 3 de 3 classificações reais realizadas com sucesso.

- **Endpoint:** `POST /classificar`
- **Ambiente:** Docker no Devel.
- **Porta externa utilizada nos testes:** 33649.

**Observação:** a disponibilidade do serviço institucional de LLM depende da janela de testes do ambiente. Portanto, a execução da classificação real depende de o serviço estar disponível.
