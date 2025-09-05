import pyttsx3

def talk(text):
   
        engine = pyttsx3.init()
        voices = engine.getProperty('voices')
        engine.setProperty('voice', voices[1].id)
        engine.setProperty('rate', 150)
        engine.setProperty('volume', 1)
        engine.say(text)
        engine.runAndWait()
        engine.stop()

talk("Hello, I am your mini assistant. How can I help you?")