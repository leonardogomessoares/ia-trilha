import ollama

MODELO = "llama3.2:3b"

print("=== 1. Temperatura: mesma pergunta, 5 vezes ===")
pergunta = "Invente um nome criativo para uma loja de cafe. Responda so o nome."
for temp in [0, 1.0, 1.5]:
    print(f"\nTemperatura {temp}:")
    for _ in range(5):
        r = ollama.generate(model=MODELO, prompt=pergunta, options={"temperature": temp})
        print("  -", r["response"].strip())

print("\n=== 2. Janela de contexto: o modelo esquece o inicio? ===")
segredo = "O codigo secreto do cofre e AZUL-7342."
enchimento = " ".join(["A reuniao de status discutiu prazos, riscos e entregas do projeto."] * 300)
prompt = f"{segredo}\n\n{enchimento}\n\nQual e o codigo secreto do cofre?"
for ctx in [1024, 8192]:
    r = ollama.generate(model=MODELO, prompt=prompt, options={"num_ctx": ctx, "temperature": 0})
    print(f"\nJanela de {ctx} tokens | tokens lidos: {r['prompt_eval_count']}")
    print("  Resposta:", r["response"].strip()[:150])
