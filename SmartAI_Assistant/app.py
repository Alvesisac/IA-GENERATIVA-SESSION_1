import requests
from dotenv import load_dotenv
import os

load_dotenv()

OPENROUTER_TOKEN = os.getenv("OPENROUTER_TOKEN")
print("Token carregado:", OPENROUTER_TOKEN) 

API_URL = "https://openrouter.ai/api/v1/chat/completions"

headers = {
    "Authorization": f"Bearer {OPENROUTER_TOKEN}",
    "Content-Type": "application/json"
}

def perguntar_ia(pergunta):
    payload = {
        "model": "nvidia/nemotron-3-super-120b-a12b:free",  # modelo gratuito
        "messages": [{"role": "user", "content": pergunta}]
    }

    response = requests.post(API_URL, headers=headers, json=payload)
    print("Status Code:", response.status_code)

    try:
        resultado = response.json()
        return resultado["choices"][0]["message"]["content"]
    except Exception as erro:
        return {"erro": str(erro)}


pergunta_usuario = input("Digite sua pergunta: ")
resultado = perguntar_ia(pergunta_usuario)

print("\nResposta da IA:")
print(resultado)