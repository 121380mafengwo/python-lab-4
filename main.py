import json
import pyttsx3
import requests

class Speech:
    def __init__(self):
        self.speaker = 0
        self.tts = pyttsx3.init('sapi5')

    def set_voice(self, speaker):
        self.voices = self.tts.getProperty('voices')
        id = self.voices[0].id
        for count, voice in enumerate(self.voices):
            if speaker == count:
                id = voice.id
        return id

    def text2voice(self, speaker=0, text='Ready'):
        self.tts.setProperty('voice', self.set_voice(speaker))
        self.tts.say(text)
        self.tts.runAndWait()

class Recognize:
    def listen(self):
        while True:
            text = input("\nCommand (weather / wind / direction / save / go / close): ").strip().lower()
            if text:
                yield text

def speak(text):
    speech = Speech()
    speech.text2voice(speaker=1, text=text)

def get_weather():
    return {
        "city": "Saint Petersburg",
        "temp": "7",
        "wind": "10",
        "dir": "West",
        "desc": "Cloudy"
    }

if __name__ == "__main__":
    rec = Recognize()
    text_gen = rec.listen()
    speak("Weather assistant for Saint Petersburg started")

    for text in text_gen:
        print("You said:", text)

        if text == "close":
            speak("Goodbye!")
            break

        weather = get_weather()

        if text == "weather":
            msg = f"Saint Petersburg: {weather['temp']} degrees, {weather['desc']}"
            print(msg)
            speak(msg)

        elif text == "wind":
            msg = f"Wind speed: {weather['wind']} kilometers per hour"
            print(msg)
            speak(msg)

        elif text == "direction":
            msg = f"Wind direction: {weather['dir']}"
            print(msg)
            speak(msg)

        elif text == "save":
            with open("weather.txt", "w", encoding="utf-8") as f:
                json.dump(weather, f, indent=2)
            print("Saved to weather.txt")
            speak("Weather saved")

        elif text == "go":
            t = int(weather["temp"])
            w = int(weather["wind"])
            if t < 5 or w > 15:
                res = "Not recommended to go out"
            else:
                res = "You can go out safely"
            print(res)
            speak(res)