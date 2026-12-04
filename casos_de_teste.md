# Casos de Teste — Classificador Inteligente de Chamados de TI

## 1. Testes de classificação

O classificador utiliza um modelo de linguagem (LLM) para interpretar a descrição do chamado e retornar uma das três categorias disponíveis.

| Nº | Descrição | Categoria esperada | Situação |
|---|---|---|---|
| 01 | Minha impressra não imprime | Problemas de Impressão | Falhou na versão anterior |
| 02 | Minha impressora não imprime | Problemas de Impressão | Passou na versão anterior |
| 03 | Não consigo fazer login no sistema | Problemas de Acesso | Passou na versão anterior |

**Observação:** os resultados acima são históricos, obtidos durante a etapa anterior de classificação. A validação da classificação com o LLM ainda depende da disponibilidade do serviço institucional.

## 2. Testes da API REST — Flask

| Nº | Descrição do teste | Resultado esperado | Situação |
|---|---|---|---|
| 04 | Enviar chamado válido via POST | HTTP 200 e retorno da descrição e categoria | Passou |
| 05 | Enviar descrição vazia via POST | HTTP 400 e mensagem de validação | Passou |
| 06 | Enviar JSON inválido ou ausente | HTTP 400 e mensagem de erro | Passou |
| 07 | Acessar endpoint com método GET | HTTP 405 — Método não permitido | Passou |
| 08 | Simular falha na comunicação com o LLM | HTTP 500 e mensagem de erro | Passou |

**Observação:** os testes automatizados da API utilizam mocks para simular o comportamento do LLM, permitindo validar as respostas sem depender da disponibilidade do serviço externo.

## 3. Testes automatizados

Os testes foram executados com Pytest:

```powershell
python -m pytest testes -v
```

**Resultado:** 6 testes aprovados.

## 4. Histórico de erros encontrados durante o desenvolvimento

### Erro 01 — Importação do Flask
- Problema: utilização de `flash` em vez de `flask`.
- Solução: corrigida a importação da biblioteca.

### Erro 02 — Variável request não definida
- Problema: erro HTTP 500 causado pela ausência da importação de `request`.
- Solução: adicionada a importação correta.

### Erro 03 — Variável descricao não definida
- Problema: a API tentava classificar uma descrição antes de extrair seu valor do JSON.
- Solução: adicionada a leitura do campo `descricao` e sua validação.

## 5. Melhorias e validações pendentes

- Validar a classificação com o LLM em funcionamento no ambiente institucional.
- Avaliar a qualidade das respostas do modelo em diferentes descrições de chamados.
- Testar a aplicação em execução no container Docker com o serviço LLM disponível.
- Avaliar possíveis melhorias no tratamento de erros e na comunicação com o modelo.
- Estudar a ampliação das categorias de chamados de TI.

## 6. Status do projeto

- [x] Integração com LLM implementada.
- [x] API REST desenvolvida com Flask.
- [x] Testes automatizados executados com sucesso (6 aprovados).
- [x] Imagem Docker construída e enviada ao ambiente Devel.
- [x] Container iniciado com Gunicorn.
- [ ] Validação real da classificação com o LLM institucional.
- [ ] Validação final da aplicação no ambiente Devel.

## Validação real no ambiente Devel

Foram realizados três testes reais utilizando a API implantada no Devel e o modelo LLM institucional.

| Descrição do chamado | Categoria retornada | Resultado |
|---|---|---|
| Computador sem acesso à internet | Problemas de Acesso | Aprovado |
| Impressora não imprime | Problemas de Impressão | Aprovado |
| Ventoinha fazendo barulho | Outros Problemas | Aprovado |

**Resultado:** 3 de 3 classificações reais realizadas com sucesso.

Endpoint utilizado: POST /classificar

Ambiente: Docker no Devel.

Porta externa utilizada nos testes: 33649.