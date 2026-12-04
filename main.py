from llm import classificar_com_llm

import sys

def descricao_vazia(descricao):
    return descricao.strip() == ""


descricao = input("Como posso ajudá-lo? Digite o problema encontrado: ")

if descricao_vazia(descricao):
    print("Por favor, descreva o problema encontrado para que possamos ajudá-lo.")
else:
    try:
        categoria = classificar_com_llm(descricao)
    except Exception as e:
        print(f"Erro ao classificar o chamado: {e}")
        sys.exit(1)

    print("Problema encontrado:", descricao)

    if categoria == "Problemas de Acesso":
        orientacao = "Verifique se você está digitando a senha corretamente. Se você esqueceu sua senha, utilize a opção de recuperação de senha no sistema. Caso o problema persista, entre em contato com o suporte técnico."

    elif categoria == "Problemas de Impressão":
        orientacao = "Verifique se a impressora está ligada e conectada corretamente ao computador. Se o problema persistir, entre em contato com o suporte técnico."

    else:
        orientacao = "Para problemas não identificados, por favor, forneça mais detalhes ou entre em contato com o suporte técnico."

    print(f"Categoria: {categoria}")
    print(f"Orientação: {orientacao}")