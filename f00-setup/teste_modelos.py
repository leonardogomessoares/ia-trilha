import os, time
from dotenv import load_dotenv
load_dotenv()

PERGUNTA = "Explique em 2 frases o que e RAG (Retrieval-Augmented Generation)."

def testar_ollama():
    import ollama
    modelo = os.getenv("OLLAMA_MODEL", "llama3.2:3b")
    print(f"\n=== Ollama ({modelo}) ===")
    inicio = time.time()
    try:
        r = ollama.chat(model=modelo, messages=[{"role": "user", "content": PERGUNTA}])
        print(r["message"]["content"])
        print(f"[{time.time() - inicio:.1f} s]")
    except Exception as e:
        print(f"Falhou: {e}")
        print("Dica: o Ollama esta aberto? O modelo foi baixado (ollama list)?")

def testar_gemini():
    from google import genai
    chave = os.getenv("GEMINI_API_KEY")
    modelo = os.getenv("GEMINI_MODEL", "gemini-2.5-flash")
    print(f"\n=== Gemini ({modelo}) ===")
    if not chave or chave.startswith("cole-"):
        print("Pulei: preencha GEMINI_API_KEY no arquivo .env")
        return
    inicio = time.time()
    try:
        cliente = genai.Client(api_key=chave); r = cliente.models.generate_content(model=modelo, contents=PERGUNTA)
        print(r.text)
        print(f"[{time.time() - inicio:.1f} s]")
    except Exception as e:
        print(f"Falhou: {e}")
        print("Dica: confira a chave e o nome do modelo no AI Studio.")

if __name__ == "__main__":
    testar_ollama()
    testar_gemini()
