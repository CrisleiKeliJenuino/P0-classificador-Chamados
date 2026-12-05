# 🖥️ Classificador Inteligente de Chamados de TI

Projeto desenvolvido durante o **Trends IA — P0: Primeiro Fluxo com LLM**, com o objetivo de desenvolver uma aplicação Python capaz de classificar chamados de suporte técnico utilizando um Modelo de Linguagem de Grande Escala (LLM).

A aplicação recebe a descrição de um problema técnico, identifica sua categoria por meio de inteligência artificial e fornece uma orientação inicial ao usuário.

O projeto evoluiu de um classificador baseado em regras para uma solução integrada a um LLM, com aplicação de terminal, API REST, testes automatizados e execução em container Docker.

## 🎯 Objetivo

Desenvolver uma solução capaz de interpretar descrições de problemas técnicos e classificá-las em três categorias:

- Problemas de Acesso
- Problemas de Impressão
- Outros Problemas

A classificação é realizada por um modelo de linguagem, permitindo interpretar diferentes formas de descrever um mesmo problema.


## 🎥 Demonstração do projeto

Confira a apresentação do Classificador Inteligente de Chamados de TI, com explicação da solução, demonstração da aplicação e implantação no ambiente Devel.

▶️ [Assistir à apresentação no YouTube](https://youtu.be/lQ9HFGAtYi0)


## 👥 Público-alvo

A solução foi desenvolvida para equipes de suporte técnico de TI e profissionais responsáveis pelo atendimento de chamados, além de usuários que precisam registrar problemas relacionados ao acesso a sistemas, impressão e outros recursos de informática.

O objetivo é auxiliar na identificação inicial do tipo de problema, facilitando a organização e o encaminhamento dos chamados.

## 🤖 Por que utilizar um modelo de linguagem (LLM)?

Uma classificação baseada somente em palavras-chave depende de termos previamente cadastrados e pode apresentar dificuldades quando o usuário descreve o mesmo problema utilizando palavras diferentes, erros de digitação ou expressões informais.

A utilização de um modelo de linguagem permite interpretar o contexto da descrição e identificar a categoria mais adequada, mesmo quando o chamado é escrito de maneiras diferentes.

O projeto utiliza o modelo Qwen disponibilizado no ambiente institucional, por meio de uma API compatível com o padrão OpenAI.

## 🔄 Como a solução funciona?

1. O usuário informa a descrição de um problema técnico pelo terminal ou envia uma requisição POST para a API REST.
2. A aplicação valida a entrada recebida.
3. A descrição é encaminhada ao módulo `llm.py`.
4. O módulo envia a solicitação ao modelo de linguagem institucional.
5. O modelo interpreta o chamado e retorna uma das três categorias disponíveis.
6. A aplicação apresenta a categoria identificada e, na execução pelo terminal, uma orientação inicial correspondente.

Na utilização pela API, o resultado é retornado em formato JSON, acompanhado da descrição original do chamado.

## 🚀 Funcionalidades implementadas

### Aplicação de terminal — `main.py`

- Recebimento de chamados pelo terminal.
- Validação de descrições vazias.
- Integração com a função `classificar_com_llm()`.
- Exibição da descrição e da categoria identificada.
- Apresentação de orientação inicial conforme a categoria.
- Tratamento de falhas na comunicação com o LLM.

### API REST — `api.py`

- API desenvolvida com Flask.
- Endpoint `/classificar` utilizando o método POST.
- Recebimento de dados no formato JSON.
- Validação do conteúdo recebido.
- Integração com o módulo de classificação por LLM.
- Retorno da descrição e da categoria em JSON.
- Tratamento de erros com códigos HTTP adequados.

| Situação | Código HTTP |
|---|---:|
| Classificação concluída | 200 |
| JSON inválido ou descrição inválida | 400 |
| Falha durante a classificação | 500 |
| Método HTTP não permitido | 405 |

### Integração com LLM — `llm.py`

- Utilização do SDK da OpenAI.
- Comunicação com uma API compatível com OpenAI.
- Integração com o modelo `qwen3.5:9b-q4_K_M`, disponibilizado no ambiente institucional.
- Envio da descrição do chamado para classificação.
- Instruções ao modelo para retornar somente uma das três categorias.
- Configuração de endereço, credenciais, modelo e timeout por variáveis de ambiente.
- Timeout configurável, com padrão de 300 segundos.

### Containerização com Docker

- Criação de imagem baseada em `python:3.13-slim`.
- Instalação das dependências pelo `requirements.txt`.
- Configuração do `.dockerignore`.
- Execução da API com Gunicorn 23.0.0.
- Exposição da porta 5000.
- Construção da imagem para arquitetura Linux AMD64.
- Upload da imagem para o ambiente Devel da Softex.

## 🛠️ Tecnologias utilizadas

- Python 3.13
- Flask 3.1.3
- Gunicorn 23.0.0
- OpenAI SDK 3.60.0
- python-dotenv 1.2.4
- Pytest
- API REST
- HTTP e JSON
- Docker e Docker Desktop
- WSL 2
- Git e GitHub
- Visual Studio Code
- PowerShell
- Modelo Qwen 3.5

## 📂 Estrutura do projeto

```text
P0-classificador-Chamados/
├── .dockerignore
├── .gitignore
├── Dockerfile
├── README.md
├── api.py
├── llm.py
├── main.py
├── pytest.ini
├── requirements.txt
├── casos_de_teste.md
└── testes/
    ├── teste_erros.py
    ├── teste_funcoes.py
    ├── teste_get.py
    └── teste_post.py
```

Arquivos locais e temporários, como `.env`, imagens Docker exportadas, caches e arquivos compilados do Python, não fazem parte do repositório.

## ⚙️ Configuração do ambiente

### 1. Clonar o repositório

```bash
git clone https://github.com/CrisleiKeliJenuino/P0-classificador-Chamados.git
```

### 2. Acessar a pasta

```bash
cd P0-classificador-Chamados
```

### 3. Instalar as dependências

```bash
python -m pip install -r requirements.txt
```

### 4. Configurar as variáveis de ambiente

Criar um arquivo `.env` na raiz do projeto:

```env
LLM_BASE_URL=https://llm-internal.softex:9001/v1
LLM_API_KEY=anything
LLM_MODEL=qwen3.5:9b-q4_K_M
LLM_TIMEOUT=300
```

**Importante:** o endereço do LLM institucional só é acessível a partir do ambiente autorizado da Devel. A execução local pode não conseguir estabelecer conexão com esse serviço.

O arquivo `.env` não deve ser enviado ao GitHub.

## ▶️ Executando a aplicação

### Aplicação de terminal

```bash
python main.py
```

Informe a descrição do problema técnico quando solicitado.

### API Flask

```bash
python api.py
```

A API ficará disponível localmente em:

`http://127.0.0.1:5000`

### Testando a API

Em outro terminal PowerShell:

```powershell
$dados = @{
    descricao = "Esqueci minha senha e não consigo acessar o sistema"
} | ConvertTo-Json

Invoke-RestMethod `
    -Uri "http://127.0.0.1:5000/classificar" `
    -Method POST `
    -Body $dados `
    -ContentType "application/json; charset=utf-8"
```

Exemplo ilustrativo de resposta:

```json
{
    "descricao": "Esqueci minha senha e não consigo acessar o sistema",
    "categoria": "Problemas de Acesso"
}
```

A resposta efetiva depende da classificação realizada pelo modelo.

## 🐳 Executando com Docker

É necessário ter o Docker instalado e em funcionamento.

### 1. Construir a imagem

```powershell
docker build -t classificador-p0:latest .
```

### 2. Executar o container

```powershell
docker run --rm -p 5001:5000 --env-file .env classificador-p0:latest
```

A API ficará acessível em:

`http://localhost:5001/classificar`

O container utiliza Gunicorn para executar a aplicação Flask na porta 5000.

### 3. Testar a API no Docker

```powershell
$dados = @{
    descricao = "Minha impressora não está funcionando"
} | ConvertTo-Json

Invoke-RestMethod `
    -Uri "http://localhost:5001/classificar" `
    -Method POST `
    -Body $dados `
    -ContentType "application/json; charset=utf-8"
```

**Observação:** a comunicação com o LLM institucional depende da execução no ambiente autorizado da Softex.

## 🧪 Testes automatizados

Os testes foram desenvolvidos utilizando Pytest.

O arquivo `pytest.ini` configura o reconhecimento dos arquivos com o padrão `teste_*.py`.

Para executar:

```powershell
python -m pytest testes -v
```

### Arquivos de teste

| Arquivo | Finalidade |
|---|---|
| `teste_funcoes.py` | Testes das funções de classificação |
| `teste_post.py` | Testes da requisição POST |
| `teste_get.py` | Verificação de método HTTP não permitido |
| `teste_erros.py` | Testes de validação e tratamento de falhas |

**Resultado registrado: 6 testes aprovados.**

```text
6 passed
```

Os testes automatizados utilizam simulações (mocks) quando necessário, permitindo verificar o comportamento da aplicação sem depender de uma chamada real ao serviço LLM.

## ☁️ Implantação no ambiente Devel

A imagem Docker foi construída e enviada ao ambiente Devel da Softex.

Etapas realizadas:

- Construção da imagem Docker para Linux AMD64.
- Exportação da imagem para arquivo `.tar`.
- Upload da imagem no portal Devel.
- Configuração da porta interna 5000.
- Configuração das variáveis de ambiente.
- Inicialização do container.
- Inicialização do Gunicorn com sucesso.

Status da validação: A imagem Docker foi implantada no ambiente Devel e o container iniciado com sucesso, utilizando Gunicorn. A integração com o LLM institucional foi validada com sucesso por meio de três testes reais na API, contemplando as categorias Problemas de Acesso, Problemas de Impressão e Outros Problemas. Resultado: 3 de 3 classificações aprovadas.

## Status da validação final

- [x] Integração com o LLM institucional.
- [x] API Flask implantada no Devel.
- [x] Container Docker em execução.
- [x] Testes automatizados: 6 aprovados.
- [x] Teste real: Problemas de Acesso.
- [x] Teste real: Problemas de Impressão.
- [x] Teste real: Outros Problemas.

**Resultado:** 3 de 3 testes reais de classificação aprovados no ambiente Devel.

## 📈 Evolução do projeto

O projeto foi desenvolvido progressivamente em três níveis:

### Nível Básico — Classificação inicial
Desenvolvimento do classificador em Python utilizando regras e palavras-chave, validação das entradas e definição das três categorias de chamados.

### Nível Intermediário — Organização e disponibilização da solução
Refatoração do código em funções, separação de responsabilidades, criação da API REST com Flask e implementação de testes automatizados.

### Nível Avançado — Integração com LLM e implantação
Integração com o modelo Qwen institucional, configuração por variáveis de ambiente, containerização com Docker, execução com Gunicorn e validação real no ambiente Devel.

- [x] **Etapa 1** — Entrada de dados e validação.
- [x] **Etapa 2** — Classificação inicial baseada em regras.
- [x] **Etapa 3** — Separação de categoria e orientação.
- [x] **Etapa 4** — Organização do código em funções.
- [x] **Etapa 5** — Desenvolvimento da API REST com Flask.
- [x] **Etapa 6** — Validação de requisições HTTP.
- [x] **Etapa 7** — Criação dos testes automatizados.
- [x] **Etapa 8** — Configuração do Docker e WSL 2.
- [x] **Etapa 9** — Configuração do Gunicorn.
- [x] **Etapa 10** — Implementação da integração com LLM.
- [x] **Etapa 11** — Configuração das variáveis de ambiente.
- [x] **Etapa 12** — Construção da imagem Docker para Linux AMD64.
- [x] **Etapa 13** — Upload da imagem no ambiente Devel.
- [x] **Etapa 14** — Inicialização do container no Devel.
- [x] **Etapa 15** — Validação da classificação com o LLM no ambiente Devel.
- [ ] **Etapa 16** — Validação final dos requisitos oficiais do P0.
- [ ] **Etapa 17** — Finalização da documentação e publicação da entrega.

## ⚠️ Limitações conhecidas

- **Dependência do serviço institucional:** a classificação depende da disponibilidade do serviço LLM da Softex, que funciona durante a janela de testes autorizada.
- **Conectividade:** a execução local pode não conseguir acessar o endpoint institucional, pois ele requer o ambiente autorizado.
- **Tempo de resposta:** a classificação pode levar mais tempo dependendo da disponibilidade e do processamento do modelo.
- **Categorias limitadas:** a aplicação trabalha com três categorias previamente definidas e não contempla todos os tipos possíveis de chamados de TI.
- **Ausência de interface gráfica:** nesta versão, a interação ocorre pelo terminal ou por requisições à API REST.
- **Validação:** foram realizados seis testes automatizados com simulações e três classificações reais no ambiente Devel. Uma quantidade maior de cenários ainda é necessária para avaliar a precisão do modelo em situações variadas.

As credenciais e configurações locais são mantidas fora do controle de versão. O arquivo `.env.example` apresenta apenas os parâmetros necessários para configurar a integração.

👩‍💻 Autora

Crislei Keli Jenuino

Projeto educacional desenvolvido durante o programa Trends IA, com foco no aprendizado prático de Python, APIs REST, integração com modelos de linguagem, testes automatizados, Git, GitHub e Docker.