import pyttsx3
import speech_recognition as sr
import random
import webbrowser
import datetime
from plyer import notification
import pyautogui 
import wikipedia
import pywhatkit as pwk



engine = pyttsx3.init()
voices = engine.getProperty('voices')
engine.setProperty('voice',voices[0].id)
engine.setProperty("rate",200)

def speak(audio):
    engine.say(audio)
    engine.runAndWait()

a = "t"
b = "v"

print("hello my self ashvis")
speak("hello my self ashvis")
print(f"Choose Way to Give Prompt: {a} for type command and {b} for voice commands")
speak(f"Choose Way to Give Prompt: {a} for type command and {b} for voice commands")
user_choice = input("Select Way : ")

if user_choice == a:
    def command():
        command = input("Type your command : ")
        return command
    
elif user_choice == b:    
    def command():
        content = " "
        while content == " ":
            r = sr.Recognizer()
            with sr.Microphone() as source:
                print("say something.....")
                audio = r.listen(source) 

            try:
                content = r.recognize_google(audio, language='en-in')
                print("You said.............." + content)
            except Exception as e:
                print("Please try again...")

        return content


def main_process():
    while True:
        request = command().lower() 
        if "hello" in request:
            speak("welcome, how are you")
        # Playing music from youtube
        elif "play music solid body" in request:
             webbrowser.open("https://youtu.be/ou-litQ9hWQ?list=RDou-litQ9hWQ")
        elif "play music" in request:
            speak("play music")
            song = random.randint(1,5)
            if song == 1:
                webbrowser.open("https://youtu.be/ou-litQ9hWQ?list=RDou-litQ9hWQ")
            elif song == 2:
                webbrowser.open("https://youtu.be/9tqh2G0cX-A?list=RDou-litQ9hWQ")
            elif song == 3:
                webbrowser.open("https://youtu.be/b4b1cMVZOUU?list=RDou-litQ9hWQ")
            elif song == 4:
                webbrowser.open("https://youtu.be/hzTg4zPBtDU?list=RDhzTg4zPBtDU")
            elif song == 5:
                webbrowser.open("https://youtu.be/IyYC3Ayr1f0?list=RDIyYC3Ayr1f0")
        # Saying time
        elif "say time" in request:
            now_time = datetime.datetime.now().strftime("%H:%M")
            speak("current time is " + str(now_time))
        # Saying date
        elif "say date" in request:
            now_date = datetime.datetime.now().strftime("%d:%m")
            speak("current date is " + str(now_date))
        # Adding tasks in file
        elif "new task" in request:
            task = request.replace("new task", "")
            task = task.strip()
            if task != "":
                speak("Adding task : " + task)
                with open("todo.txt", "a") as file:
                    file.write(task + "\n")
        # Speak task and show notification
        elif "speak task" in request:
            with open("todo.txt", "r")as file:
                speak("work we have to do today is : " + file.read())
        elif "show work" in request:
            with open ("todo.txt", "r") as file:
                tasks = file.read()
                notification.notify(
                    title = "today's wprk",
                    message = tasks
                )
        # Open Applications on user command
        elif "open" in request:
            query = request.replace("open", "")
            pyautogui.press("super")
            pyautogui.typewrite(query)
            pyautogui.sleep(2)
            pyautogui.press("enter")
        # Wikipedia Searching
        elif "wikipedia" in request:  
            request = request.replace("wikipedia", "")
            result = wikipedia.summary(request, sentences=2)
            print(result)
            speak(result)
        #  Google searhing on user command
        elif "google search" in request:
            request = request.replace("google search", "")
            webbrowser.open("http://www.google.com/search?q="+request)
        # Youtube searching on user command
        elif "youtube search" in request:   
            request = request.replace("youtube search", "")
            webbrowser.open("https://www.youtube.com/results?search_query="+request)
        # Sending Messages on Whatsapp
        elif "send whatsapp" in request:
            now = datetime.datetime.now()
            hour = now.hour
            minute = now.minute + 2
            request = request.replace("send whatsapp", "")
            pwk.sendwhatmsg("+917878631563", request, hour, minute, 30)
   

main_process()    