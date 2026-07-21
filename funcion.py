import random

def emojis(jaja):
    emojos = "🥀🤡🤠💀😭🗿🗣️"
    texto = ""

    for _ in range(jaja):
        texto += random.choice(emojos)

    return texto