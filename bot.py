import discord
from discord.ext import commands
import yt_dlp
import os

FFMPEG_PATH = "/usr/bin/ffmpeg"

bot = commands.Bot(command_prefix="!")

@bot.event
async def on_ready():
    print(f"{bot.user} is online!")

# Add your commands here (music, purge, link moderation)

bot.run(os.environ['DISCORD_TOKEN'])
