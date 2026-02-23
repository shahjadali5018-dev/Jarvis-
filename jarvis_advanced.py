import pyttsx3
import speech_recognition as sr

class AdvancedAI:
    def __init__(self):
        self.engine = pyttsx3.init('sapi5')
        self.voice = self.engine.getProperty('voices')[0]  # Set to Hindi voice
        self.engine.setProperty('voice', self.voice.id)

    def speak(self, text):
        self.engine.say(text)
        self.engine.runAndWait()

    def listen(self):
        recognizer = sr.Recognizer()
        with sr.Microphone() as source:
            print("Listening...")
            audio = recognizer.listen(source)
        try:
            print("Recognizing...")
            command = recognizer.recognize_google(audio, language='hi-IN')
            return command
        except sr.UnknownValueError:
            print("Sorry, I did not understand that.")
            return None
        except sr.RequestError:
            print("Could not request results from Google Speech Recognition service.")
            return None

    def run(self):
        self.speak('नमस्ते! मैं आपका सहायता तत्व हूं।')
        while True:
            command = self.listen()
            if command:
                self.process_command(command)

    def process_command(self, command):
        command = command.lower()
        if 'नमस्ते' in command:
            self.speak('नमस्ते, कैसे मदद कर सकता हूं?')
        elif 'खुश रहो' in command:
            self.speak('आप भी खुश रहें!')
        elif 'बंद करो' in command:
            self.speak('धन्यवाद, फिर मिलेंगे!')
            exit()
        else:
            self.speak('मुझे खेद है, मैं इस कमांड को समझ नहीं पा रहा।')

if __name__ == '__main__':
    assistant = AdvancedAI()
    assistant.run()