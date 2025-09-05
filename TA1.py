import pyttsx3


engine = pyttsx3.init()

# Change voice (male / female)
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[0].id)   # voices[0] = male, voices[1] = female

# Adjust speed (default ~200)
engine.setProperty('rate', 150)

# Adjust volume (0.0 to 1.0)
engine.setProperty('volume', 1)

# Speak text
engine.say("I can read any text you give me.")

# Run speech
engine.runAndWait()


