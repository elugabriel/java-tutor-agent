# =========================
# OFFLINE JAVA VOICE LEARNING AGENT - FIXED VERSION
# =========================
import speech_recognition as sr
import time
import random
import subprocess
import platform
from typing import Dict, List, Optional


# =========================
# RELIABLE TTS ENGINE (FIXED)
# =========================
class ReliableTTS:
    """Cross-platform TTS that actually works"""

    def __init__(self):
        self.system = platform.system()
        self.tts_type = None
        self._init_tts()

    def _init_tts(self):
        """Initialize the best available TTS for this system"""

        # Windows: Try win32com first (most reliable on Windows)
        if self.system == "Windows":
            try:
                import win32com.client
                self.speaker = win32com.client.Dispatch("SAPI.SpVoice")
                self.tts_type = "win32com"
                print("✅ Using Windows SAPI TTS (win32com)")
                return
            except Exception:
                pass

        # Try pyttsx3 — but DON'T call runAndWait() here (causes engine corruption)
        try:
            import pyttsx3
            # Just verify it initializes without error
            engine = pyttsx3.init()
            engine.stop()
            self.tts_type = "pyttsx3"
            print("✅ Using pyttsx3 TTS")
            return
        except Exception:
            pass

        # macOS: Use say command
        if self.system == "Darwin":
            self.tts_type = "say"
            print("✅ Using macOS 'say' command")
            return

        # Linux: Use espeak or festival
        if self.system == "Linux":
            try:
                subprocess.run(['which', 'espeak'], capture_output=True, check=True)
                self.tts_type = "espeak"
                print("✅ Using eSpeak TTS")
                return
            except Exception:
                pass

            try:
                subprocess.run(['which', 'festival'], capture_output=True, check=True)
                self.tts_type = "festival"
                print("✅ Using Festival TTS")
                return
            except Exception:
                pass

        # Fallback: print only
        self.tts_type = "print"
        print("⚠️ No TTS engine found — will only display text")

    def speak(self, text: str):
        """Speak text using the chosen engine"""
        print(f"🔊 Assistant: {text}")

        try:
            if self.tts_type == "pyttsx3":
                # FIXED: Reinitialize engine on every call to avoid the
                # 'speech stops after first utterance' bug in pyttsx3
                import pyttsx3
                engine = pyttsx3.init()
                engine.setProperty('rate', 160)
                engine.setProperty('volume', 1.0)
                engine.say(text)
                engine.runAndWait()
                engine.stop()

            elif self.tts_type == "win32com":
                # win32com is synchronous and reliable — no reinit needed
                self.speaker.Speak(text)

            elif self.tts_type == "say":
                safe_text = text.replace('"', '\\"')
                subprocess.run(['say', safe_text], check=False)

            elif self.tts_type == "espeak":
                subprocess.run(['espeak', '-s', '140', text], check=False)

            elif self.tts_type == "festival":
                subprocess.run(
                    ['festival', '--tts'],
                    input=text,
                    text=True,
                    check=False
                )

            # Small pause so next speak() call doesn't overlap
            time.sleep(0.3)

        except Exception as e:
            print(f"   (Speech error: {e})")


# =========================
# JAVA KNOWLEDGE BASE
# =========================
class JavaKnowledgeBase:
    """Comprehensive knowledge base for Java programming"""

    def __init__(self):
        self.topics = self._initialize_topics()

    def _initialize_topics(self) -> Dict:
        return {
            "variables": {
                "explanation": (
                    "Variables in Java are containers that store data values. "
                    "Java is strongly typed, meaning every variable must have a declared type. "
                    "For example, int age equals 25 stores an integer, "
                    "or String name equals John stores text."
                ),
                "example": 'int age = 25;\nString name = "John";'
            },
            "data types": {
                "explanation": (
                    "Java has two categories of data types. "
                    "Primitive types include int for whole numbers, double for decimal numbers, "
                    "boolean for true or false, and char for single characters. "
                    "Reference types include Strings, arrays, and objects."
                ),
                "example": "int number = 10;\ndouble price = 19.99;\nboolean flag = true;"
            },
            "if statements": {
                "explanation": (
                    "If statements in Java allow your program to make decisions. "
                    "The basic if statement executes a block of code only if a condition is true. "
                    "You can add else to execute code when the condition is false."
                ),
                "example": (
                    'if (score >= 90) {\n'
                    '    System.out.println("A grade");\n'
                    '} else {\n'
                    '    System.out.println("Keep trying");\n'
                    '}'
                )
            },
            "loops": {
                "explanation": (
                    "Loops in Java let you repeat code multiple times. "
                    "The for loop is used when you know how many times to repeat. "
                    "The while loop repeats as long as a condition is true."
                ),
                "example": "for (int i = 0; i < 10; i++) {\n    System.out.println(i);\n}"
            },
            "classes": {
                "explanation": (
                    "Classes in Java are blueprints for creating objects. "
                    "A class defines the properties and behaviors that objects of that type will have."
                ),
                "example": "public class Car {\n    String color;\n    void drive() { }\n}"
            },
            "objects": {
                "explanation": (
                    "Objects in Java are instances of classes. "
                    "When you create an object, you are creating a specific copy of a class "
                    "with its own values."
                ),
                "example": 'Car myCar = new Car();\nmyCar.color = "Red";'
            },
            "inheritance": {
                "explanation": (
                    "Inheritance in Java allows a class to inherit properties and methods "
                    "from another class. The child class extends the parent class."
                ),
                "example": "public class Car extends Vehicle {\n    void honk() { }\n}"
            },
            "arrays": {
                "explanation": (
                    "Arrays in Java are containers that hold multiple values of the same type. "
                    "Array indices start at zero."
                ),
                "example": "int[] numbers = new int[5];\nnumbers[0] = 10;"
            },
            "strings": {
                "explanation": (
                    "Strings in Java are objects that represent sequences of characters. "
                    "Strings are immutable, meaning they cannot be changed after creation."
                ),
                "example": 'String message = "Hello World";\nint length = message.length();'
            },
            "methods": {
                "explanation": (
                    "Methods in Java are blocks of code that perform a specific task. "
                    "You define a method once and call it as many times as needed. "
                    "Methods can accept parameters and return values."
                ),
                "example": (
                    "public int add(int a, int b) {\n"
                    "    return a + b;\n"
                    "}\n"
                    "int result = add(3, 4); // result is 7"
                )
            },
            "interfaces": {
                "explanation": (
                    "An interface in Java is a contract that classes can implement. "
                    "It defines method signatures but not their bodies. "
                    "A class implements an interface and provides the actual method code."
                ),
                "example": (
                    "interface Drawable {\n"
                    "    void draw();\n"
                    "}\n"
                    "public class Circle implements Drawable {\n"
                    "    public void draw() { System.out.println(\"Drawing circle\"); }\n"
                    "}"
                )
            },
            "exceptions": {
                "explanation": (
                    "Exceptions in Java are errors that occur during program execution. "
                    "You handle them using try, catch, and finally blocks. "
                    "This prevents your program from crashing unexpectedly."
                ),
                "example": (
                    "try {\n"
                    "    int result = 10 / 0;\n"
                    "} catch (ArithmeticException e) {\n"
                    '    System.out.println("Cannot divide by zero");\n'
                    "} finally {\n"
                    '    System.out.println("Done");\n'
                    "}"
                )
            },
        }

    def find_topic(self, query: str) -> Optional[str]:
        """Find the best matching topic for a user query"""
        query_lower = query.lower()

        for topic in self.topics.keys():
            if topic in query_lower:
                return topic

        # Common variations / aliases
        topic_map = {
            "var": "variables", "variable": "variables",
            "datatype": "data types", "type": "data types",
            "if": "if statements", "condition": "if statements", "else": "if statements",
            "loop": "loops", "for loop": "loops", "while": "loops", "iterate": "loops",
            "class": "classes",
            "object": "objects", "instance": "objects",
            "inherit": "inheritance", "extend": "inheritance", "extends": "inheritance",
            "array": "arrays", "list": "arrays",
            "string": "strings", "str": "strings", "text": "strings",
            "method": "methods", "function": "methods",
            "interface": "interfaces",
            "exception": "exceptions", "error": "exceptions",
            "try": "exceptions", "catch": "exceptions",
        }

        for key, topic in topic_map.items():
            if key in query_lower:
                return topic

        return None

    def get_topic_info(self, topic: str) -> Optional[Dict]:
        return self.topics.get(topic)

    def get_all_topics(self) -> List[str]:
        return list(self.topics.keys())


# =========================
# VOICE LEARNING AGENT
# =========================
class OfflineJavaLearningAgent:
    def __init__(self):
        self.knowledge_base = JavaKnowledgeBase()
        self.tts = ReliableTTS()

        print("\nInitializing microphone...")
        self.recognizer = sr.Recognizer()
        self.microphone = None
        self.use_keyboard = False

        try:
            self.microphone = sr.Microphone()
            with self.microphone as source:
                print("Adjusting for ambient noise...")
                self.recognizer.adjust_for_ambient_noise(source, duration=1)
            print("✅ Microphone ready")
        except Exception as e:
            print(f"⚠️ Microphone not available: {e}")
            print("   Switching to keyboard input mode")
            self.microphone = None
            self.use_keyboard = True

        self.current_user = None
        self.learning_history: List[str] = []

        self.farewells = [
            "Goodbye! Keep coding in Java!",
            "See you next time! Happy Java learning!",
            "Great session! Keep practising Java!"
        ]
        self.encouragements = [
            "Great question!",
            "Excellent topic choice!",
            "Let me explain that.",
            "Good one!"
        ]

    def speak(self, text: str):
        self.tts.speak(text)

    def listen(self, timeout: int = 6) -> Optional[str]:
        """Listen for user input via mic or keyboard"""

        # Keyboard mode
        if self.use_keyboard or not self.microphone:
            print("\n📝 Your input: ", end="", flush=True)
            try:
                text = input().strip()
                if text:
                    print(f"📝 You typed: {text}")
                    return text.lower()
            except (EOFError, KeyboardInterrupt):
                pass
            return None

        # Microphone mode
        print("\n🎤 Listening...  (type 'keyboard' then Enter to switch to keyboard mode)")
        try:
            with self.microphone as source:
                audio = self.recognizer.listen(
                    source, timeout=timeout, phrase_time_limit=8
                )

            text = self.recognizer.recognize_google(audio)
            print(f"📝 You said: {text}")

            if text.lower() == "keyboard":
                print("📝 Switching to keyboard input mode")
                self.use_keyboard = True
                return self.listen()

            return text.lower()

        except sr.WaitTimeoutError:
            print("⏰ No speech detected — try again or type your question")
            return None
        except sr.UnknownValueError:
            print("🤔 Could not understand — please speak clearly or type")
            return None
        except Exception as e:
            print(f"⚠️ Mic error: {e}")
            return None

    def explore_topic(self, topic: str):
        """Explain a topic and show its example"""
        info = self.knowledge_base.get_topic_info(topic)

        if not info:
            self.speak(f"Sorry, I don't have information about {topic} yet.")
            return

        if topic not in self.learning_history:
            self.learning_history.append(topic)

        self.speak(info["explanation"])
        time.sleep(0.4)

        if "example" in info:
            self.speak("Here is a code example:")
            print(f"\n📄 Example:\n{'-'*40}")
            print(info["example"])
            print('-'*40)
            time.sleep(0.3)

        time.sleep(0.3)
        self.speak(f"What else would you like to learn about Java, {self.current_user}?")

    def show_help(self):
        topics = ", ".join(self.knowledge_base.get_all_topics())
        self.speak(
            f"You can ask me about: {topics}. "
            "Say 'list topics' to see them all, or 'exit' to quit."
        )

    def get_name(self):
        """Greet and get the user's name"""
        self.speak("Welcome to the Java Learning Assistant!")
        time.sleep(0.4)
        self.speak("What is your name?")

        for attempt in range(3):
            response = self.listen(timeout=6)
            if response and len(response.strip()) > 1:
                # Strip common noise words
                name = response.strip().title()
                for noise in ["My Name Is ", "I Am ", "I'M ", "It'S ", "Call Me "]:
                    name = name.replace(noise, "")
                self.current_user = name.strip()
                self.speak(f"Nice to meet you, {self.current_user}!")
                return
            if attempt < 2:
                self.speak("Please tell me your name.")

        self.current_user = "Learner"
        self.speak("I'll call you Learner. Let's get started!")

    def print_summary(self):
        print("\n" + "=" * 60)
        print(f"📊 Session Summary for {self.current_user}")
        print(f"   Topics covered : {len(self.learning_history)}")
        if self.learning_history:
            print(f"   Topics         : {', '.join(self.learning_history)}")
        print("   Thanks for learning Java! 🚀")
        print("=" * 60)

    def run(self):
        """Main application loop"""
        print("\n" + "=" * 60)
        print("   JAVA VOICE LEARNING ASSISTANT")
        print("=" * 60)
        print(f"\n📚 Topics available: {', '.join(self.knowledge_base.get_all_topics())}")
        print("💡 Commands: 'help', 'list topics', 'exit'")
        print("=" * 60 + "\n")

        # Greet and get name
        self.get_name()
        time.sleep(0.4)

        self.speak(
            f"Hi {self.current_user}! I can teach you Java programming. "
            "Try asking: explain variables, what are loops, or tell me about classes."
        )
        time.sleep(0.3)
        self.speak("What would you like to learn?")

        # Main loop
        while True:
            command = self.listen(timeout=10)

            if not command:
                self.speak("I'm still here! Ask me anything about Java.")
                continue

            # Exit
            if any(word in command for word in ["exit", "quit", "bye", "goodbye", "stop"]):
                self.speak(random.choice(self.farewells))
                break

            # Help
            if any(word in command for word in ["help", "what can you do", "commands"]):
                self.show_help()
                continue

            # List topics
            if "list" in command or "topics" in command or "what topics" in command:
                topics = ", ".join(self.knowledge_base.get_all_topics())
                self.speak(f"I can teach you about: {topics}")
                continue

            # Topic lookup
            topic = self.knowledge_base.find_topic(command)
            if topic:
                self.speak(random.choice(self.encouragements))
                time.sleep(0.2)
                self.explore_topic(topic)
            else:
                self.speak(
                    "I'm a Java tutor. Ask me about variables, loops, classes, "
                    "strings, exceptions, or other Java concepts. "
                    "Say 'help' for the full list."
                )

        self.print_summary()


# =========================
# ENTRY POINT
# =========================
if __name__ == "__main__":
    print("\nStarting Java Voice Learning Agent...")

    if platform.system() == "Windows":
        try:
            import win32com.client  # noqa: F401
        except ImportError:
            print("\n💡 Tip: For the best TTS experience on Windows, run:")
            print("      pip install pywin32")

    try:
        agent = OfflineJavaLearningAgent()
        agent.run()
    except KeyboardInterrupt:
        print("\n\n👋 Goodbye!")
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}")
        raise