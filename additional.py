import json
import pyttsx3
import requests
import webbrowser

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
            text = input("\nEnter command (English): ").strip().lower()
            if text:
                yield text

def speak(text):
    speech = Speech()
    speech.text2voice(speaker=1, text=text)

current_word = None
word_data = None

def search_word(word):
    global current_word, word_data
    try:
        url = f"https://api.dictionaryapi.dev/api/v2/entries/en/{word}"
        res = requests.get(url, timeout=3)
        if res.status_code != 200:
            return False
        word_data = res.json()[0]
        current_word = word
        return True
    except:
        return False

if __name__ == "__main__":
    rec = Recognize()
    text_gen = rec.listen()
    speak("Interactive dictionary ready. You can find any word.")
    print("✅ Interactive dictionary ready!")
    print("Commands: find [word] | meaning | example | save | link | close")

    for text in text_gen:
        print("Command:", text)

        if text == "close":
            speak("Goodbye!")
            break

        if text.startswith("find "):            
            word = text.replace("find ", "").strip()
            if not word:
                speak("Please enter a word after find")
                print("❌ Use: find hello")
                continue

            ok = search_word(word)
            if ok:
                msg = f"Found word: {word}"
                print(f"✅ {msg}")
                speak(msg)
            else:
                msg = f"Word not found: {word}"
                print(f"❌ {msg}")
                speak(msg)
            continue

        if not current_word:
            speak("Please find a word first")
            print("❌ Please use: find [word] first")
            continue

        if text == "meaning":
            meaning = word_data['meanings'][0]['definitions'][0]['definition']
            print(f"📚 Meaning: {meaning}")
            speak(meaning)

        elif text == "example":
            ex = word_data['meanings'][0]['definitions'][0].get('example', 'No example available')
            print(f"📄 Example: {ex}")
            speak(ex)

        elif text == "save":
            with open(f"{current_word}.txt", "w", encoding="utf-8") as f:
                json.dump(word_data, f, indent=2)
            print(f"💾 Saved to {current_word}.txt")
            speak("Word saved successfully")

        elif text == "link":
            webbrowser.open(f"https://api.dictionaryapi.dev/api/v2/entries/en/{current_word}")
            print(f"🔗 Opened link for {current_word}")
            speak("Link opened")

        else:
            speak("Unknown command")
            print("❌ Unknown command")