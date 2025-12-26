import discord
from discord.ext import commands
from discord import app_commands
import random

GUILD_ID = 1449187535161917533

intents = discord.Intents.default()
bot = commands.Bot(command_prefix="/", intents=intents)

@bot.event
async def on_ready():
    guild = discord.Object(id=GUILD_ID)
    bot.tree.copy_global_to(guild=guild)
    await bot.tree.sync(guild=guild)
    print("✅ SNOOPY SE CONECTO")

# ---------- COMANDOS ----------

@bot.tree.command(name="say", description="El bot repite tu mensaje")
async def say(interaction: discord.Interaction, texto: str):
    await interaction.response.send_message(texto)

@bot.tree.command(name="imagen", description="Enviar imagen por URL")
async def imagen(interaction: discord.Interaction, url: str):
    embed = discord.Embed(title="🖼 Imagen")
    embed.set_image(url=url)
    await interaction.response.send_message(embed=embed)

@bot.tree.command(name="moneda", description="Lanza una moneda")
async def moneda(interaction: discord.Interaction):
    resultado = random.choice(["🪙 Cara", "🪙 Cruz"])
    await interaction.response.send_message(f"Resultado: **{resultado}**")

@bot.tree.command(name="gift", description="Enviar un GIF por URL")
async def gift(interaction: discord.Interaction, url: str):
    embed = discord.Embed(title="🎬 GIF")
    embed.set_image(url=url)
    await interaction.response.send_message(embed=embed)

bot.run("MTQ0OTE4MzcxMjAyMDM5ODEwMw.GxCD_S.V8DNOGUiElr_MkL2Ed4NYTYXZ8nR64iugwxzB0")

#------------TODO FUNCIONA BIEN ---------------------
#----------- codigo de vinculacion : python bot.py------------
#------------ apagar bot : ctrl + c---------------------------
