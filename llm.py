import dotenv
import os
import openai

dotenv.load_dotenv()

base_url = os.getenv("LLM_BASE_URL")

api_key = os.getenv("LLM_API_KEY")

model = os.getenv("LLM_MODEL")

timeout = int(os.getenv("LLM_TIMEOUT", 300))  # Default timeout is 300 seconds if not set

client = openai.OpenAI(
    base_url=base_url,
    api_key=api_key,
    http_client=openai.DefaultHttpxClient(verify=False),
    timeout=timeout
)

def classificar_com_llm(descricao):
    response = client.chat.completions.create(
        model=model,
        messages=[
            {
                "role": "system",
                "content": "Você é um classificador de chamados de suporte técnico. Classifique o chamado em apenas uma destas categorias: Problemas de Acesso, Problemas de Impressão ou Outros Problemas. Retorne somente o nome da categoria."
            },
            {
                "role": "user",
                "content": descricao
            }
        ]
    )

    resultado = response.choices[0].message.content.strip()

    return resultado