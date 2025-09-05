import pyttsx3
import speech_recognition as sr

listener = sr.Recognizer()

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

def take_command():
    try:
        with sr.Microphone() as source:
            print("Listening...")
            voice = listener.listen(source)
            command = listener.recognize_google(voice)
            command = command.lower()
            print(f"User: {command}")
    except:
        command = ""
    return command

def run_assistant():
    talk("Hello, I am your mini assistant. How can I help you?")
    while True:
        command= take_command()

run_assistant()        