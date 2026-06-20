import speech_recognition as sr
import pyttsx3
import google.generativeai as genai
import webbrowser
import datetime
import wikipedia

# Gemini API Key
genai.configure(api_key="")

model = genai.GenerativeModel("gemini-2.5-flash")

engine = pyttsx3.init()

def speak(text):
    print("Jarvis:", text)
    engine.say(text)
    engine.runAndWait()

def listen():
    r = sr.Recognizer()

    with sr.Microphone() as source:
        print("Listening...")
        r.adjust_for_ambient_noise(source)

        try:
            audio = r.listen(source)
            command = r.recognize_google(audio)
            print("You:", command)
            return command.lower()

        except:
            return ""

speak("Hello, I am Jarvis. How can I help you?")

while True:

    command = listen()

    if command == "":
        continue

    elif "time" in command:
        time = datetime.datetime.now().strftime("%I:%M %p")
        speak(f"The time is {time}")

    elif "open google" in command:
        webbrowser.open("https://google.com")
        speak("Opening Google")

    elif "open youtube" in command:
        webbrowser.open("https://youtube.com")
        speak("Opening YouTube")

    elif "wikipedia" in command:
        topic = command.replace("wikipedia", "")
        result = wikipedia.summary(topic, sentences=2)
        speak(result)

    elif "exit" in command or "stop" in command:
        speak("Goodbye")
        break

    else:
        response = model.generate_content(command)
        speak(response.text)