import discord
from bot_logic import gen_pass
from discord.ext import commands
from funcion import emojis

# La variable intents almacena los privilegios del bot
intents = discord.Intents.default()
# Activar el privilegio de lectura de mensajes
intents.message_content = True
# Crear un bot en la variable cliente y transferirle los privilegios
bot = commands.Bot(command_prefix="$", intents=intents)

@bot.event
async def on_ready():
    print(f'Hemos iniciado sesión como {bot.user}')

@bot.command()
async def hello(ctx):
    await ctx.send("Hi!")

@bot.command()
async def bye(ctx):
    await ctx.send("adeus🥀")

@bot.command()
async def password(ctx, caracteres: int):
    await ctx.send(gen_pass(int(caracteres)))

bot.run("MTUyNDYwMzMxODQzNjEwMjIzNQ.GMs2fo.e-TErkQ7xcK9EbYlUh66mqQivRCk5CF_p5_lZQ")