from gtts import gTTS
import os

texto = "eu sou o melhor, o mais belo, meu nome é Pablo Alexandre"
lingua = "es"

tts = gTTS(texto, lang=lingua)
tts.save("audio.mp3")

os.system('ffplay audio.mp3')

