# =========================
# OFFLINE JAVA VOICE LEARNING AGENT - FULLY FIXED VERSION
# =========================
import speech_recognition as sr
import pyttsx3
import time
import random
import re
import sys
import threading
from typing import List, Dict, Optional

# =========================
# JAVA KNOWLEDGE BASE
# =========================
class JavaKnowledgeBase:
    """Comprehensive knowledge base for Java programming"""
    
    def __init__(self):
        self.topics = self._initialize_topics()
        self.keywords_map = self._build_keywords_map()
        
    def _initialize_topics(self) -> Dict:
        """Initialize all Java topics with explanations"""
        return {
            "java": {
                "explanation": "Java is a popular programming language created by James Gosling at Sun Microsystems in 1995. Java is known for 'write once, run anywhere' because Java code can run on any device that has the Java Virtual Machine.",
                "difficulty": "beginner",
                "category": "core"
            },
            "variables": {
                "explanation": "Variables in Java are containers that store data values. Java is strongly typed, meaning every variable must have a declared type. For example, int age equals 25 stores an integer, or String name equals John stores text.",
                "difficulty": "beginner",
                "example": "int age = 25;\nString name = \"John\";"
            },
            "data types": {
                "explanation": "Java has two categories of data types. Primitive types include int for whole numbers, double for decimal numbers, boolean for true or false, and char for single characters. Reference types include Strings, arrays, and objects.",
                "difficulty": "beginner",
                "example": "int number = 10;\ndouble price = 19.99;\nboolean flag = true;"
            },
            "if statements": {
                "explanation": "If statements in Java allow your program to make decisions. The basic if statement executes a block of code only if a condition is true. You can add else to execute code when the condition is false.",
                "difficulty": "beginner",
                "example": "if (score >= 90) {\n    System.out.println(\"A grade\");\n} else {\n    System.out.println(\"Keep trying\");\n}"
            },
            "loops": {
                "explanation": "Loops in Java let you repeat code multiple times. The for loop is used when you know how many times to repeat. The while loop repeats as long as a condition is true.",
                "difficulty": "beginner",
                "example": "for (int i = 0; i < 10; i++) {\n    System.out.println(i);\n}"
            },
            "classes": {
                "explanation": "Classes in Java are blueprints for creating objects. A class defines the properties and behaviors that objects of that type will have. You use the class keyword to declare a class.",
                "difficulty": "intermediate",
                "example": "public class Car {\n    String color;\n    void drive() { }\n}"
            },
            "objects": {
                "explanation": "Objects in Java are instances of classes. When you create an object, you're creating a specific copy of a class with its own values for the properties. Use the new keyword to create an object.",
                "difficulty": "intermediate",
                "example": "Car myCar = new Car();\nmyCar.color = \"Red\";"
            },
            "inheritance": {
                "explanation": "Inheritance in Java allows a class to inherit properties and methods from another class. The child class extends the parent class. Use the extends keyword to implement inheritance.",
                "difficulty": "intermediate",
                "example": "public class Car extends Vehicle {\n    void honk() { }\n}"
            },
            "arrays": {
                "explanation": "Arrays in Java are containers that hold multiple values of the same type. You declare an array by specifying the type followed by square brackets. Array indices start at zero.",
                "difficulty": "intermediate",
                "example": "int[] numbers = new int[5];\nnumbers[0] = 10;"
            },
            "strings": {
                "explanation": "Strings in Java are objects that represent sequences of characters. Strings are immutable, meaning they cannot be changed after creation. The String class provides many useful methods.",
                "difficulty": "beginner",
                "example": "String message = \"Hello World\";\nint length = message.length();"
            }
        }
    
    def _build_keywords_map(self) -> Dict:
        """Build a mapping of keywords to topics"""
        return {
            "what is java": "java", "java basics": "java",
            "variable": "variables", "data type": "data types",
            "if statement": "if statements", "for loop": "loops",
            "while loop": "loops", "class": "classes", 
            "object": "objects", "inheritance": "inheritance",
            "array": "arrays", "string": "strings"
        }
    
    def find_topic(self, query: str) -> Optional[str]:
        """Find the best matching topic for a user query"""
        query_lower = query.lower()
        
        # Try exact topic match
        for topic in self.topics.keys():
            if topic in query_lower:
                return topic
        
        # Try keyword mapping
        for keyword, topic in self.keywords_map.items():
            if keyword in query_lower:
                return topic
        
        return None
    
    def get_topic_info(self, topic: str) -> Optional[Dict]:
        """Get information about a specific topic"""
        return self.topics.get(topic)
    
    def get_all_topics(self) -> List[str]:
        """Get list of all available topics"""
        return list(self.topics.keys())


# =========================
# VOICE LEARNING AGENT (FULLY FIXED)
# =========================
class OfflineJavaLearningAgent:
    def __init__(self):
        # Initialize knowledge base
        self.knowledge_base = JavaKnowledgeBase()
        
        # Initialize text-to-speech engine with better configuration
        print("Initializing speech engine...")
        try:
            self.tts_engine = pyttsx3.init()
            # Get available voices
            voices = self.tts_engine.getProperty('voices')
            if voices:
                self.tts_engine.setProperty('voice', voices[0].id)
            self.tts_engine.setProperty('rate', 160)  # Slightly faster
            self.tts_engine.setProperty('volume', 1.0)  # Max volume
            print("✅ Text-to-speech engine ready")
        except Exception as e:
            print(f"❌ TTS engine error: {e}")
            self.tts_engine = None
        
        # Initialize speech recognition
        print("Initializing microphone...")
        self.recognizer = sr.Recognizer()
        self.recognizer.pause_threshold = 0.8
        self.recognizer.dynamic_energy_threshold = True
        self.recognizer.energy_threshold = 4000  # Increased for better detection
        
        # Try to initialize microphone with better error handling
        self.microphone = None
        try:
            # List available microphones
            mic_list = sr.Microphone.list_microphone_names()
            if mic_list:
                print(f"Found {len(mic_list)} microphone(s)")
                # Use the default microphone
                self.microphone = sr.Microphone()
                print(f"✅ Using microphone: {mic_list[0] if mic_list else 'Default'}")
                
                # Adjust for ambient noise
                with self.microphone as source:
                    print("Adjusting for ambient noise...")
                    self.recognizer.adjust_for_ambient_noise(source, duration=1)
                    print("✅ Microphone ready")
            else:
                print("❌ No microphones found")
        except Exception as e:
            print(f"❌ Microphone initialization error: {e}")
            print("Please ensure PyAudio is properly installed")
            print("Try: pip install pipwin && pipwin install pyaudio")
        
        # User state
        self.current_user = None
        self.learning_history = []
        self.speech_lock = threading.Lock()  # Prevent speech conflicts
        
        # Audio phrases
        self.audio_farewells = [
            "Goodbye. Keep coding in Java!",
            "See you next time! Happy Java learning!",
            "Take care. Remember, practice makes perfect in Java!"
        ]
        
        self.audio_encouragements = [
            "Great question about Java!",
            "That's an excellent topic to learn!",
            "I'm happy to explain that Java concept!",
            "Let me teach you about that."
        ]
    
    def speak(self, text: str):
        """Speak text using pyttsx3 with thread safety"""
        print(f"🔊 Assistant: {text}")
        
        if self.tts_engine:
            try:
                with self.speech_lock:
                    # Stop any ongoing speech
                    self.tts_engine.stop()
                    # Say the new text
                    self.tts_engine.say(text)
                    self.tts_engine.runAndWait()
                    # Small delay to ensure completion
                    time.sleep(0.1)
            except Exception as e:
                print(f"❌ Speech error: {e}")
                print(f"   (Text would have been: {text})")
        else:
            print(f"   (Speech engine unavailable)")

    def listen(self, timeout=6) -> Optional[str]:
        """Listen for user input"""
        if not self.microphone:
            print("🎤 Microphone not available. Please type your response.")
            return self.listen_keyboard()
        
        print("\n🎤 Listening... (say something)")
        try:
            with self.microphone as source:
                # Adjust for ambient noise periodically
                self.recognizer.adjust_for_ambient_noise(source, duration=0.3)
                audio = self.recognizer.listen(source, timeout=timeout, phrase_time_limit=8)
            
            # Use Google's free speech recognition (requires internet)
            text = self.recognizer.recognize_google(audio)
            print(f"📝 You said: {text}")
            return text.lower()
            
        except sr.WaitTimeoutError:
            print("⏰ No speech detected")
            return None
        except sr.UnknownValueError:
            print("🤔 Could not understand")
            return None
        except sr.RequestError as e:
            print(f"⚠️ Speech recognition service error: {e}")
            print("   Switching to keyboard input...")
            return self.listen_keyboard()
        except Exception as e:
            print(f"⚠️ Listen error: {e}")
            return None
    
    def listen_keyboard(self) -> Optional[str]:
        """Fallback keyboard input"""
        print("📝 Please type your response: ", end="", flush=True)
        try:
            text = input().strip().lower()
            if text:
                print(f"📝 You typed: {text}")
                return text
            return None
        except:
            return None
    
    def present_explanation(self, info: Dict):
        """Present topic explanation"""
        explanation = info["explanation"]
        
        # Speak the entire explanation without splitting (causes issues)
        self.speak(explanation)
        time.sleep(0.5)
        
        # Present example if available
        if "example" in info:
            time.sleep(0.3)
            self.speak("Here's an example:")
            time.sleep(0.2)
            self.speak(info["example"])
    
    def explore_topic(self, topic: str):
        """Explore a topic with interactive learning"""
        info = self.knowledge_base.get_topic_info(topic)
        
        if not info:
            self.speak(f"I don't have information about {topic} in my Java knowledge base yet.")
            return
        
        # Store in history
        self.learning_history.append({
            "topic": topic,
            "difficulty": info.get("difficulty")
        })
        
        # Present the explanation
        self.present_explanation(info)
        
        # Ask follow-up question
        time.sleep(0.5)
        self.speak(f"{self.current_user}, would you like to learn about another Java topic?")
    
    def show_help(self):
        """Show help information"""
        help_text = "I can teach you Java programming. You can say: Tell me about variables, Explain classes, What are arrays, or Teach me inheritance. You can also say list topics to see all topics, or say exit to quit."
        self.speak(help_text)
    
    def run(self):
        """Main application loop"""
        print("\n" + "="*60)
        print("   JAVA VOICE LEARNING AGENT - OFFLINE MODE")
        print("="*60)
        
        total_topics = len(self.knowledge_base.get_all_topics())
        print(f"\n📚 Knowledge Base: {total_topics} Java topics")
        
        if self.tts_engine:
            print("✅ Voice output: Ready")
        else:
            print("⚠️ Voice output: Disabled (text only)")
        
        if self.microphone:
            print("✅ Voice input: Ready")
        else:
            print("⚠️ Voice input: Disabled (keyboard only)")
        
        print("\n💡 Say 'help' for commands, 'exit' to quit")
        print("="*60 + "\n")
        
        # Welcome message with flush to ensure output
        sys.stdout.flush()
        self.speak("Welcome to the Java Voice Learning Assistant!")
        time.sleep(0.5)
        self.speak("What is your name?")
        
        # Get user name
        attempts = 0
        while not self.current_user and attempts < 3:
            response = self.listen(timeout=5)
            if response:
                self.current_user = response.title()
                self.speak(f"Nice to meet you, {self.current_user}!")
                time.sleep(0.5)
                break
            else:
                attempts += 1
                if attempts < 3:
                    self.speak("Please tell me your name.")
                else:
                    self.current_user = "Learner"
                    self.speak("I'll call you Learner for now.")
        
        # Orientation
        time.sleep(0.5)
        self.speak(f"{self.current_user}, you can ask me to explain any Java concept.")
        time.sleep(0.3)
        self.speak("For example, say 'tell me about classes' or 'explain variables'.")
        time.sleep(0.5)
        self.speak("What would you like to learn first?")
        
        # Main loop
        running = True
        while running:
            command = self.listen(timeout=10)
            
            if not command:
                self.speak(f"{self.current_user}, what would you like to learn about Java?")
                continue
            
            # Exit commands
            if any(word in command for word in ["exit", "bye", "goodbye", "quit", "stop"]):
                self.speak(random.choice(self.audio_farewells))
                running = False
                break
            
            # Help command
            elif "help" in command:
                self.show_help()
            
            # List topics
            elif "list topics" in command or "what can you teach" in command or "available topics" in command:
                topics = self.knowledge_base.get_all_topics()
                if len(topics) <= 8:
                    topics_list = ", ".join(topics)
                    self.speak(f"I can teach you about: {topics_list}")
                else:
                    self.speak(f"I can teach you about {len(topics)} topics including: {', '.join(topics[:5])} and more")
            
            # Learning requests
            elif any(word in command for word in ["tell me about", "explain", "what is", "teach me", "learn about"]):
                # Extract topic
                topic = command
                for phrase in ["tell me about", "explain", "what is", "teach me", "learn about", "how do", "how does"]:
                    topic = topic.replace(phrase, "")
                topic = topic.strip().replace("?", "")
                
                if topic and len(topic) > 2:
                    matched_topic = self.knowledge_base.find_topic(topic)
                    if matched_topic:
                        self.speak(random.choice(self.audio_encouragements))
                        time.sleep(0.2)
                        self.explore_topic(matched_topic)
                    else:
                        self.speak(f"I don't have information about {topic} yet.")
                        time.sleep(0.3)
                        self.speak("Try asking about variables, classes, arrays, or loops.")
                else:
                    self.speak("What Java topic would you like to learn about?")
            
            # Simple topic query
            else:
                matched_topic = self.knowledge_base.find_topic(command)
                if matched_topic:
                    self.explore_topic(matched_topic)
                else:
                    self.speak("I'm a Java programming tutor. Ask me to explain Java concepts like classes, variables, or inheritance.")
        
        # Summary
        print("\n" + "="*60)
        print(f"📊 Session Summary for {self.current_user}")
        print(f"   Topics learned: {len(self.learning_history)}")
        if self.learning_history:
            topics_learned = [h['topic'] for h in self.learning_history]
            print(f"   Topics: {', '.join(topics_learned)}")
        print("   Thanks for learning Java!")
        print("="*60)


# =========================
# ENTRY POINT
# =========================
if __name__ == "__main__":
    print("\nStarting Java Voice Learning Agent...")
    print("Please wait while components initialize...\n")
    
    try:
        agent = OfflineJavaLearningAgent()
        agent.run()
    except KeyboardInterrupt:
        print("\n\n👋 Interrupted. Goodbye!")
    except Exception as e:
        print(f"\n❌ Fatal error: {e}")
        print("\nTroubleshooting tips:")
        print("1. Run: pip install pipwin && pipwin install pyaudio")
        print("2. Run: pip install speechrecognition pyttsx3")
        print("3. Make sure your microphone is connected")