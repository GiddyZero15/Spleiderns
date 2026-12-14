# Spleiderns-3.0

Bot de Discord em **Python**, criado por Igor Lima Oliveira como projeto pessoal de aprendizado.

## Tecnologias

- Python
- [discord.py](https://discordpy.readthedocs.io/) — integração com o Discord
- `aiohttp` e `requests` — chamadas HTTP
- `openai` — integração com a API da OpenAI
- Hospedagem na Discloud (`discloud.config`)

## Estrutura

- `meubot.py` — código principal do bot
- `requirements.txt` — dependências
- `discloud.config` — configuração de hospedagem

## Como rodar

```bash
pip install -r requirements.txt
cp .env.example .env   # preencha as chaves no .env
python meubot.py
```

Variáveis necessárias: `DISCORD_TOKEN`, `OPENAI_API_KEY`, `WEATHERSTACK_API_KEY` e `NEWS_API_KEY` (veja `.env.example`).

> O token do bot e as chaves de API nunca devem ficar escritos no código nem ser commitados. Use variáveis de ambiente ou um arquivo `.env` fora do repositório (o `.gitignore` já ignora `.env`).

## Status

Projeto antigo, desenvolvido entre 2023 e 2024 e sem manutenção ativa desde novembro de 2024. Mantido como registro de aprendizado.
