# -*- coding: utf-8 -*-
import discord
from discord.ext import commands
import random 

intents = discord.Intents.all()
bot = commands.Bot(command_prefix="!", intents=intents)

# Variáveis do jogo da velha
tabuleiro = ["1","2","3","4","5","6","7","8","9"]
jogo_ativo = False

@bot.event
async def on_ready():
    print("Bot inicializado com sucesso!")

def mostrar():
    return f"""
```
{tabuleiro[0]} | {tabuleiro[1]} | {tabuleiro[2]}
---------
{tabuleiro[3]} | {tabuleiro[4]} | {tabuleiro[5]}
---------
{tabuleiro[6]} | {tabuleiro[7]} | {tabuleiro[8]}
```
"""

def verificar_vitoria(jogador):
    # Linhas
    if (tabuleiro[0] == jogador and tabuleiro[1] == jogador and tabuleiro[2] == jogador):
        return True
    if (tabuleiro[3] == jogador and tabuleiro[4] == jogador and tabuleiro[5] == jogador):
        return True
    if (tabuleiro[6] == jogador and tabuleiro[7] == jogador and tabuleiro[8] == jogador):
        return True
    # Colunas
    if (tabuleiro[0] == jogador and tabuleiro[3] == jogador and tabuleiro[6] == jogador):
        return True
    if (tabuleiro[1] == jogador and tabuleiro[4] == jogador and tabuleiro[7] == jogador):
        return True
    if (tabuleiro[2] == jogador and tabuleiro[5] == jogador and tabuleiro[8] == jogador):
        return True
    # Diagonais
    if (tabuleiro[0] == jogador and tabuleiro[4] == jogador and tabuleiro[8] == jogador):
        return True
    if (tabuleiro[2] == jogador and tabuleiro[4] == jogador and tabuleiro[6] == jogador):
        return True
    return False

def bot_jogar():
    # Tenta ganhar
    for i in range(9):
        if tabuleiro[i] == str(i+1):
            tabuleiro[i] = "O"
            if verificar_vitoria("O"):
                return i+1
            tabuleiro[i] = str(i+1)
    # Tenta bloquear o jogador
    for i in range(9):
        if tabuleiro[i] == str(i+1):
            tabuleiro[i] = "X"
            if verificar_vitoria("X"):
                tabuleiro[i] = "O"
                return i+1
            tabuleiro[i] = str(i+1)
    # Toma o centro
    if tabuleiro[4] == "5":
        tabuleiro[4] = "O"
        return 5
    # Toma um canto
    for i in [0, 2, 6, 8]:
        if tabuleiro[i] == str(i+1):
            tabuleiro[i] = "O"
            return i+1
    # Toma qualquer espaço
    for i in range(9):
        if tabuleiro[i] == str(i+1):
            tabuleiro[i] = "O"
            return i+1
    return -1

@bot.command(name="b_Olá")
async def b_ola(ctx:commands.Context):
    nome = ctx.author.name
    await ctx.reply(f"Olá, {nome}! Tudo bem? Como você está?\n\nUse `!b_comands` para ver todos os comandos! 📋")

@bot.command(name="b_Copião")
async def b_copiao(ctx:commands.Context, *, texto):
    await ctx.reply(texto)

@bot.command(name="b_comands")
async def b_comands(ctx):
    await ctx.send("""
**📋 COMANDOS DISPONÍVEIS:**

**Diversão:**
`!b_Olá` - Saudação personalizada
`!b_Copião <texto>` - Repete o que você fala
`!b_Games` - Lista de jogos disponíveis

**Jogos:**
`!b_jgdvelha` - Iniciar Jogo da Velha
`!b_Jogar <número>` - Fazer uma jogada (1-9)
`!b_ppt <pedra/papel/tesoura>` - Pedra, Papel ou Tesoura

Em breve, mais comandos e jogos incríveis! Fique ligado! 🚀
""")

@bot.command(name="b_Games")
async def b_Games(ctx):
    await ctx.send("""
**🎮 JOGOS DISPONÍVEIS:**

✅ **Jogo da Velha** - `!b_jgdvelha` para começar
✅ **Pedra, Papel ou Tesoura** - `!b_ppt <escolha>`

🎯 **Em breve:**
🔜 Mais jogos incríveis vêm por aí!

Fique de olho para novas notificações! 👀
""")

@bot.command(name="b_jgdvelha")
async def b_jgdvelha(ctx):
    global tabuleiro, jogo_ativo
    tabuleiro = ["1","2","3","4","5","6","7","8","9"]
    jogo_ativo = True
    await ctx.send("Jogo da velha começou! Você é X, eu sou O\n" + mostrar())

@bot.command(name="b_Jogar")
async def b_jogar(ctx, pos:int):
    global jogo_ativo
    
    if not jogo_ativo:
        await ctx.send("Comece um jogo com `!b_jgdvelha`!")
        return
    
    if pos < 1 or pos > 9:
        await ctx.send("Posição inválida! Use números de 1 a 9")
        return
    
    if tabuleiro[pos-1] == "X" or tabuleiro[pos-1] == "O":
        await ctx.send("Essa posição já foi usada!")
        return

    # Jogada do usuário
    tabuleiro[pos-1] = "X"
    
    if verificar_vitoria("X"):
        await ctx.send("Você venceu! 🎉\n" + mostrar())
        jogo_ativo = False
        return
    
    # Verifica empate
    if all(cell in ["X", "O"] for cell in tabuleiro):
        await ctx.send("Empate! 🤝\n" + mostrar())
        jogo_ativo = False
        return
    
    # Jogada do bot
    bot_jogar()
    await ctx.send("Minha vez!\n" + mostrar())
    
    if verificar_vitoria("O"):
        await ctx.send("Eu venci! 🤖\n" + mostrar())
        jogo_ativo = False
        return
    
    # Verifica empate após jogada do bot
    if all(cell in ["X", "O"] for cell in tabuleiro):
        await ctx.send("Empate! 🤝\n" + mostrar())
        jogo_ativo = False

@bot.command(name="b_ppt")
async def b_ppt(ctx, escolha: str):
    opcoes = ["pedra", "papel", "tesoura"]
    escolha = escolha.lower()

    if escolha not in opcoes:
        await ctx.send("Escolha pedra, papel ou tesoura!")
        return

    # 50% de chance de ganhar, 50% de chance aleatório
    if random.random() < 0.5:
        # Bot tenta ganhar
        if escolha == "pedra":
            bot_escolha = "papel"
        elif escolha == "papel":
            bot_escolha = "tesoura"
        else:  # tesoura
            bot_escolha = "pedra"
    else:
        # Bot escolhe aleatório
        bot_escolha = random.choice(opcoes)

    if escolha == bot_escolha:
        resultado = "Empate!"
    elif (escolha == "pedra" and bot_escolha == "tesoura") or \
         (escolha == "papel" and bot_escolha == "pedra") or \
         (escolha == "tesoura" and bot_escolha == "papel"):
        resultado = "Você ganhou! 🎉"
    else:
        resultado = "O bot ganhou! 🤖"

    await ctx.send(f"Você escolheu **{escolha}**\nBot escolheu **{bot_escolha}**\n{resultado}")

if __name__ == "__main__":
    bot.run("MTQ4MjgxMDU4NjExMzc3MzcwOQ.GrlpeB.kFu6E1Fn6dgCgy0QjeYBSh9hefkd0NJUvzU9yY")