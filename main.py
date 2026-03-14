import speech_recognition as sr
import webbrowser
import pyttsx3
import musiclibrary
from openai import OpenAI

recognizer=sr.Recognizer()
def speak(text):
    engine = pyttsx3.init()
    voices = engine.getProperty('voices')
    engine.setProperty('rate', 190)
    engine.setProperty('volume', 1.0)
    engine.setProperty('voice', voices[1].id)
    engine.say(text)
    engine.runAndWait()
def AiProcess(task):
    client = OpenAI(api_key="")
    response = client.chat.completions.create(
    model="gpt-4o",
    messages=[
        {"role": "system", "content": "You are a virtual and helpful assistant named Jarvis skilled in general task like alexa and google cloud."},
        {"role": "user", "content": task}
    ],
    temperature=0.7)
    return (response.choices[0].message.content)


def processcommand(c):
    if("open google" in c.lower()):
        speak("Opening Google")
        webbrowser.open("https://google.com")
    elif("open youtube" in c.lower()):
        speak("Opening Youtube")
        webbrowser.open("https://youtube.com")
    elif("open facebook" in c.lower()):
        speak("Opening Facebook")
        webbrowser.open("https://facebook.com")
    elif("open ai" in c.lower()):
        speak("Opening Chat GPT")
        webbrowser.open("https://chatgpt.com")
    elif(c.lower().startswith("play")):
        speak("Playing Song. Enjoy The Song Piyush.")
        song=c.lower().split(" ")[1]
        link=musiclibrary.music[song]
        webbrowser.open(link)
    else:
        output=AiProcess(c)
        speak(output)


if __name__=="__main__":
    speak("Initializing Jarvis....")
    speak("Jarvis Activation Code Required.")
    while True:
        try:
            with sr.Microphone() as source:
                print("Listening.......")
                audio = recognizer.listen(source, timeout=2, phrase_time_limit=3)
                command = recognizer.recognize_google(audio)
                print("Recognizing.......")
                print(command)


            if ("jarvis" in command.lower()):
                speak("Jarvis Activated.")
                speak("Hi, How Can I Help You?")
                with sr.Microphone() as source:
                    print("Jarvis Activated.")
                    audio = recognizer.listen(source)
                    task = recognizer.recognize_google(audio)
                    processcommand(task)
            else:
                speak("Hi there, This is a wrong Code to Activate Jarvis.")


        except Exception as e:
            print(e)
