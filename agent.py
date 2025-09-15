# agent_generate_tests.py

import os
from langchain_openai import AzureOpenAI
from langchain.prompts import PromptTemplate

def gerar_testes(codigo_fonte_python: str, nome_arquivo: str) -> str:
    prompt = (
        "Receba o seguinte código Python:\n"
        "{codigo}\n"
        "Gere um arquivo de teste chamado test_{arquivo}.py começando com:\n"
        "import pytest\n"
        "Implemente funções def test_* para cobrir casos de sucesso e falha para cada função.\n"
        "Inclua apenas código Python puro de teste, pronto para pytest.\n"
    )
    llm = AzureOpenAI(
        deployment_name=os.environ["AZURE_OPENAI_LLM_DEPLOYMENT"],
        api_version=os.environ["OPENAI_API_VERSION"],
        azure_endpoint=os.environ["AZURE_OPENAI_ENDPOINT"],
        api_key=os.environ["AZURE_OPENAI_API_KEY"]
    )
    prompt_tmpl = PromptTemplate.from_template(prompt)
    instrucao = prompt_tmpl.format(codigo=codigo_fonte_python, arquivo=nome_arquivo.replace(".py", ""))
    resposta = llm.invoke(instrucao)
    return resposta

if __name__ == "__main__":
    with open("funcoes.py") as f:
        code = f.read()
    nome_arquivo = "funcoes.py"
    teste_gerado = gerar_testes(code, nome_arquivo)
    with open(f"test_{nome_arquivo}", "w") as ft:
        ft.write(teste_gerado)
    print(f"Arquivo test_{nome_arquivo} gerado com sucesso.")
