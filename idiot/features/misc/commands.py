import discord
import random
import json
from discord import app_commands

@app_commands.command(name="ship", description="Create a ship of two people!")
async def ship_cmd(interaction: discord.Interaction):
  ship_percentage = random.randint(0,100)
  


def register(tree: app_commands.CommandTree) -> None:
    """Call once, right after creating the CommandTree and before the
    first tree.sync() -- same integration point as economy.commands/
    games.commands/gambling.commands."""
    tree.add_command(ship_cmd)
