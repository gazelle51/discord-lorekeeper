# main.py
import os
from typing import List
from dotenv import load_dotenv
import discord
from discord import app_commands
from openai import OpenAI

load_dotenv()

DISCORD_TOKEN = os.getenv("DISCORD_TOKEN", "")
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

intents = discord.Intents.default()
intents.message_content = True


class MyClient(discord.Client):
    def __init__(self, *, intents: discord.Intents):
        # Pass intents to the parent Client class
        super().__init__(intents=intents)

        # Explicitly define tree so Mypy and other linters see it
        self.tree = app_commands.CommandTree(self)

    # Required to register slash commands with Discord's servers
    async def setup_hook(self):
        # This copies commands to a specific guild for instant testing
        # Replace GUILD_ID with your server's ID
        # await self.tree.sync(guild=discord.Object(id=GUILD_ID))

        # Or sync globally (can take up to an hour)
        await self.tree.sync()


bot = MyClient(intents=intents)

messages: List = []  # simple memory


@bot.event
async def on_ready():
    print(f"Logged in as {bot.user}")


@bot.event
async def on_message(message):
    if message.author.bot:
        return

    if message.content.startswith("!lore"):
        prompt = message.content.replace("!lore", "").strip()

        # messages.append(
        #     {"user": message.author.display_name, "content": message.content}
        # )
        # if len(messages) > 200:
        #     messages.pop(0)

        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {
                    "role": "system",
                    "content": "You are a dramatic fantasy lore keeper.",
                },
                {"role": "user", "content": prompt},
            ],
        )

        reply = response.choices[0].message.content
        await message.channel.send(reply)


@bot.tree.command(name="hello", description="Say hello to the bot")
async def hello(interaction: discord.Interaction):
    await interaction.response.send_message("Hello there!")


# @bot.tree.command(name="recap", description="Recap the last 100 messages")
# async def recap(ctx):
#     recent = messages[-100:]

#     text = "\n".join(f"{m['user']}: {m['content']}" for m in recent)

#     prompt = f"""
#     Summarise this Discord conversation like a dramatic reality TV narrator.
#     Highlight inside jokes, notable moments, and any recurring themes.

#     Conversation:
#     {text}
#     """

#     response = client.chat.completions.create(
#         model="gpt-4.1-mini",
#         messages=[{"role": "user", "content": prompt}],
#     )

#     summary = response.choices[0].message.content

#     await ctx.send(summary)

# openai.RateLimitError: Error code: 429 - {'error': {'message': 'You exceeded your current quota, please check your plan and billing details. For more information on this error, read the docs: https://platform.openai.com/docs/guides/error-codes/api-errors.', 'type': 'insufficient_quota', 'param': None, 'code': 'insufficient_quota'}}


bot.run(DISCORD_TOKEN)
