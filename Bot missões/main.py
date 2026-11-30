import random

import discord
from discord.ext import commands

intents = discord.Intents.all()
bot = commands.Bot(".", intents=intents)

@bot.event
async def on_ready():
    print("Bot inicializado com sucesso")

@bot.command()
async def ola(ctx:commands.Context):
    nome=ctx.author.name
    await ctx.reply(f"""Olá, {nome}! Por favor envie o nome do seu personagem e o Rank da Missão desejada.
                    (Ex:.missao Orochimaru, Rank-?)""")

@bot.command()
async def missao(ctx:commands.Context, personagem, rank):
    personagem=personagem
    rank=rank
    await ctx.reply(f"""Ola, {personagem}, Missão {rank} selecionada! Por favor envie as habilidades do seu rank e inferiores neste modelo(.missao(rank da missão Maíusculo) 
            - Hab1
            - Hab2""")
    if rank=="Rank-C":
        @bot.command()
        async def missaoC(ctx:commands.Context, *, mensagem):
            habilidades=mensagem.split("-")
            hab=random.choice(habilidades)
            await ctx.reply(f"Em uma batalha utilize o {hab}, com o C.t rank C e finalize seu oponente!")
    if rank=="Rank-B":
        @bot.command()
        async def missaoB(ctx:commands.Context, *, mensagem):
            habilidades=mensagem.split("-")
            hab=random.choice(habilidades)
            await ctx.reply(f"Em uma batalha utilize o {hab}, com o C.t rank b e finalize seu oponente!")
    if rank=="Rank-A":
        @bot.command()
        async def missaoA(ctx:commands.Context, *, mensagem):
            habilidades=mensagem.split("-")
            hab=random.choice(habilidades)
            await ctx.reply(f"Em uma batalha utilize o {hab}, com o C.t rank A e finalize seu oponente!")
    if rank=="Rank-S":
        @bot.command()
        async def missaoS(ctx:commands.Context, *, mensagem):
            habilidades=mensagem.split("-")
            hab=random.choice(habilidades)
            await ctx.reply(f"Em uma batalha utilize o {hab}, com o C.t rank S e finalize seu oponente!")
    if rank=="Rank-SS":
        @bot.command()
        async def missaoSS(ctx:commands.Context, *, mensagem):
            habilidades=mensagem.split("-")
            hab=random.choice(habilidades)
            await ctx.reply(f"Em uma batalha utilize o {hab}, com o C.t rank C e finalize seu oponente!")
    if rank=="Rank-SSS":
        @bot.command()
        async def missaoSSS(ctx:commands.Context, *, mensagem):
            habilidades=mensagem.split("-")
            hab=random.choice(habilidades)
            await ctx.reply(f"Em uma batalha utilize o {hab}, com o C.t rank C e finalize seu oponente!")
    else:
        await ctx.reply("Rank da missão não selecionado!! Volte do inicio")


bot.run("MTU2NDczNTI0MjcxNDA5MTgxMw.GTVlgu.WxMy-JxGg4wIu95UKUwZzSJUqKxxbPSeMRoexk")