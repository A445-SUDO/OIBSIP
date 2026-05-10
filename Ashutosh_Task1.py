import speech_recognition as sr
import pyttsx3
import datetime
import webbrowser
import wikipedia
import sys

class VoiceAssistant:
    """
    A modular Voice Assistant capable of basic speech recognition, 
    web searching, and providing time/date information.
    """
    def __init__(self, name="Assistant"):
        self.name = name
        
        # Initialize text-to-speech engine
        self.engine = pyttsx3.init()
        
        # Configure voice properties (optional: changing voice to female/male)
        voices = self.engine.getProperty('voices')
        self.engine.setProperty('voice', voices[0].id) 
        self.engine.setProperty('rate', 175) # Speed of speech
        
        # Initialize speech recognizer
        self.recognizer = sr.Recognizer()

    def speak(self, text):
        """Converts text to speech."""
        print(f"[{self.name}]: {text}")
        self.engine.say(text)
        self.engine.runAndWait()

    def greet_user(self):
        """Greets the user based on the current time of day."""
        hour = datetime.datetime.now().hour
        if 0 <= hour < 12:
            self.speak("Good Morning!")
        elif 12 <= hour < 18:
            self.speak("Good Afternoon!")
        else:
            self.speak("Good Evening!")
        self.speak(f"I am your {self.name}. How can I help you today?")

    def listen(self):
        """Listens to microphone input and returns it as text."""
        with sr.Microphone() as source:
            print("\nListening...")
            # Adjust for ambient noise to improve accuracy
            self.recognizer.adjust_for_ambient_noise(source, duration=1)
            try:
                audio = self.recognizer.listen(source, timeout=5, phrase_time_limit=5)
                print("Recognizing...")
                query = self.recognizer.recognize_google(audio).lower()
                print(f"[User]: {query}")
                return query
            except sr.WaitTimeoutError:
                pass
            except sr.UnknownValueError:
                self.speak("Sorry, I didn't catch that. Could you say it again?")
            except sr.RequestError:
                self.speak("Network error. Please check your internet connection.")
            return None

    def process_command(self, query):
        """Processes the recognized text command."""
        if query is None:
            return

        if 'hello' in query or 'hi' in query:
            self.speak("Hello! How can I assist you today?")
            
        elif 'time' in query:
            current_time = datetime.datetime.now().strftime("%I:%M %p")
            self.speak(f"The current time is {current_time}")
            
        elif 'date' in query:
            current_date = datetime.datetime.now().strftime("%B %d, %Y")
            self.speak(f"Today's date is {current_date}")
            
        elif 'wikipedia' in query:
            self.speak("Searching Wikipedia...")
            query = query.replace("wikipedia", "").strip()
            try:
                results = wikipedia.summary(query, sentences=2)
                self.speak("According to Wikipedia:")
                self.speak(results)
            except wikipedia.exceptions.DisambiguationError:
                self.speak("There are multiple results for this query. Please be more specific.")
            except wikipedia.exceptions.PageError:
                self.speak("I couldn't find any information on that topic.")
                
        elif 'open google' in query or 'search google' in query:
            self.speak("Opening Google.")
            webbrowser.open("https://www.google.com")
            
        elif 'exit' in query or 'quit' in query or 'stop' in query:
            self.speak("Goodbye! Have a great day.")
            sys.exit()
            
        else:
            self.speak("I am not sure how to help with that yet, but I am still learning.")

    def run(self):
        """Main loop to keep the assistant running."""
        self.greet_user()
        while True:
            query = self.listen()
            self.process_command(query)

if __name__ == "__main__":
    # Instantiate and run the assistant
    assistant = VoiceAssistant(name="Nova")
    assistant.run()
