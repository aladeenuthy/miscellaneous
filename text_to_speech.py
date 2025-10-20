from gtts import gTTS
import os

"""
text to speech program, internet connection is needed
"""
# with open("hi.txt" ,'r') as f:  # reading texts from file to convert to speech
# output = gTTS(text=f.read(), lang="fr", slow=False)
# output.save("output.mp3")
# os.system("start output.mp3")
output = gTTS(text="How are you", lang="en", slow=False) # function that takes in input of text, lang, speed of audio.
output.save('output.mp3')  # saves audio file on your system
os.system("start output.mp3")  # plays audio from system.
