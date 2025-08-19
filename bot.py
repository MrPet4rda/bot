import discord
from discord.ext import commands

intents = discord.Intents.default()
intents.members = True  # potrzebne, żeby bot widział zmiany rang

bot = commands.Bot(command_prefix="!", intents=intents)

# ID kanału, do którego bot ma wysyłać wiadomości
CHANNEL_ID = 1399424423878201555  

@bot.event
async def on_ready():
    print(f"✅ Zalogowano jako {bot.user}")

@bot.event
async def on_member_update(before, after):
    # Sprawdza, czy zmieniły się role
    if before.roles != after.roles:
        # Szuka nowo nadanych ról
        new_roles = [r for r in after.roles if r not in before.roles]
        if new_roles:  
            channel = bot.get_channel(CHANNEL_ID)
            if channel:
                await channel.send(f"{after.mention} Ranga została nadana 🟢")

# ⚠️ Tutaj wklej swój NOWY token bota
bot.run("MTQwNzE1Mzg5ODAxMDk2ODA2NA.GFRZgD.RU6jIA7pr-9rko_LuZAasAI5lYWMQZRLU86j-c")
