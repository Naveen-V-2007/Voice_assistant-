import pyttsx3
import datetime
import speech_recognition as sr
import webbrowser
import wikipedia
import os


engine = pyttsx3.init("espeak")



def speak(audio):
    engine.say(audio)
    engine.runAndWait()
def get_command():
    r=sr.Recognizer()
    with sr.Microphone() as source:
        r.adjust_for_ambient_noise(source)
        print("Speak now")
        speak("Speak now")
        audio = r.listen(source)
    try:
        text=r.recognize_google(audio,language='en-IN')
        print("you said " , text)
    except sr.UnknownValueError:
        print("Google Speech Recognition could not understand audio")
    except sr.RequestError :
        print("internet error")
        return None
    return text
def wishme():
    hour = int(datetime.datetime.now().hour)
    if hour>=0 and hour<12:
        speak("Good Morning")
    elif hour>=12 and hour<18:
        speak("Good Afternoon")
    else:
        speak("Good Evening")
    speak("hlo  this is naveen's assistant how can i help you")
if __name__ == "__main__":
    voice = engine.getProperty('voices')
    engine.setProperty('voice', voice[1].id)
    wishme()
    while True:
        text=get_command().lower()

        if "open" in text:
            site=text.replace("open", "").strip()
            url="https://www." + site + ".com"
            webbrowser.open(url)
        elif "wikipedia" in text:
            site = text.replace("wikipedia", "").strip()

            try:
                result = wikipedia.summary(site, sentences=2)
                speak("According to Wikipedia")
                print(result)
                speak(result)

            except wikipedia.exceptions.DisambiguationError as e:
                speak("The topic is ambiguous. Please be more specific.")
                print("Possible options:")
                for option in e.options[:5]:
                    print(option)

            except wikipedia.exceptions.PageError:
                speak("Sorry, I could not find that topic on Wikipedia.")

        elif text == "exit":
            speak("Goodbye")
            exit()
        elif text == "the time":
            strTime = datetime.datetime.now().strftime("%H:%M:%S")
            speak(f"sir,the time is {strTime}")
        elif "system" in text:
            app=text.replace("system", "").strip()
            os.system(app)
        else :
            print("please enter a valid command")
            speak("please enter a valid command")




