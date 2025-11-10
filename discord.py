import discord
from discord.ext import commands

intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix="!", intents=intents)

@bot.command()
async def a(ctx):
    await ctx.send("T3K
    https://discord.gg/uVrwnkdH
    T3K
    https://discord.gg/uVrwnkdH
    T3K
    https://discord.gg/uVrwnkdH
    T3K
    https://discord.gg/uVrwnkdH")

@bot.command()
async def nigga(ctx):
    await ctx.send("NIGGA")

    @bot.command()
async def help(ctx):
    await ctx.send("a")

    @bot.command()
async def dms(ctx):
    await ctx.send("check your dms")

    @bot.command()
async def rnd(ctx):
    await ctx.send("https://cdn.discordapp.com/attachments/1435980838075498692/1437070521396363406/screenshot.png?ex=6911e7b7&is=69109637&hm=61f7016584b6e592d5cdea649300734f3db9bc04029f76dbc1595ab85d7af43b&")


  @bot.command()
async def ping(ctx):
    await ctx.send("pong")

    
bot.run("token")
