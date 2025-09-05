import speech_recognition as sr
import pyttsx3
import threading
import pywhatkit

# Initialize recognizer
listener = sr.Recognizer()

# ---------- NEW TALK FUNCTION ----------
def talk(text):
    print(f"Assistant: {text}")

    def speak():
        engine = pyttsx3.init()
        engine.say(text)
        engine.runAndWait()
        engine.stop()

    threading.Thread(target=speak, daemon=True).start()
# --------------------------------------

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
        if 'play' in command:
            song = command.replace('play', '').strip()
            talk(f'Playing {song}') 
            pywhatkit.playonyt(song)

        if 'exit' in command or 'stop' in command or 'bye' in command:
            talk("Goodbye! Have a great day.")
            break

run_assistant()        
