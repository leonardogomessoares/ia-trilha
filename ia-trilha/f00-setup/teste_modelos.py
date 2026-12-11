"""F0: confere se o modelo local (Ollama) e o Gemini respondem.

Rodar na raiz do repositório:
    uv run python f00-setup/teste_modelos.py
"""

import os
import time

from dotenv import load_dotenv

load_dotenv()

PERGUNTA = "Explique em 2 frases o que é RAG (Retrieval-Augmented Generation)."


def testar_ollama() -> None:
    import ollama

    modelo = os.getenv("OLLAMA_MODEL", "llama3.2:3b")
    print(f"\n=== Ollama ({modelo}) ===")
    inicio = time.time()
    try:
        resposta = ollama.chat(
            model=modelo,
            messages=[{"role": "user", "content": PERGUNTA}],
        )
        print(resposta["message"]["content"])
        print(f"[{time.time() - inicio:.1f} s]")
    except Exception as erro:
        print(f"Falhou: {erro}")
        print("Dica: o app do Ollama está aberto? O modelo foi baixado (ollama list)?")


def testar_gemini() -> None:
    from google import genai

    chave = os.getenv("GEMINI_API_KEY")
    modelo = os.getenv("GEMINI_MODEL", "gemini-2.5-flash")
    print(f"\n=== Gemini ({modelo}) ===")
    if not chave or chave.startswith("cole-"):
        print("Pulei: preencha GEMINI_API_KEY no arquivo .env")
        return
    inicio = time.time()
    try:
        cliente = genai.Client(api_key=chave)
        resposta = cliente.models.generate_content(model=modelo, contents=PERGUNTA)
        print(resposta.text)
        print(f"[{time.time() - inicio:.1f} s]")
    except Exception as erro:
        print(f"Falhou: {erro}")
        print("Dica: confira a chave e o nome do modelo no Google AI Studio.")


if __name__ == "__main__":
    testar_ollama()
    testar_gemini()
