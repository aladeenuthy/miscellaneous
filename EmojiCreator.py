message = input(">")


def Emoji_creator(message):
    words = message.split(" ")
    emojis = {
        ":)": "☺",
        ":(": "😥",
        ":/": "😠",
    }
    output = ""
    for word in words:
        output += emojis.get(word, word) + " "
    return output


print(Emoji_creator(message))
