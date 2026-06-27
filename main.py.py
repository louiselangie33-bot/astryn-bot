# NAME=AstrynBot
# TYPE=bot
# MAIN=main.py
# RAM=100
# AUTORESTART=true
# VERSION=latest

import discord
from discord import app_commands

TOKEN = "TON_TOKEN_ICI" # <-- N'oublie pas de remettre ton token !

# Configuration des ID de tes rôles
ROLES = {
    "femme": 1514324685909659871,
    "homme": 1520386627493564567,
    "non_genre": 1520400866111131810,
    "mineur": 1502364474114445574,
    "majeur": 1502444161352335390,
    "revive_chat": 1510598812677181470,
    "pub_tiktok": 1510601997848678483,
    "ping_voc": 1510601913568067654,
    "ping_annonce": 1510602085228351498
}

class RoleButton(discord.ui.Button):
    def __init__(self, label, role_key, style=discord.ButtonStyle.blurple):
        super().__init__(label=label, style=style, custom_id=f"role_{role_key}")
        self.role_key = role_key

    async def callback(self, interaction: discord.Interaction):
        role_id = ROLES.get(self.role_key)
        role = interaction.guild.get_role(role_id)
        if not role:
            await interaction.response.send_message("❌ Erreur : Le rôle n'existe pas.", ephemeral=True)
            return
        if role in interaction.user.roles:
            await interaction.user.remove_roles(role)
            await interaction.response.send_message(f"🔴 Le rôle **{role.name}** vous a été retiré.", ephemeral=True)
        else:
            await interaction.user.add_roles(role)
            await interaction.response.send_message(f"🟢 Le rôle **{role.name}** vous a été attribué !", ephemeral=True)

class RoleView(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=None)
        self.add_item(RoleButton("Femme 👩", "femme", discord.ButtonStyle.success))
        self.add_item(RoleButton("Homme 👨", "homme", discord.ButtonStyle.blurple))
        self.add_item(RoleButton("Non-genré 👥", "non_genre", discord.ButtonStyle.secondary))
        self.add_item(RoleButton("Mineur 🔞", "mineur", discord.ButtonStyle.danger))
        self.add_item(RoleButton("Majeur ✅", "majeur", discord.ButtonStyle.success))
        self.add_item(RoleButton("Pub TikTok 🎬", "pub_tiktok", discord.ButtonStyle.blurple))
        self.add_item(RoleButton("Ping Voc 🔊", "ping_voc", discord.ButtonStyle.blurple))
        self.add_item(RoleButton("Revive Chat 💬", "revive_chat", discord.ButtonStyle.blurple))
        self.add_item(RoleButton("Ping Annonce 📢", "ping_annonce", discord.ButtonStyle.blurple))

class MyClient(discord.Client):
    def __init__(self):
        intents = discord.Intents.all()
        super().__init__(intents=intents)
        self.tree = app_commands.CommandTree(self)

    async def on_ready(self):
        print(f"🔥 {self.user} est en ligne !")
        self.add_view(RoleView())
        try:
            await self.tree.sync()
        except Exception as e:
            print(f"Erreur synchro : {e}")

client = MyClient()

@client.tree.command(name="roles_menu", description="Envoie le menu de choix des rôles")
@app_commands.checks.has_permissions(administrator=True)
async def roles_menu(interaction: discord.Interaction):
    embed = discord.Embed(title="🎭 CHOIX DES RÔLES", description="Cliquez sur les boutons !", color=discord.Color.purple())
    await interaction.response.send_message(embed=embed, view=RoleView())

@client.tree.command(name="reglement", description="Affiche le règlement")
async def reglement(interaction: discord.Interaction):
    embed = discord.Embed(title="# 𝚁𝙴𝙶𝙻𝙴𝙼𝙴𝙽𝚃", description="• **𝗥𝗲𝗴𝗹𝗲 𝟭 :** No NSFW...\n• **𝗥𝗲𝗴𝗹𝗲 𝟮 :** Staff decisif...\n• **𝗥𝗲𝗴𝗹𝗲 𝟯 :** Salons...", color=discord.Color.blue())
    await interaction.response.send_message(embed=embed)

client.run(TOKEN)