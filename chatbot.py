import speech_recognition as sr
import pyttsx3

# 1. Initialize the "Voice" (Text-to-Speech)
engine = pyttsx3.init()
def speak(text):
    print(f"Chatbot: {text}")
    engine.say(text)
    engine.runAndWait()

# 2. Initialize the "Ear" (Speech-to-Text)
def listen():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        # Adjust for background noise
        r.adjust_for_ambient_noise(source, duration=1)
        audio = r.listen(source)
    
    try:
        query = r.recognize_google(audio)
        print(f"You: {query}")
        return query.lower()
    except Exception:
        return ""

# 3. The Main Chat Loop
speak("Hello! I am your Python chatbot. How can I help you?")

while True:
    user_input = listen()

    if "hello" in user_input:
        speak("Hi there! Hope you're having a great day.")
    
    elif "your name" in user_input:
        speak("I am a Python 3.10 bot running on your computer.")

    elif "time" in user_input:
        from datetime import datetime
        now = datetime.now().strftime("%H:%M")
        speak(f"The current time is {now}")

    elif "stop" in user_input or "exit" in user_input:
        speak("Goodbye!")
        break

    elif user_input != "":
        speak("I heard you, but I don't know how to respond to that yet.")
