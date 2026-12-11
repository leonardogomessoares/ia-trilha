# ia-trilha

Minha trilha autodidata de Engenharia de IA (jan–nov/2027), montada a partir das ementas de três pós-graduações e feita com recursos gratuitos.

## Fases

| Fase | Tema | Período | Status |
| --- | --- | --- | --- |
| F0 | Setup do ambiente | dez/2026 | Em andamento |
| F1 | Fundamentos de IA e LLMs | 04/01–31/01 | — |
| F2 | Prompt engineering | 01/02–21/02 | — |
| F3 | Apps com LLM | 22/02–21/03 | — |
| F4 | RAG | 22/03–18/04 | — |
| F5 | Engenharia de software com IA | 19/04–16/05 | — |
| F6 | MCP e A2A | 17/05–06/06 | — |
| F7 | Agentes e multiagentes | 07/06–11/07 | — |
| F8 | ML/DL do zero e fine-tuning | 12/07–08/08 | — |
| F9 | Arquitetura, LLMOps e evals | 09/08–05/09 | — |
| F10 | Segurança e governança | 06/09–19/09 | — |
| F11 | Gestão com IA e carreira | 20/09–26/09 | — |
| F12 | Capstone | 27/09–07/11 | — |

## Como rodar

```powershell
uv sync
uv run python f00-setup/teste_modelos.py
```

Copie `.env.example` para `.env` e preencha a chave do Gemini antes de rodar.

## Ambiente

- Notebook VAIO FE16 (Ryzen 7 7730U), Windows
- Python 3.12 + uv, VS Code, Git
- Modelos locais com Ollama; Gemini pelo Google AI Studio (free tier)
