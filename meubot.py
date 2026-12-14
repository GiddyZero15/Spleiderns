import discord
import os
from discord.ext import commands
import aiohttp
import re
import openai

intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix='!', intents=intents)

weatherstack_api_key = os.getenv("WEATHERSTACK_API_KEY")
openai_api_key = os.getenv("OPENAI_API_KEY")
news_api_key = os.getenv("NEWS_API_KEY")

openai.api_key = openai_api_key

@bot.event
async def on_ready():
    print(f'Logged in as {bot.user.name}')

@bot.event
async def on_message(message):
    if message.author == bot.user:
        return
    await bot.process_commands(message)

@bot.event
async def on_command_error(ctx, error):
    if isinstance(error, commands.CommandNotFound):
        await send_embed(ctx, 'Erro', 'Comando não encontrado. Digite `!ajuda` para ver a lista de comandos disponíveis.')
    elif isinstance(error, commands.MissingRequiredArgument):
        await send_embed(ctx, 'Erro', 'Argumentos ausentes. Digite `!ajuda` para ver a lista de comandos e como usá-los.')
    else:
        await send_embed(ctx, 'Erro', f'Ocorreu um erro: {error}')

@bot.command(name='ajuda')
async def help_command(ctx):
    embed = discord.Embed(title="Comandos Disponíveis", color=0x6A5ACD)
    embed.add_field(name="!previsao_tempo [cidade]", value="Obtém a previsão do tempo para uma cidade.", inline=False)
    embed.add_field(name="!pergunta [pergunta]", value="Faça uma pergunta ao bot.", inline=False)
    embed.add_field(name="!noticias [termo]", value="Busca as últimas notícias sobre um termo.", inline=False)
    await ctx.send(embed=embed)

@bot.command(name='pesquisar_wikipedia')
async def search_wikipedia(ctx, *, query):
    await search_wikipedia_and_send_embed(ctx, query)

async def search_wikipedia_and_send_embed(ctx, query):
    wikipedia_api_url = 'https://pt.wikipedia.org/w/api.php'
    params = {
        'action': 'query',
        'format': 'json',
        'list': 'search',
        'srsearch': query,
        'srlimit': 1,
        'srprop': '',
    }
    async with aiohttp.ClientSession() as session:
        async with session.get(wikipedia_api_url, params=params) as response:
            data = await response.json()
            search_results = data['query']['search']
            if not search_results:
                content = 'Nenhuma informação encontrada.'
            else:
                title = search_results[0]['title']
                snippet = search_results[0]['snippet']
                content = f"**{title}**\n{re.sub(r'<.*?>', '', snippet)}..."
            await send_embed(ctx, "Resultado da pesquisa na Wikipedia", content)

@bot.command(name='previsao_tempo')
async def weather_forecast(ctx, *, cidade):
    async with aiohttp.ClientSession() as session:
        params = {
            'access_key': weatherstack_api_key,
            'query': cidade,
        }
        async with session.get('http://api.weatherstack.com/current', params=params) as response:
            data = await response.json()
            if 'error' in data:
                content = f"Erro ao obter previsão do tempo: {data['error']['info']}"
            else:
                temperature = data['current']['temperature']
                condition = data['current']['weather_descriptions'][0]
                content = f"Condição: {condition}\nTemperatura: {temperature}°C"
            await send_embed(ctx, f"Previsão do Tempo para {cidade}", content)

@bot.command(name='noticias')
async def news_command(ctx, *, query):
    await search_news_and_send_embed(ctx, query)

async def search_news_and_send_embed(ctx, query):
    news_api_url = 'https://newsapi.org/v2/everything'
    params = {
        'q': query,
        'apiKey': news_api_key,
        'language': 'pt',
        'pageSize': 5,
    }
    async with aiohttp.ClientSession() as session:
        async with session.get(news_api_url, params=params) as response:
            data = await response.json()
            articles = data.get('articles', [])
            if not articles:
                content = 'Nenhuma notícia encontrada.'
            else:
                content = '\n'.join([f"**{article['title']}**\n{article['description']}" for article in articles])
            await send_embed(ctx, f"Notícias sobre {query}", content)

@bot.command(name='pergunta')
async def pergunta_command(ctx, *, question):
    response = await ask_gpt3(question)
    await send_embed(ctx, 'Resposta do Bot', response)

async def ask_gpt3(question):
    try:
        response = openai.Completion.create(
            engine="text-davinci-003",
            prompt=question,
            max_tokens=2048
        )
        return response.choices[0].text.strip()
    except Exception as e:
        return f"Erro ao contatar o serviço GPT-3: {str(e)}"

async def send_embed(ctx, title, content):
    embed = discord.Embed(title=title, description=content, color=0x6A5ACD)
    await ctx.send(embed=embed)

bot.run(os.getenv("DISCORD_TOKEN"))
