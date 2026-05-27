import speech_recognition as sr #take input voice
import webbrowser #for open web
import pyttsx3 # text to voice
import time

recognizer = sr.Recognizer()
engine = pyttsx3.init() #text to voice

def speak(text):
    engine.say(text) #put it into  queue
    engine.runAndWait() #speak the text 

def safe_recognize(audio):
    # retry 3 times (Google API unstable hoti hai kabhi-kabhi)
    for _ in range(3):
        try:
            return recognizer.recognize_google(audio)
        except sr.RequestError:
            print("Network issue, retrying...")
            time.sleep(2)
        except sr.UnknownValueError:
            return ""
    return ""

def processcommand(c):
    c = c.lower()

    if "google" in c:
        speak("Opening Google")
        webbrowser.open("https://www.google.com")

    elif "youtube" in c:
        speak("Opening YouTube")
        webbrowser.open("https://www.youtube.com")

    else:
        speak("Command not understood")

if __name__ == "__main__":
    speak("Initializing Jarvis")

    while True:
        try:
            with sr.Microphone() as source:
                print("Listening for wake word...")
                recognizer.adjust_for_ambient_noise(source, duration=0.5) #background voice remove
                audio = recognizer.listen(source, timeout=3, phrase_time_limit=3)

            word = safe_recognize(audio)
            print("Heard:", word)

            if "jarvis" in word.lower():
                print("Jarvis Active...")
                speak("Yes")
                time.sleep(0.5)

                with sr.Microphone() as source:
                    print("Listening for command...")
                    audio = recognizer.listen(source)

                command = safe_recognize(audio)
                print("Command:", command)

                if command:
                    processcommand(command)

        except Exception as e:
            print("Error:", e)