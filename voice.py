import pyttsx3
import speech_recognition as sr

# Initialize the text-to-speech engine
engine = pyttsx3.init()

def speak(text):
    engine.say(text)
    engine.runAndWait()

# Initialize the recognizer
r = sr.Recognizer()

with sr.Microphone() as source:
    print("Speak something...")
    # Listen for the user's voice
    audio = r.listen(source)

    try:
        # Convert speech to text using Google Recognition
        text = r.recognize_google(audio)
        print("You said:", text)
        speak("You said " + text)
        
    except:
        print("Sorry, I could not understand")