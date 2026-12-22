# F1 - Fundamentos de IA e LLMs

## Semana 1 - O que e um LLM

### Fontes

* Karpathy: Intro to Large Language Models
* Google Skills: Introduction to Generative AI e Introduction to LLMs

### O que aprendi

* 1\. Aprendi como funciona a inteligência artificial generativa e sua capacidade de criar novos conteúdos a partir de padrões aprendidos durante o treinamento.
* 2\. Compreendi o funcionamento dos modelos fundamentais e dos LLMs, assim como sua capacidade de adaptação a diferentes tarefas e aplicações.
* 3\. Aprendi a importância da elaboração de prompts eficientes e como a qualidade dos dados e do contexto influencia as respostas, reduzindo o risco de alucinações.





## Semana 2 - Como o transformer funciona

### Fontes

* 3Blue1Brown: Transformers e Attention in transformers
* Google Skills: Attention Mechanism e Transformer Models and BERT Model
* Karpathy: Deep Dive into LLMs (1a hora)
* Pratica: f01-fundamentos/embeddings.py

### O que aprendi

1. O que e um embedding e por que frases diferentes podem ter vetores parecidos?
Resposta:Um embedding é uma representação numérica de palavras ou frases em forma de vetores. Frases diferentes podem ter vetores parecidos porque possuem significados ou contextos semelhantes, mesmo utilizando palavras diferentes.
2. O que o mecanismo de attention resolve?
Resposta:O mecanismo de attention permite que o modelo identifique quais palavras são mais relevantes dentro de um contexto, compreendendo as relações entre elas, independentemente da sua posição no texto.
3. O que observei no meu teste com frases do dia a dia?
Resposta:Observei que frases escritas de formas diferentes, mas com significados semelhantes, podem apresentar vetores próximos. Isso demonstra que o modelo consegue identificar similaridades semânticas, e não apenas comparar palavras iguais.



## Semana 3 - Como a resposta e gerada

### Fontes

* Wolfram: What Is ChatGPT Doing... and Why Does It Work?
* Kaggle 5-Day GenAI: whitepaper do dia 1
* Prompting Guide: Configuracoes do LLM
* Pratica: f01-fundamentos/geracao.py

### O que aprendi

1\. O que a temperatura controla e quando usar baixa ou alta?



Resposta: A temperatura controla a variabilidade das respostas geradas pelo LLM. Temperaturas baixas favorecem respostas mais consistentes e previsíveis, sendo indicadas para análises técnicas, classificação e extração de informações. Temperaturas altas favorecem respostas mais diversificadas e criativas.



2\. O que acontece quando o texto passa da janela de contexto?



Resposta: Quando o texto ultrapassa o limite de tokens da janela de contexto, o sistema pode rejeitar a solicitação, truncar ou resumir parte do conteúdo, dependendo da implementação. Isso pode provocar perda de informações relevantes e comprometer a qualidade da resposta.



3\. Resultados do meu teste (nomes gerados e se achou o código):



Resposta: Utilizando o modelo Llama 3.2 3B, observei que, com temperatura 0, o modelo apresentou exatamente a mesma resposta nas cinco execuções: “Café Vemida”. Com temperatura 1.0, gerou nomes variados, como “Café Brio” e “Café da Mente”. Com temperatura 1.5, apresentou sugestões mais criativas, como “Café ao Sopro” e “Café à Sombra”.



No teste da janela de contexto, o modelo não conseguiu identificar o código secreto AZUL-7342 em nenhuma das duas configurações. Com 1.024 tokens, processou apenas 514 tokens. Com 8.192 tokens, processou 6.349 tokens, mas ainda assim não conseguiu recuperar a informação.



Concluí que uma temperatura mais baixa favorece a consistência das respostas, enquanto temperaturas mais altas favorecem a diversidade. Também aprendi que uma janela de contexto maior não garante que o modelo consiga recuperar corretamente todas as informações presentes no texto.


## Conclusao da F1

| Tarefa | llama3.2:3b | gemma3:4b | Gemini 3.5 Flash-Lite |
|---|---|---|---|
| Explicacao | 2 | 5 | 5 |
| Extracao JSON | 3 | 5 | 5 |
| Raciocinio (SLA) | 2 | 1 | 2 |
| Tempo medio | ~17 s | ~20 s | ~2 s |

- Nenhum modelo acertou o calculo do SLA (13h40): LLM gera texto provavel, nao calcula. Para contas, usar ferramentas (function calling).
- Para extracao, o gemma3:4b local empatou com o Gemini a custo zero.
- O Gemini foi 7 a 15x mais rapido (GPU na nuvem x CPU local).
- O custo e o tempo vem mais dos tokens de saida do que dos de entrada: pedir respostas curtas.
- Respostas erradas podem parecer convincentes: preciso de avaliacao automatica (evals).
