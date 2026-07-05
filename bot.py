import discord
import pocketbase
import aiohttp
import os
from dotenv import load_dotenv

load_dotenv()

intents = discord.Intents.default()
client = pocketbase.Client(os.getenv('PB_URL'))
db = client.admins.auth_with_password(os.getenv('PB_EMAIL'), os.getenv('PB_PASSWORD'))

bot = discord.Bot(intents=intents)


@bot.event
async def on_ready():
    print(f'We have logged in as {bot.user}')

async def get_github_downloads():
    
    url = "https://api.github.com/repos/VocPass/android/releases"
    async with aiohttp.ClientSession() as session:
        async with session.get(url) as r:
            releases = await r.json()
    total = 0
    lines = []
    for release in releases:
        for asset in release.get("assets", []):
            count = asset["download_count"]
            lines.append(f"{release['tag_name']} - {asset['name']}: {count}")
            total += count
    lines.append(f"全部版本總下載次數: {total}")
    return "\n".join(lines)


@bot.slash_command(name="status", description="See system status")
async def status(ctx):
    if ctx.author.id != int(os.getenv('owner_id')):
        await ctx.respond("You don't have permission to use this command.", ephemeral=True)
        return
    await ctx.defer(ephemeral=True)
    downloads_info = await get_github_downloads()
    users = client.collection('users').get_list().total_items
    share_curriculum = client.collection('users').get_list(query_params={"filter": "curriculum_status = True"}).total_items
    device = client.collection('notify').get_list().total_items
    restaurant = client.collection('restaurant').get_list().total_items
    w2m_events = client.collection('w2m_events').get_list().total_items
    embed = discord.Embed(title="System Status", color=0x00ff00)
    embed.add_field(name="Total Users", value=str(users), inline=False)
    embed.add_field(name="Shared Curriculum", value=str(share_curriculum), inline=False)
    embed.add_field(name="Total Devices", value=str(device), inline=False)
    embed.add_field(name="Total Restaurants", value=str(restaurant), inline=False)
    embed.add_field(name="Total W2M Events", value=str(w2m_events), inline=False)
    embed.add_field(name="Android Downloads", value=downloads_info, inline=False)
    await ctx.respond(embed=embed, ephemeral=True)

@bot.event
async def on_message(message: discord.Message):
    if message.author == bot.user:
        return
    if str(message.channel.id) in os.getenv('channel').split(','):
        await message.author.ban(delete_message_seconds=1 * 60 * 24, reason="You are not allowed to send messages in this channel.")
        
bot.run(os.getenv('TOKEN'))