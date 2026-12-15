import discord
from discord.ext import commands
import os
import asyncio
import random
TOKEN = os.gentenv("TOKEN")
bot.run(TOKEN)

# Token uthao environment variable se
TOKEN = os.getenv('DISCORD_TOKEN')

if not TOKEN:
    print("Error: DISCORD_TOKEN missing!")
    exit()

# Intents setup
intents = discord.Intents.default()
intents.message_content = True
intents.messages = True
intents.voice_states = True
intents.guilds = True

bot = commands.Bot(command_prefix='!', intents=intents)

# Auto Reply Database (Tum yahan changes kar sakte ho)
AUTO_REPLIES = {
    "hello": ["Hi!", "Hello there!", "Hey 👋"],
    "spam": ["Ready to spam!", "Let's go!"],
    "help": ["Use !spam <number> or !join voice"]
}

@bot.event
async def on_ready():
    print(f'✅ Bot Logged in as: {bot.user}')
    await bot.change_presence(status=discord.Status.online)

@bot.event
async def on_message(message):
    # Khud ke message ignore karein
    if message.author == bot.user:
        return

    # Agar command hai (!), toh process karo
    if message.content.startswith('!'):
        await bot.process_commands(message)
        return

    # --- AUTO REPLY LOGIC ---
    content = message.content.lower().strip()
    
    for keyword, responses in AUTO_REPLIES.items():
        if keyword in content:
            reply = random.choice(responses)
            await message.channel.send(reply)
            return
    
    # Default reply (Optional: Agar chahte ho ki har msg ka reply aaye)
    # await message.channel.send("I heard you! 🤖")

@bot.command(name='join')
async def join(ctx):
    if ctx.author.voice is None:
        await ctx.send("⚠️ You are not in a voice channel!")
        return
    vc = await ctx.author.voice.channel.connect()
    await ctx.send(f"🎵 Joined {ctx.author.voice.channel.name}")

@bot.command(name='leave')
async def leave(ctx):
    if ctx.voice_client is not None:
        await ctx.voice_client.disconnect()
        await ctx.send("👋 Left the voice channel.")

@bot.command(name='spam')
async def spam(ctx, amount=5):
    """Spam messages with delay"""
    msgs = ["SPAM!", "@everyone", "Discord Bot 🤖", "Look at this!"]
    for _ in range(amount):
        await ctx.channel.send(random.choice(msgs))
        await asyncio.sleep(0.8) # Rate limit se bachne ke liye wait
    await ctx.send(f"✅ Sent {amount} spam messages.")

try:
    bot.run(TOKEN, bot=False)
except Exception as e:
    print(f"Error: {e}")
