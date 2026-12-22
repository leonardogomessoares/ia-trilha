# %% Comparacao de modelos - entrega da F1
import os, time
import ollama
from google import genai
from google.genai import types
from dotenv import load_dotenv

load_dotenv()

TAREFAS = {
    "explicacao": "Explique em 3 frases, para um gestor, o que e uma janela de contexto em LLMs.",
    "extracao": 'Extraia em JSON (campos: sistema, sintoma, urgencia) do texto: "Desde as 8h os clientes nao conseguem pagar fatura pelo app, so aparece erro 500. Urgente."',
    "raciocinio": "Um chamado abre as 9h40 com SLA de 4h uteis. O expediente vai ate 18h. Ate que horas ele precisa ser resolvido? Explique.",
}

resultados, respostas = [], []

def ollama_run(modelo, prompt):
    r = ollama.generate(model=modelo, prompt=prompt, options={"temperature": 0})
    return r["response"], r.get("prompt_eval_count", 0), r.get("eval_count", 0)

cliente = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
def gemini_run(modelo, prompt):
    r = cliente.models.generate_content(
        model=modelo, contents=prompt,
        config=types.GenerateContentConfig(temperature=0))
    u = r.usage_metadata
    return r.text, u.prompt_token_count, u.candidates_token_count

MODELOS = [
    ("llama3.2:3b", ollama_run),
    ("gemma3:4b", ollama_run),
    (os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite"), gemini_run),
]

# %% Rodar
for modelo, fn in MODELOS:
    for nome, prompt in TAREFAS.items():
        inicio = time.time()
        try:
            texto, tin, tout = fn(modelo, prompt)
        except Exception as e:
            texto, tin, tout = f"ERRO: {e}", 0, 0
        seg = time.time() - inicio
        resultados.append((modelo, nome, tin, tout, seg))
        respostas.append(f"### {modelo} - {nome}\n\n{texto.strip()}\n")
        print(f"{modelo:28} {nome:11} in={tin:4} out={tout:4} {seg:6.1f}s")

# %% Salvar
with open("f01-fundamentos/resultados.md", "w", encoding="utf-8") as f:
    f.write("| Modelo | Tarefa | Tokens entrada | Tokens saida | Tempo (s) |\n|---|---|---|---|---|\n")
    for m, t, i, o, s in resultados:
        f.write(f"| {m} | {t} | {i} | {o} | {s:.1f} |\n")
    f.write("\n## Respostas\n\n" + "\n".join(respostas))
print("\nSalvo em f01-fundamentos/resultados.md")
