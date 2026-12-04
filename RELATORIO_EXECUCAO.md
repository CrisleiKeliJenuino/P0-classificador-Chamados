\# Relatório de Execução — Classificador Inteligente de Chamados de TI



\## 1. Evolução do projeto



\### Nível Básico

Foi desenvolvido um classificador inicial em Python, utilizando regras e palavras-chave para identificar chamados em três categorias:



\- Problemas de Acesso;

\- Problemas de Impressão;

\- Outros Problemas.



Também foram implementadas validações básicas das entradas.



\### Nível Intermediário

O código foi reorganizado em funções, separando as responsabilidades da classificação e das orientações ao usuário. Foi criada uma API REST com Flask para receber chamados por requisições HTTP.



Foram adicionados testes automatizados com pytest para verificar o comportamento da aplicação, incluindo entradas inválidas e situações de erro.



\### Nível Avançado

Foi realizada a integração com um modelo de linguagem (LLM), utilizando o modelo Qwen disponibilizado no ambiente institucional.



A aplicação passou a utilizar variáveis de ambiente para configurar o acesso ao serviço. Também foram implementados o Docker e o Gunicorn para empacotamento e execução da API.



Por fim, a aplicação foi implantada no ambiente Devel e submetida a testes reais de classificação.



\## 2. Principais decisões técnicas



\### Decisão 1 — Utilização de LLM para classificação

\- \*\*Alternativa considerada:\*\* manter somente a classificação por palavras-chave.

\- \*\*Justificativa:\*\* o modelo de linguagem permite interpretar descrições escritas de diferentes maneiras, sem depender exclusivamente de termos previamente cadastrados.



\### Decisão 2 — Criação de uma API REST com Flask

\- \*\*Alternativa considerada:\*\* manter a aplicação somente por linha de comando.

\- \*\*Justificativa:\*\* a API permite que outros sistemas ou aplicações enviem chamados para classificação por meio de requisições HTTP.



\### Decisão 3 — Utilização de Docker e Gunicorn

\- \*\*Alternativa considerada:\*\* executar a aplicação manualmente, utilizando o servidor de desenvolvimento do Flask.

\- \*\*Justificativa:\*\* o Docker facilita a padronização do ambiente de execução, enquanto o Gunicorn permite executar a aplicação Flask por meio de um servidor WSGI.



\### Decisão 4 — Configuração por variáveis de ambiente

\- \*\*Alternativa considerada:\*\* manter as configurações diretamente no código-fonte.

\- \*\*Justificativa:\*\* separar as configurações do código facilita a implantação e evita publicar credenciais e informações de acesso ao serviço.



\## 3. Testes e resultados



Foram realizados testes automatizados e testes reais no ambiente Devel.



| Teste | Entrada ou situação | Resultado esperado | Resultado obtido |

|---|---|---|---|

| Testes automatizados | Execução da suíte pytest | Todos os testes aprovados | 6 testes aprovados |

| Classificação real — Acesso | Computador não consegue acessar a internet | Problemas de Acesso | Aprovado |

| Classificação real — Impressão | Impressora ligada, mas não imprime documentos | Problemas de Impressão | Aprovado |

| Classificação real — Outros | Computador apresenta barulho alto na ventoinha | Outros Problemas | Aprovado |

| Entrada inválida | JSON ou descrição inválida | HTTP 400 | Validado em teste automatizado |

| Método não permitido | Requisição GET para `/classificar` | HTTP 405 | Validado em teste automatizado |

| Falha simulada do serviço | Erro durante a classificação | Resposta de erro controlada | Validado em teste automatizado |



\*\*Resultado da validação real:\*\* 3 de 3 classificações realizadas com sucesso no ambiente Devel.



Os testes automatizados utilizam simulações (\*mocks\*) quando necessário. Portanto, eles verificam o comportamento do código, mas não substituem os testes de comunicação real com o serviço de LLM.



\## 4. Falhas encontradas e limitações



Durante a primeira validação real da API no ambiente Devel, ocorreu uma falha por tempo limite de execução do worker do Gunicorn.



A análise dos logs apresentou a mensagem `WORKER TIMEOUT`. O problema ocorreu porque o tempo padrão de espera do Gunicorn era insuficiente para aguardar a resposta do modelo de linguagem.



Para corrigir a situação, o tempo limite do Gunicorn foi ampliado para 360 segundos no Dockerfile. A imagem foi reconstruída e implantada novamente. Após a alteração, as três classificações reais foram concluídas com sucesso.



\### Limitações conhecidas



\- A classificação depende da disponibilidade do serviço institucional de LLM.

\- O serviço de LLM fica disponível durante a janela de testes informada para o ambiente institucional; fora desse período, a integração pode não funcionar.

\- O tempo de resposta do modelo pode variar conforme a disponibilidade do serviço.

\- As categorias de classificação são previamente definidas e não abrangem todos os possíveis tipos de chamados de TI.

\- O projeto não possui, nesta versão, uma interface gráfica para o usuário final.



\## 5. Utilização de inteligência artificial no desenvolvimento



A ferramenta ChatGPT foi utilizada como apoio durante o desenvolvimento do projeto.



\*\*Tarefas apoiadas por IA:\*\*

\- Orientação sobre organização e estruturação do código;

\- Apoio na implementação e revisão da integração com o modelo de linguagem;

\- Interpretação de mensagens de erro e análise dos logs;

\- Apoio na identificação e correção do problema de timeout do Gunicorn;

\- Orientação para elaboração e revisão dos testes e da documentação.



\*\*Resultados aproveitados:\*\* sugestões de organização do código, orientações para configuração da API, diagnóstico da falha de timeout e revisão da documentação.



\*\*Revisões e verificações realizadas:\*\* os comandos foram executados no ambiente local e no Devel. As alterações foram revisadas e os resultados foram conferidos por meio dos testes automatizados, dos logs e das três classificações reais realizadas pela API.



A IA foi utilizada como ferramenta de apoio, não substituindo a execução, a análise e a validação do projeto.



\## 6. Reflexão final



O desenvolvimento deste projeto proporcionou aprendizado sobre a integração de modelos de linguagem em aplicações Python, construção de APIs REST, testes automatizados, versionamento com Git e implantação utilizando Docker.



A competência mais desenvolvida foi a integração entre diferentes tecnologias para construir e validar uma solução funcional.



Como próximo passo de aprimoramento, pretendo aprofundar meus conhecimentos em segurança de aplicações, tratamento de falhas, monitoramento e melhoria da confiabilidade dos serviços integrados.





