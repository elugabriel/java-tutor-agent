# =========================
# JAVA VOICE LEARNING AGENT - COMPLETE ENHANCED VERSION
# =========================
import speech_recognition as sr
import pyttsx3
import time
import random
import threading
import queue
import re
from typing import List, Dict, Optional
import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox, font
from datetime import datetime
import subprocess
import sys
import platform

# =========================
# ENHANCED JAVA KNOWLEDGE BASE WITH DETAILED EXPLANATIONS
# =========================
class JavaKnowledgeBase:
    """Comprehensive knowledge base for Java programming with detailed explanations"""
    
    def __init__(self):
        self.topics = self._initialize_topics()
        self.keywords_map = self._build_keywords_map()
        
    def _initialize_topics(self) -> Dict:
        """Initialize all Java topics with detailed explanations and examples"""
        return {
            "java": {
                "explanation": """Java is a powerful, object-oriented programming language created by James Gosling at Sun Microsystems in 1995. 

Key Features of Java:
• Platform Independent: Java code runs on any device with Java Virtual Machine (JVM) - "Write Once, Run Anywhere"
• Object-Oriented: Everything in Java is organized around objects and classes
• Robust: Strong memory management and error handling
• Secure: No explicit pointers and runs in a secure sandbox
• Multithreaded: Can handle multiple tasks simultaneously

Why Learn Java?
• Used by over 3 billion devices worldwide
• Primary language for Android app development
• Widely used in enterprise applications, web servers, and financial systems
• Excellent job opportunities and community support

Java programs are compiled to bytecode, which runs on the JVM, making Java applications cross-platform compatible.""",
                "difficulty": "beginner",
                "category": "core",
                "icon": "☕",
                "example": """// Your first Java program
public class HelloWorld {
    public static void main(String[] args) {
        System.out.println("Hello, World!");
    }
}

// To run this program:
// 1. Save as HelloWorld.java
// 2. Compile: javac HelloWorld.java
// 3. Run: java HelloWorld"""
            },
            "variables": {
                "explanation": """Variables in Java are containers that store data values in computer memory. Each variable has a specific type that determines what kind of data it can hold.

Types of Variables in Java:

1. Local Variables: Declared inside methods, used temporarily
2. Instance Variables: Declared inside a class but outside methods
3. Static Variables: Shared across all objects of a class

Rules for Variable Names:
• Must start with a letter, underscore (_), or dollar sign ($)
• Cannot start with a number
• Cannot use Java keywords (like int, class, public)
• Case-sensitive (age and Age are different)
• Should follow camelCase convention (myFirstVariable)

When you create a variable, you need to:
1. Declare it (specify the type and name)
2. Initialize it (assign a value)

Java is strongly typed, meaning once you declare a variable with a type, you cannot change its type later.""",
                "difficulty": "beginner",
                "example": """// Variable Declaration and Initialization Examples

// 1. Declaring and initializing different types of variables
int age = 25;                    // Integer variable
double salary = 50000.50;        // Decimal number
String name = "John Smith";      // Text string
boolean isActive = true;         // Boolean (true/false)
char grade = 'A';                // Single character

// 2. Multiple variable declarations
int x = 10, y = 20, z = 30;

// 3. Declaring without initializing (default values apply for class variables)
int count;  // Will need to be initialized before use

// 4. Constants (value cannot change)
final double PI = 3.14159;

// 5. Using variables in operations
int sum = x + y;
String greeting = "Hello, " + name;

// Display variable values
System.out.println("Age: " + age);
System.out.println("Salary: $" + salary);
System.out.println(greeting);""",
                "code_explanation": "This example shows how to create and use different types of variables. Notice that we declare the type first (int, double, String), then the name, then assign a value with =. The final keyword makes a variable constant. You can also combine variables using + operator."
            },
            "data types": {
                "explanation": """Java has two main categories of data types: Primitive and Reference.

PRIMITIVE DATA TYPES (8 types):

Integer Types:
• byte: 8-bit integer (-128 to 127) - saves memory
• short: 16-bit integer (-32,768 to 32,767)
• int: 32-bit integer (-2^31 to 2^31-1) - most common
• long: 64-bit integer (use L suffix)

Floating-Point Types:
• float: 32-bit decimal (use f suffix)
• double: 64-bit decimal - default for decimals

Other Primitives:
• char: 16-bit Unicode character (use single quotes)
• boolean: true or false

REFERENCE DATA TYPES:
• Strings: Sequences of characters
• Arrays: Collections of similar type
• Classes and Objects: User-defined types

Size Comparison (in memory):
byte < short < int < long < float < double

When to Use Which:
• Use int for most whole numbers
• Use double for most decimal numbers
• Use String for text
• Use boolean for true/false conditions
• Use char for single characters
• Use smaller types (byte/short) for memory optimization in large arrays""",
                "difficulty": "beginner",
                "example": """// Primitive Data Types Examples

// Integer types
byte smallNumber = 100;           // -128 to 127
short mediumNumber = 30000;       // -32,768 to 32,767
int standardNumber = 1000000;     // Most common choice
long largeNumber = 10000000000L;  // Note the 'L' suffix

// Floating-point types
float price = 19.99f;             // Note the 'f' suffix
double preciseValue = 99.999999;  // More precision, default choice

// Character and Boolean
char letter = 'A';                // Single quotes for char
char unicodeChar = '\\u00A9';      // Unicode for copyright symbol
boolean isJavaFun = true;         // true or false only

// Reference Types
String text = "Hello Java!";      // String is a class
int[] numbers = {1, 2, 3, 4, 5};  // Array of integers

// Type Conversion Examples
int intValue = 100;
double doubleValue = intValue;     // Automatic (widening conversion)
int backToInt = (int) doubleValue; // Manual casting required (narrowing)

// Check size and range
System.out.println("int size: " + Integer.BYTES + " bytes");
System.out.println("int range: " + Integer.MIN_VALUE + " to " + Integer.MAX_VALUE);""",
                "code_explanation": "This example demonstrates all 8 primitive types and reference types. Notice the suffixes: L for long, f for float. Use single quotes for char, double quotes for String. Java can automatically convert smaller types to larger ones (widening), but you need to cast when going from larger to smaller (narrowing)."
            },
            "if statements": {
                "explanation": """If statements allow your program to make decisions and execute different code based on conditions. This is called conditional branching.

Types of Conditional Statements:

1. Simple if: Executes code if condition is true
2. if-else: Executes one block if true, another if false
3. if-else if-else: Checks multiple conditions
4. Nested if: If statements inside other if statements

Comparison Operators:
• == : equal to
• != : not equal to
• >  : greater than
• <  : less than
• >= : greater than or equal to
• <= : less than or equal to

Logical Operators:
• && : AND (both conditions must be true)
• || : OR (at least one condition must be true)
• !  : NOT (reverses the condition)

The condition must evaluate to a boolean (true/false). Use curly braces {} even for single statements (best practice).""",
                "difficulty": "beginner",
                "example": """// If Statement Examples

int score = 85;
int age = 20;
boolean hasLicense = true;

// 1. Simple if statement
if (score >= 60) {
    System.out.println("You passed the test!");
}

// 2. if-else statement
if (score >= 90) {
    System.out.println("Grade: A - Excellent!");
} else {
    System.out.println("Grade: B or lower - Keep studying!");
}

// 3. if-else if ladder (multiple conditions)
if (score >= 90) {
    System.out.println("Grade: A");
} else if (score >= 80) {
    System.out.println("Grade: B");
} else if (score >= 70) {
    System.out.println("Grade: C");
} else if (score >= 60) {
    System.out.println("Grade: D");
} else {
    System.out.println("Grade: F - Need improvement");
}

// 4. Using logical operators
if (age >= 18 && hasLicense) {
    System.out.println("You can drive a car");
}

if (age >= 65 || age <= 12) {
    System.out.println("You get a discount!");
}

// 5. Nested if statements
if (score >= 60) {
    System.out.println("You passed!");
    if (score >= 90) {
        System.out.println("You got an A! Excellent work!");
    }
} else {
    System.out.println("You failed. Study harder next time.");
}

// 6. Ternary operator (shortcut for if-else)
String result = (score >= 60) ? "Pass" : "Fail";
System.out.println("Result: " + result);""",
                "code_explanation": "This example shows different ways to use if statements. The condition in parentheses must evaluate to true or false. Use else if to check multiple conditions. Logical operators (&&, ||) combine conditions. The ternary operator provides a compact way to write simple if-else statements."
            },
            "loops": {
                "explanation": """Loops allow you to execute a block of code repeatedly. Java has three main types of loops.

1. FOR LOOP: Use when you know exactly how many times to repeat
   Syntax: for(initialization; condition; update) { code }

2. WHILE LOOP: Use when you don't know the number of iterations
   Syntax: while(condition) { code }

3. DO-WHILE LOOP: Executes at least once even if condition is false
   Syntax: do { code } while(condition);

Loop Control Statements:
• break: Immediately exits the loop
• continue: Skips the rest of the current iteration

Common Loop Patterns:
• Counting loops: for(int i = 0; i < n; i++)
• Infinite loops: while(true) { ... break; }
• Iterator loops: for(String item : collection)

Be careful to avoid infinite loops by ensuring the condition eventually becomes false.""",
                "difficulty": "beginner",
                "example": """// Loop Examples in Java

// 1. For loop - counting from 0 to 4
System.out.println("For loop example:");
for (int i = 0; i < 5; i++) {
    System.out.println("Count: " + i);
}

// 2. For loop - counting backwards
System.out.println("\\nCounting backwards:");
for (int i = 5; i > 0; i--) {
    System.out.println("Countdown: " + i);
}

// 3. While loop - repeat until condition changes
System.out.println("\\nWhile loop example:");
int counter = 0;
while (counter < 5) {
    System.out.println("While count: " + counter);
    counter++;  // Don't forget to update or you'll get infinite loop!
}

// 4. Do-while loop - executes at least once
System.out.println("\\nDo-while loop example:");
int number = 0;
do {
    System.out.println("Number is: " + number);
    number++;
} while (number < 3);

// 5. Break statement - exit loop early
System.out.println("\\nBreak example:");
for (int i = 0; i < 10; i++) {
    if (i == 5) {
        System.out.println("Breaking at " + i);
        break;  // Exits the loop
    }
    System.out.println("i = " + i);
}

// 6. Continue statement - skip iteration
System.out.println("\\nContinue example:");
for (int i = 0; i < 5; i++) {
    if (i == 2) {
        System.out.println("Skipping " + i);
        continue;  // Skips rest of this iteration
    }
    System.out.println("Processing " + i);
}

// 7. Nested loops (loop inside loop)
System.out.println("\\nNested loops (multiplication table):");
for (int i = 1; i <= 3; i++) {
    for (int j = 1; j <= 3; j++) {
        System.out.print(i * j + " ");
    }
    System.out.println();  // New line
}

// 8. Enhanced for loop (for arrays/collections)
int[] numbers = {10, 20, 30, 40, 50};
System.out.println("\\nEnhanced for loop:");
for (int num : numbers) {
    System.out.println("Value: " + num);
}

// 9. Sum using loop
int sum = 0;
for (int i = 1; i <= 10; i++) {
    sum += i;  // Same as: sum = sum + i
}
System.out.println("\\nSum of 1 to 10: " + sum);""",
                "code_explanation": "This comprehensive example shows all loop types. The for loop is great for counting. The while loop checks condition first. The do-while runs at least once. Break exits completely, continue skips to next iteration. Nested loops create patterns. The enhanced for loop (for-each) is perfect for arrays."
            },
            "classes": {
                "explanation": """A class is a blueprint or template for creating objects. It defines the properties (attributes) and behaviors (methods) that objects of that type will have.

Components of a Class:

1. Class Declaration: uses 'class' keyword
2. Fields (Attributes): variables that hold the object's state
3. Constructors: special methods that initialize new objects
4. Methods: define what the object can do
5. Access Modifiers: public, private, protected control visibility

Access Modifiers Explained:
• public: accessible from anywhere
• private: accessible only within the same class
• protected: accessible within package and subclasses
• (default): accessible within same package only

Best Practices:
• Use meaningful class names (PascalCase)
• Keep fields private (encapsulation)
• Provide public getter/setter methods
• A class should have a single responsibility
• Use constructors to initialize objects

The 'this' keyword refers to the current object instance.""",
                "difficulty": "intermediate",
                "example": """// Complete Class Example

// Define a class named Student
public class Student {
    // Fields (attributes) - private for encapsulation
    private String name;
    private int age;
    private String studentId;
    private double gpa;
    
    // Constructor 1: Parameterized constructor
    public Student(String name, int age, String studentId) {
        this.name = name;        // 'this' refers to current object
        this.age = age;
        this.studentId = studentId;
        this.gpa = 0.0;
        System.out.println("Student created: " + name);
    }
    
    // Constructor 2: Overloaded constructor
    public Student(String name) {
        this(name, 0, "Unknown");  // Calls the first constructor
    }
    
    // Getter methods (accessors)
    public String getName() {
        return name;
    }
    
    public int getAge() {
        return age;
    }
    
    public double getGpa() {
        return gpa;
    }
    
    // Setter methods (mutators)
    public void setGpa(double gpa) {
        if (gpa >= 0.0 && gpa <= 4.0) {
            this.gpa = gpa;
        } else {
            System.out.println("Invalid GPA!");
        }
    }
    
    // Method to display student info
    public void displayInfo() {
        System.out.println("Student Information:");
        System.out.println("Name: " + name);
        System.out.println("Age: " + age);
        System.out.println("ID: " + studentId);
        System.out.println("GPA: " + gpa);
    }
    
    // Method with return value
    public boolean isHonorStudent() {
        return gpa >= 3.5;
    }
    
    // Main method to test the class
    public static void main(String[] args) {
        // Create objects (instances) of Student class
        Student student1 = new Student("Alice Johnson", 20, "S001");
        Student student2 = new Student("Bob Smith");
        
        // Use object methods
        student1.setGpa(3.8);
        student1.displayInfo();
        
        System.out.println("\\n" + student1.getName() + " is honor student: " + student1.isHonorStudent());
        
        student2.setGpa(2.5);
        student2.displayInfo();
    }
}

// Example of using the class from another class
public class SchoolSystem {
    public static void main(String[] args) {
        Student student = new Student("Charlie", 19, "S003");
        student.setGpa(3.9);
        System.out.println(student.getName() + " has GPA: " + student.getGpa());
    }
}""",
                "code_explanation": "This example shows a complete Student class. Notice the private fields (encapsulation), public constructors for creating objects, getter/setter methods for controlled access, and methods that define behavior. The 'this' keyword distinguishes between class fields and parameters. Objects are created using the 'new' keyword followed by a constructor call."
            }
        }
    
    def _build_keywords_map(self) -> Dict:
        """Build a mapping of keywords to topics"""
        return {
            "what is java": "java", "java basics": "java", "introduction to java": "java",
            "variable": "variables", "data type": "data types", "primitive": "data types",
            "if statement": "if statements", "conditional": "if statements", "decision making": "if statements",
            "for loop": "loops", "while loop": "loops", "do while": "loops", "loop": "loops", "iteration": "loops",
            "class": "classes", "object oriented": "classes", "blueprint": "classes",
            "object": "objects", "inheritance": "inheritance", "array": "arrays", 
            "string": "strings", "method": "methods", "function": "methods", 
            "constructor": "constructors", "encapsulation": "classes"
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
# MICROPHONE TEST AND SETUP UTILITY
# =========================
class MicrophoneSetup:
    """Utility class to test and setup microphone"""
    
    @staticmethod
    def test_microphone():
        """Test if microphone is working and return available devices"""
        try:
            import pyaudio
            p = pyaudio.PyAudio()
            
            devices = []
            for i in range(p.get_device_count()):
                device_info = p.get_device_info_by_index(i)
                if device_info['maxInputChannels'] > 0:
                    devices.append({
                        'index': i,
                        'name': device_info['name'],
                        'channels': device_info['maxInputChannels']
                    })
            
            p.terminate()
            return devices
        except Exception as e:
            return []
    
    @staticmethod
    def install_pyaudio():
        """Provide instructions for installing PyAudio"""
        system = platform.system()
        
        if system == "Windows":
            instructions = """To install microphone support on Windows:
1. Open Command Prompt as Administrator
2. Run: pip install pipwin
3. Run: pipwin install pyaudio
4. Restart this application"""
        elif system == "Darwin":  # macOS
            instructions = """To install microphone support on macOS:
1. Open Terminal
2. Run: brew install portaudio
3. Run: pip install pyaudio
4. Restart this application"""
        else:  # Linux
            instructions = """To install microphone support on Linux:
1. Open Terminal
2. Run: sudo apt-get install portaudio19-dev python3-pyaudio
3. Run: pip install pyaudio
4. Restart this application"""
        
        return instructions


# =========================
# ENHANCED GUI CLASS WITH FIXED MICROPHONE
# =========================
class EnhancedJavaLearningGUI:
    def __init__(self):
        # Initialize knowledge base
        self.knowledge_base = JavaKnowledgeBase()
        
        # Initialize text-to-speech engine
        self.tts_engine = None
        self.init_tts()
        
        # Initialize speech recognition with better setup
        self.recognizer = sr.Recognizer()
        self.microphone = None
        self.microphone_available = False
        self.init_microphone_with_test()
        
        # User state
        self.current_user = None
        self.learning_history = []
        self.listening = False
        
        # Create main window
        self.root = tk.Tk()
        self.root.title("Java Voice Learning Assistant - Premium Edition")
        self.root.geometry("1100x800")
        self.root.configure(bg='#1a1a2e')
        
        # Center the window
        self.center_window()
        
        # Create custom fonts
        self.setup_fonts()
        
        # Create GUI
        self.setup_gui()
        
        # Audio phrases
        self.audio_farewells = [
            "Goodbye! Keep coding in Java! Remember, practice makes perfect!",
            "See you next time! Happy Java learning! Don't forget to practice daily!",
            "Take care! Keep exploring Java - it's an amazing language!"
        ]
        
        self.audio_encouragements = [
            "Excellent question about Java! Let me explain in detail.",
            "That's a fantastic topic to learn! Here's a comprehensive explanation.",
            "I love teaching this Java concept! Let me break it down for you.",
            "Great choice! Here's everything you need to know about this topic."
        ]
        
        # Start welcome sequence
        self.root.after(500, self.welcome_sequence)
    
    def center_window(self):
        """Center the window on screen"""
        self.root.update_idletasks()
        width = 1100
        height = 800
        x = (self.root.winfo_screenwidth() // 2) - (width // 2)
        y = (self.root.winfo_screenheight() // 2) - (height // 2)
        self.root.geometry(f'{width}x{height}+{x}+{y}')
    
    def setup_fonts(self):
        """Setup custom fonts"""
        self.title_font = tk.font.Font(family="Segoe UI", size=20, weight="bold")
        self.header_font = tk.font.Font(family="Segoe UI", size=12, weight="bold")
        self.normal_font = tk.font.Font(family="Segoe UI", size=10)
        self.code_font = tk.font.Font(family="Consolas", size=10)
    
    def _tts_worker(self):
        """Single background thread that owns the pyttsx3 engine exclusively.
        
        All speech requests arrive via self._tts_queue.  Processing them here
        one at a time means runAndWait() is never called concurrently, which
        eliminates the 'run loop already started' RuntimeError.
        """
        while True:
            text = self._tts_queue.get()
            if text is None:          # None is the shutdown sentinel
                break
            try:
                self.tts_engine.say(text)
                self.tts_engine.runAndWait()
            except Exception as e:
                print(f"TTS worker error: {e}")
            finally:
                self._tts_queue.task_done()

    def init_tts(self):
        """Initialize text-to-speech with a dedicated worker thread and queue.
        
        pyttsx3's runAndWait() is NOT thread-safe — calling it from multiple
        threads on the same engine raises 'run loop already started'.  The fix
        is to own the engine exclusively in one background thread and feed all
        speech requests through a queue.
        """
        self._tts_queue = queue.Queue()
        self._tts_thread = None

        try:
            # Build and configure the engine ONCE, on the main thread.
            self.tts_engine = pyttsx3.init()
            voices = self.tts_engine.getProperty('voices')
            if voices:
                for voice in voices:
                    if 'female' in voice.name.lower() or 'zira' in voice.name.lower() or 'samantha' in voice.name.lower():
                        self.tts_engine.setProperty('voice', voice.id)
                        break
                else:
                    self.tts_engine.setProperty('voice', voices[0].id)
            self.tts_engine.setProperty('rate', 160)
            self.tts_engine.setProperty('volume', 1.0)

            # Start the single, long-lived TTS worker thread.
            self._tts_thread = threading.Thread(
                target=self._tts_worker, daemon=True, name="tts-worker"
            )
            self._tts_thread.start()
            print("✅ Text-to-speech ready")
        except Exception as e:
            print(f"⚠️ TTS not available: {e}")
            self.tts_engine = None
    
    def init_microphone_with_test(self):
        """Initialize microphone with thorough testing"""
        try:
            # First, test if PyAudio is installed
            try:
                import pyaudio
                print("✅ PyAudio is installed")
            except ImportError:
                print("⚠️ PyAudio not installed")
                instructions = MicrophoneSetup.install_pyaudio()
                self.show_microphone_instructions(instructions)
                self.microphone_available = False
                return
            
            # Test available microphones
            devices = MicrophoneSetup.test_microphone()
            
            if devices:
                print(f"✅ Found {len(devices)} microphone(s):")
                for device in devices:
                    print(f"   - {device['name']}")
                
                # Try to initialize microphone with better settings
                self.recognizer.energy_threshold = 3000
                self.recognizer.dynamic_energy_threshold = True
                self.recognizer.pause_threshold = 0.8
                
                # Try to use the first available microphone
                try:
                    self.microphone = sr.Microphone(device_index=devices[0]['index'])
                    with self.microphone as source:
                        print("Adjusting for ambient noise...")
                        self.recognizer.adjust_for_ambient_noise(source, duration=1)
                    self.microphone_available = True
                    print("✅ Microphone is ready and working!")
                except Exception as e:
                    print(f"⚠️ Could not access microphone: {e}")
                    self.microphone_available = False
            else:
                print("❌ No microphones found")
                self.microphone_available = False
                
        except Exception as e:
            print(f"⚠️ Microphone initialization failed: {e}")
            self.microphone_available = False
        
        # Show status in GUI if already created
        if hasattr(self, 'mic_status_label'):
            self.update_microphone_status()
    
    def show_microphone_instructions(self, instructions):
        """Show microphone installation instructions"""
        if hasattr(self, 'root'):
            response = messagebox.askyesno(
                "Microphone Support Not Available",
                f"Voice input requires additional setup.\n\n{instructions}\n\nWould you like to continue with text-only mode?"
            )
            if not response:
                self.root.quit()
    
    def update_microphone_status(self):
        """Update microphone status in GUI"""
        if hasattr(self, 'mic_status_label'):
            if self.microphone_available:
                self.mic_status_label.config(text="🎤 Microphone: Available", fg="#4CAF50")
                self.voice_btn.config(state=tk.NORMAL)
            else:
                self.mic_status_label.config(text="🎤 Microphone: Not Available (Text Only)", fg="#f44336")
                self.voice_btn.config(state=tk.DISABLED, text="🎤 Voice Unavailable")
    
    def setup_gui(self):
        """Setup the enhanced GUI components"""
        # Create main container
        self.main_container = tk.Frame(self.root, bg='#1a1a2e')
        self.main_container.pack(fill=tk.BOTH, expand=True)
        
        # Header with gradient-like effect
        self.header_frame = tk.Frame(self.main_container, bg='#16213e', height=120)
        self.header_frame.pack(fill=tk.X, padx=0, pady=0)
        self.header_frame.pack_propagate(False)
        
        # Header content
        header_content = tk.Frame(self.header_frame, bg='#16213e')
        header_content.pack(fill=tk.BOTH, expand=True, padx=20, pady=15)
        
        # Title and icon
        title_label = tk.Label(header_content, text="☕ Java Voice Learning Assistant", 
                               font=self.title_font, bg='#16213e', fg='#e94560')
        title_label.pack(side=tk.LEFT)
        
        # User info frame
        user_info_frame = tk.Frame(header_content, bg='#16213e')
        user_info_frame.pack(side=tk.RIGHT)
        
        self.user_label = tk.Label(user_info_frame, text="👤 Not logged in", 
                                   font=self.header_font, bg='#16213e', fg='#ffffff')
        self.user_label.pack()
        
        self.status_label = tk.Label(user_info_frame, text="● Ready", 
                                     font=self.normal_font, bg='#16213e', fg='#4CAF50')
        self.status_label.pack()
        
        self.mic_status_label = tk.Label(user_info_frame, text="", 
                                        font=self.normal_font, bg='#16213e')
        self.mic_status_label.pack()
        
        # Chat area with modern styling
        chat_frame = tk.Frame(self.main_container, bg='#1a1a2e')
        chat_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)
        
        # Chat label with controls
        chat_header = tk.Frame(chat_frame, bg='#1a1a2e')
        chat_header.pack(fill=tk.X, pady=(0, 5))
        
        chat_label = tk.Label(chat_header, text="💬 Learning Conversation", font=self.header_font,
                             bg='#1a1a2e', fg='#ffffff')
        chat_label.pack(side=tk.LEFT)
        
        # Chat display with custom styling
        self.chat_display = scrolledtext.ScrolledText(
            chat_frame, 
            height=18,
            bg='#0f3460',
            fg='#ffffff',
            font=self.normal_font,
            wrap=tk.WORD,
            relief=tk.FLAT,
            borderwidth=0,
            padx=10,
            pady=10
        )
        self.chat_display.pack(fill=tk.BOTH, expand=True)
        
        # Configure text tags
        self.chat_display.tag_config('user', foreground='#4CAF50', font=self.header_font)
        self.chat_display.tag_config('assistant', foreground='#e94560', font=self.header_font)
        self.chat_display.tag_config('system', foreground='#FFC107', font=('Segoe UI', 9, 'italic'))
        self.chat_display.tag_config('code', foreground='#00bcd4', font=self.code_font, background='#1a1a2e', spacing1=5, spacing2=5)
        self.chat_display.tag_config('code_explanation', foreground='#FF9800', font=('Segoe UI', 9, 'italic'))
        self.chat_display.tag_config('timestamp', foreground='#888888', font=('Segoe UI', 8))
        
        # Input area
        input_frame = tk.Frame(self.main_container, bg='#1a1a2e')
        input_frame.pack(fill=tk.X, padx=20, pady=10)
        
        # Input label
        input_label = tk.Label(input_frame, text="✏️ Your Question", font=self.header_font,
                              bg='#1a1a2e', fg='#ffffff')
        input_label.pack(anchor=tk.W, pady=(0, 5))
        
        # Text input with modern styling
        input_container = tk.Frame(input_frame, bg='#0f3460', relief=tk.FLAT, borderwidth=2)
        input_container.pack(fill=tk.X)
        
        self.text_input = tk.Text(input_container, height=3, bg='#0f3460', fg='#ffffff',
                                   font=self.normal_font, insertbackground='white',
                                   relief=tk.FLAT, borderwidth=0, padx=10, pady=10)
        self.text_input.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        
        # Bind Enter key
        self.text_input.bind('<Return>', self.send_text_message)
        self.text_input.bind('<Shift-Return>', lambda e: None)
        
        # Button frame
        button_frame = tk.Frame(self.main_container, bg='#1a1a2e')
        button_frame.pack(fill=tk.X, padx=20, pady=(0, 20))
        
        # Create modern buttons
        button_style = {
            'font': self.header_font,
            'borderwidth': 0,
            'relief': tk.FLAT,
            'cursor': 'hand2',
            'padx': 15,
            'pady': 8
        }
        
        # Voice button
        self.voice_btn = tk.Button(button_frame, text="🎤 Voice Input", 
                                   command=self.start_voice_input,
                                   bg='#e94560', fg='white', **button_style)
        self.voice_btn.pack(side=tk.LEFT, padx=(0, 10))
        
        # Send button
        send_btn = tk.Button(button_frame, text="✉️ Send Message", 
                            command=self.send_text_message,
                            bg='#4CAF50', fg='white', **button_style)
        send_btn.pack(side=tk.LEFT, padx=(0, 10))
        
        # Topics button
        topics_btn = tk.Button(button_frame, text="📚 List Topics", 
                              command=self.list_topics,
                              bg='#2196F3', fg='white', **button_style)
        topics_btn.pack(side=tk.LEFT, padx=(0, 10))
        
        # Help button
        help_btn = tk.Button(button_frame, text="❓ Help", 
                            command=self.show_help,
                            bg='#FF9800', fg='white', **button_style)
        help_btn.pack(side=tk.LEFT, padx=(0, 10))
        
        # Stats button
        stats_btn = tk.Button(button_frame, text="📊 My Progress", 
                             command=self.show_stats,
                             bg='#9C27B0', fg='white', **button_style)
        stats_btn.pack(side=tk.LEFT, padx=(0, 10))
        
        # Explain Code button
        explain_btn = tk.Button(button_frame, text="💡 Explain Code", 
                               command=self.explain_last_code,
                               bg='#00bcd4', fg='white', **button_style)
        explain_btn.pack(side=tk.LEFT, padx=(0, 10))
        
        # Clear button
        clear_btn = tk.Button(button_frame, text="🗑️ Clear Chat", 
                             command=self.clear_chat,
                             bg='#f44336', fg='white', **button_style)
        clear_btn.pack(side=tk.LEFT)
        
        # Exit button on the right
        exit_btn = tk.Button(button_frame, text="Exit", 
                            command=self.exit_app,
                            bg='#555555', fg='white', **button_style)
        exit_btn.pack(side=tk.RIGHT)
        
        # Add hover effects
        for btn in [self.voice_btn, send_btn, topics_btn, help_btn, stats_btn, explain_btn, clear_btn, exit_btn]:
            self.add_hover_effect(btn)
        
        # Update microphone status after GUI is created
        self.update_microphone_status()
    
    def add_hover_effect(self, button):
        """Add hover effect to buttons"""
        original_bg = button.cget('bg')
        
        def on_enter(e):
            button['bg'] = self.lighten_color(original_bg)
        
        def on_leave(e):
            button['bg'] = original_bg
        
        button.bind('<Enter>', on_enter)
        button.bind('<Leave>', on_leave)
    
    def lighten_color(self, color):
        """Lighten a color for hover effect"""
        colors = {
            '#e94560': '#ff5c7a',
            '#4CAF50': '#66bb6a',
            '#2196F3': '#42a5f5',
            '#FF9800': '#ffb74d',
            '#9C27B0': '#ab47bc',
            '#f44336': '#ef5350',
            '#555555': '#777777',
            '#00bcd4': '#26c6da'
        }
        return colors.get(color, '#ffffff')
    
    def add_message(self, sender: str, message: str, msg_type: str = 'assistant', is_code: bool = False, is_code_explanation: bool = False):
        """Add a message to the chat display"""
        timestamp = datetime.now().strftime("%H:%M:%S")
        
        # Insert timestamp
        self.chat_display.insert(tk.END, f"{timestamp} ", 'timestamp')
        
        # Insert sender name
        self.chat_display.insert(tk.END, f"{sender}: ", msg_type)
        
        # Insert message
        if is_code:
            self.chat_display.insert(tk.END, f"\n{message}\n\n", 'code')
        elif is_code_explanation:
            self.chat_display.insert(tk.END, f"\n📖 Explanation: {message}\n\n", 'code_explanation')
        else:
            # Wrap long messages for better readability
            if len(message) > 100:
                words = message.split()
                lines = []
                current_line = ""
                for word in words:
                    if len(current_line) + len(word) + 1 <= 80:
                        current_line += (" " + word if current_line else word)
                    else:
                        lines.append(current_line)
                        current_line = word
                if current_line:
                    lines.append(current_line)
                message = "\n".join(lines)
            self.chat_display.insert(tk.END, f"{message}\n\n")
        
        self.chat_display.see(tk.END)
        self.root.update()
    
    def update_status(self, status: str, is_error: bool = False):
        """Update status indicator"""
        color = '#f44336' if is_error else '#4CAF50'
        self.status_label.config(text=f"● {status}", fg=color)
    
    def _queue_speech(self, text: str):
        """Push text to the TTS queue, splitting on sentence boundaries so
        pyttsx3 never receives a wall of text that it silently drops."""
        if not (self.tts_engine and self._tts_thread and self._tts_thread.is_alive()):
            return
        # Split on sentence endings so each chunk is short and reliable.
        sentences = re.split(r'(?<=[.!?])\s+', text.strip())
        for sentence in sentences:
            sentence = sentence.strip()
            if sentence:
                try:
                    self._tts_queue.put(sentence)
                except Exception as e:
                    print(f"Speech queue error: {e}")

    def say(self, text: str):
        """Queue text for speech ONLY — does not add a chat message.
        Use this when the text is already displayed separately."""
        self._queue_speech(text)

    def speak(self, text: str):
        """Display text in chat AND queue it for speech.
        Use this for short conversational lines that should appear in chat."""
        self.add_message("Java Tutor", text)
        self._queue_speech(text)
    
    def start_voice_input(self):
        """Start voice input with visual feedback"""
        if self.listening:
            return
        
        if not self.microphone_available:
            self.add_message("System", "⚠️ Microphone is not available. Please use text input.", 'system')
            messagebox.showwarning("Microphone Unavailable", 
                                 "Voice input is not available.\n\n"
                                 "Possible solutions:\n"
                                 "1. Check if microphone is properly connected\n"
                                 "2. Run: pip install pipwin && pipwin install pyaudio\n"
                                 "3. Restart the application\n\n"
                                 "You can continue using text input.")
            return
        
        self.listening = True
        self.voice_btn.config(text="🔴 Listening... Speak now", bg='#f44336')
        self.update_status("Listening...")
        
        # Run listening in separate thread
        thread = threading.Thread(target=self.listen_for_voice, daemon=True)
        thread.start()
    
    def listen_for_voice(self):
        """Listen for voice input"""
        try:
            with self.microphone as source:
                self.add_message("System", "🎤 Listening... Please speak clearly (you have 5 seconds)", 'system')
                self.recognizer.adjust_for_ambient_noise(source, duration=0.5)
                audio = self.recognizer.listen(source, timeout=5, phrase_time_limit=8)
            
            self.update_status("Processing speech...")
            text = self.recognizer.recognize_google(audio)
            # Dispatch all GUI/TTS work to the main thread.
            # Calling tkinter or speak() from this background thread is unsafe
            # and causes the voice to silently stop mid-response.
            self.root.after(0, lambda t=text: [
                self.add_message("You (Voice)", t, 'user'),
                self.process_query(t)
            ])
            
        except sr.WaitTimeoutError:
            self.add_message("System", "No speech detected. Please try again or use text input.", 'system')
            self.update_status("No input detected", True)
        except sr.UnknownValueError:
            self.add_message("System", "Could not understand the audio. Please speak clearly or use text input.", 'system')
            self.update_status("Could not understand", True)
        except sr.RequestError as e:
            self.add_message("System", f"Speech recognition service error: {e}. Please use text input.", 'system')
            self.update_status("Service error", True)
        except Exception as e:
            self.add_message("System", f"Error: {str(e)}", 'system')
            self.update_status("Error", True)
        finally:
            self.listening = False
            self.voice_btn.config(text="🎤 Voice Input", bg='#e94560')
            self.update_status("Ready")
    
    def send_text_message(self, event=None):
        """Send text message from input"""
        message = self.text_input.get("1.0", tk.END).strip()
        
        if not message:
            return
        
        self.text_input.delete("1.0", tk.END)
        self.add_message("You", message, 'user')
        self.process_query(message)
        
        return "break"
    
    def process_query(self, query: str):
        """Process user query and generate response"""
        query_lower = query.lower()
        
        # Exit commands
        if any(word in query_lower for word in ["exit", "bye", "goodbye", "quit"]):
            farewell = random.choice(self.audio_farewells)
            self.speak(farewell)
            self.root.after(2000, self.exit_app)
            return
        
        # Help command
        elif "help" in query_lower:
            self.show_help()
        
        # List topics
        elif any(word in query_lower for word in ["list topics", "what can you teach", "available topics", "topics"]):
            self.list_topics()
        
        # Explain code request
        elif "explain code" in query_lower or "explain the code" in query_lower:
            self.explain_last_code()
        
        # Learning requests
        elif any(word in query_lower for word in ["tell me about", "explain", "what is", "teach me", "learn about", "how do", "how does"]):
            # Extract topic
            topic = query
            for phrase in ["tell me about", "explain", "what is", "teach me", "learn about", "how do", "how does"]:
                topic = topic.replace(phrase, "")
            topic = topic.strip().replace("?", "")
            
            if topic and len(topic) > 2:
                matched_topic = self.knowledge_base.find_topic(topic)
                if matched_topic:
                    self.speak(random.choice(self.audio_encouragements))
                    self.explore_topic(matched_topic)
                else:
                    self.speak(f"I don't have detailed information about '{topic}' yet.")
                    self.speak("Try asking about: variables, data types, if statements, loops, classes, methods, or arrays.")
            else:
                self.speak("What Java topic would you like to learn about? For example: 'Explain classes' or 'What are variables?'")
        
        # Simple topic query
        else:
            matched_topic = self.knowledge_base.find_topic(query)
            if matched_topic:
                self.explore_topic(matched_topic)
            else:
                self.speak("I'm your Java programming tutor! I can explain Java concepts in detail.")
                self.speak("Try asking: 'Explain classes in Java' or 'How do if statements work?'")
                self.speak("Say 'topics' to see everything I can teach you, or 'help' for guidance.")
    
    def explore_topic(self, topic: str):
        """Explore a topic with interactive learning"""
        info = self.knowledge_base.get_topic_info(topic)
        
        if not info:
            self.speak(f"I don't have detailed information about {topic} yet. Try asking about variables, classes, or loops.")
            return
        
        # Store in history
        self.learning_history.append({
            "topic": topic,
            "difficulty": info.get("difficulty"),
            "timestamp": datetime.now()
        })
        
        # Present the explanation
        icon = info.get('icon', '📚')
        self.add_message("Java Tutor", f"{icon} Let me teach you about {topic.upper()}!", 'assistant')
        
        # Display detailed explanation in chat, then read it aloud.
        # Use say() (voice only) because add_message() already shows the text —
        # using speak() here would display it a second time.
        explanation = info["explanation"]
        self.add_message("Java Tutor", explanation, 'assistant')
        self.say(explanation)
        
        # Present code example if available
        if "example" in info:
            self.speak("Let me show you a detailed code example.")
            self.add_message("Java Tutor", "💻 Code Example:", 'assistant')
            self.add_message("Code", info["example"], 'assistant', is_code=True)
            
            # Explain the code if explanation available
            if "code_explanation" in info:
                self.speak("Let me explain what this code does.")
                code_explanation = info["code_explanation"]
                self.add_message("Java Tutor", code_explanation, 'assistant', is_code_explanation=True)
                self.say(code_explanation)
        
        # Ask follow-up
        self.speak("Would you like to learn about another Java topic? You can also ask me to explain any part of the code in more detail.")
    
    def explain_last_code(self):
        """Explain the last code example shown"""
        # Find the last code block in chat
        code_blocks = []
        current_code = []
        collecting = False
        
        # Simple approach: check if we have recent topic with code
        if self.learning_history:
            last_topic = self.learning_history[-1]['topic']
            info = self.knowledge_base.get_topic_info(last_topic)
            if info and "code_explanation" in info:
                self.add_message("Java Tutor", f"📖 Detailed explanation of the {last_topic} code:", 'assistant')
                self.speak(f"Here's a detailed explanation of the {last_topic} code example.")
                explanation = info["code_explanation"]
                self.add_message("Java Tutor", explanation, 'assistant', is_code_explanation=True)
                self.speak(explanation)
                return
        
        self.speak("I can explain code examples when you ask about specific Java topics. Try asking 'Explain classes' or 'Show me array examples' first.")
    
    def list_topics(self):
        """List all available topics"""
        topics = self.knowledge_base.get_all_topics()
        
        self.add_message("Java Tutor", f"📚 I can teach you {len(topics)} Java topics in detail:", 'assistant')
        self.speak(f"I can teach you {len(topics)} Java topics with detailed explanations and code examples.")
        
        # Display topics in a grid-like format
        topics_text = ""
        for i, topic in enumerate(topics, 1):
            info = self.knowledge_base.get_topic_info(topic)
            icon = info.get('icon', '•')
            difficulty = info.get('difficulty', 'beginner')
            difficulty_icon = "⭐" if difficulty == "beginner" else "🚀"
            topics_text += f"{icon} {topic.capitalize()} {difficulty_icon}\n"
            
            # Show in batches
            if i % 6 == 0:
                self.add_message("Topics", topics_text, 'assistant')
                topics_text = ""
        
        if topics_text:
            self.add_message("Topics", topics_text, 'assistant')
        
        self.speak("Check the chat for the complete list. Each topic includes detailed explanations and code examples. What would you like to learn?")
    
    def show_help(self):
        """Show detailed help information"""
        help_text = """🎯 **Java Tutor - Complete Learning Guide**

💬 **Voice Commands:**
• Click the "Voice Input" button and speak clearly
• Wait for the "Listening..." indicator
• Works best in a quiet environment

⌨️ **Text Commands:**
• Type your question and press Enter
• Use natural language - I understand many phrasings

📚 **What You Can Ask:**

**Core Concepts:**
• "What is Java?" - Overview of the language
• "Explain variables" - Data storage and types
• "How do if statements work?" - Decision making
• "Teach me about loops" - For, while, do-while loops

**Object-Oriented Programming:**
• "Explain classes with examples" - Blueprint for objects
• "How do methods work?" - Functions in Java
• "What are arrays?" - Storing multiple values

**Code Examples:**
• Every topic includes detailed code examples
• Code is explained line by line
• You can ask "Explain the code" for more details

🔧 **Special Commands:**
• "topics" - List all available topics
• "help" - Show this guide
• "stats" - View your learning progress
• "clear" - Clear chat history
• "explain code" - Get code explanation

💡 **Learning Tips:**
1. Start with beginner topics (⭐)
2. Practice writing the examples yourself
3. Modify examples to experiment
4. Track your progress with stats
5. Ask for clarifications on any concept

🎓 **Example Questions:**
• "Explain data types in detail"
• "Show me a complete class example"
• "How do I use if-else statements?"
• "What's the difference between while and do-while?"

Remember: I provide detailed explanations, code examples, and code walkthroughs for every topic!"""
        
        self.add_message("Java Tutor", help_text, 'assistant')
        self.speak("I've displayed the complete help guide in the chat. It includes how to use voice commands, what topics I cover, and example questions you can ask.")
    
    def show_stats(self):
        """Show learning statistics"""
        if not self.learning_history:
            self.add_message("Java Tutor", "📊 You haven't learned any topics yet. Start by asking me about Java!", 'assistant')
            self.speak("You haven't learned any topics yet. Ask me about Java to get started!")
            return
        
        # Calculate statistics
        beginner_count = len([h for h in self.learning_history if h.get('difficulty') == 'beginner'])
        intermediate_count = len([h for h in self.learning_history if h.get('difficulty') == 'intermediate'])
        
        stats_text = f"""📊 **Learning Progress for {self.current_user}**

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
📚 Topics Mastered: {len(self.learning_history)}
⭐ Beginner Topics: {beginner_count}
🚀 Intermediate Topics: {intermediate_count}
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

📖 **Topics You've Explored:**
"""
        for i, item in enumerate(self.learning_history, 1):
            topic = item['topic']
            info = self.knowledge_base.get_topic_info(topic)
            icon = info.get('icon', '•')
            difficulty = "⭐" if item.get('difficulty') == 'beginner' else "🚀"
            stats_text += f"{icon} {i}. {topic.capitalize()} {difficulty}\n"
        
        stats_text += f"\n🎯 **Next Steps:**\n"
        stats_text += f"• Review any topic by asking again\n"
        stats_text += f"• Practice writing the code examples\n"
        stats_text += f"• Ask for more advanced topics\n"
        
        self.add_message("Java Tutor", stats_text, 'assistant')
        
        achievement_message = f"Great progress, {self.current_user}! You've learned {len(self.learning_history)} Java topics. Keep practicing and exploring more concepts!"
        self.speak(achievement_message)
    
    def clear_chat(self):
        """Clear the chat display"""
        self.chat_display.delete(1.0, tk.END)
        self.add_message("System", "Chat history cleared. Let's continue your Java learning journey!", 'system')
        self.speak("Chat cleared. Ready for more Java learning!")
    
    def welcome_sequence(self):
        """Welcome sequence with name input"""
        self.add_message("Java Tutor", "✨ Welcome to the Java Voice Learning Assistant! ✨", 'assistant')
        self.speak("Welcome to the Java Voice Learning Assistant! I provide detailed Java lessons with code examples.")
        
        # Create modern name input dialog
        dialog = tk.Toplevel(self.root)
        dialog.title("Welcome to Java Tutor!")
        dialog.geometry("450x300")
        dialog.configure(bg='#1a1a2e')
        
        # Center dialog
        dialog.transient(self.root)
        dialog.grab_set()
        
        # Center on screen
        dialog.update_idletasks()
        x = (dialog.winfo_screenwidth() // 2) - (450 // 2)
        y = (dialog.winfo_screenheight() // 2) - (300 // 2)
        dialog.geometry(f'450x300+{x}+{y}')
        
        # Content
        title_label = tk.Label(dialog, text="☕ Java Learning Assistant", 
                              font=self.title_font, bg='#1a1a2e', fg='#e94560')
        title_label.pack(pady=20)
        
        subtitle_label = tk.Label(dialog, text="Let's start your Java learning journey!", 
                                 font=self.normal_font, bg='#1a1a2e', fg='#ffffff')
        subtitle_label.pack(pady=10)
        
        name_label = tk.Label(dialog, text="What's your name?", 
                             font=self.header_font, bg='#1a1a2e', fg='#ffffff')
        name_label.pack(pady=10)
        
        name_entry = tk.Entry(dialog, font=self.normal_font, bg='#0f3460', 
                             fg='white', insertbackground='white',
                             relief=tk.FLAT, borderwidth=2, width=30)
        name_entry.pack(pady=10)
        name_entry.focus()
        
        def set_name():
            name = name_entry.get().strip()
            if name:
                self.current_user = name.title()
                self.user_label.config(text=f"👤 {self.current_user}")
                self.add_message("Java Tutor", f"Nice to meet you, {self.current_user}! 🎉", 'assistant')
                self.speak(f"Nice to meet you, {self.current_user}!")
                dialog.destroy()
                self.start_lesson()
            else:
                messagebox.showwarning("Input Error", "Please enter your name to continue learning Java!")
        
        start_btn = tk.Button(dialog, text="Start Learning Java", command=set_name,
                             bg='#4CAF50', fg='white', font=self.header_font,
                             relief=tk.FLAT, cursor='hand2', padx=20, pady=8)
        start_btn.pack(pady=10)
        
        name_entry.bind('<Return>', lambda e: set_name())
    
    def start_lesson(self):
        """Start the learning session"""
        self.add_message("Java Tutor", f"🎯 Ready to master Java, {self.current_user}?", 'assistant')
        self.speak(f"Ready to master Java?")
        
        self.root.after(1000, lambda: self.speak("I provide detailed explanations and code examples for each topic."))
        self.root.after(2500, lambda: self.speak("Try asking: 'Explain variables with examples' or 'Teach me about classes'"))
        self.root.after(4000, lambda: self.speak("What Java concept would you like to explore first?"))
    
    def exit_app(self):
        """Exit the application"""
        if messagebox.askyesno("Exit", "Are you sure you want to exit?\n\nKeep practicing Java - you're doing great!"):
            # Send shutdown sentinel to the TTS worker so it exits cleanly.
            if hasattr(self, '_tts_queue'):
                self._tts_queue.put(None)
            self.root.quit()
            self.root.destroy()
    
    def run(self):
        """Run the application"""
        self.root.protocol("WM_DELETE_WINDOW", self.exit_app)
        self.root.mainloop()


# =========================
# ENTRY POINT
# =========================
if __name__ == "__main__":
    print("\n" + "="*60)
    print("JAVA VOICE LEARNING ASSISTANT - COMPLETE EDITION")
    print("="*60)
    print("\nStarting application with enhanced features...")
    print("Please wait while components initialize...\n")
    
    try:
        app = EnhancedJavaLearningGUI()
        app.run()
    except KeyboardInterrupt:
        print("\n\n👋 Application closed by user")
    except Exception as e:
        print(f"\n❌ Fatal error: {e}")
        messagebox.showerror("Startup Error", 
                            f"Failed to start application:\n\n{str(e)}\n\n"
                            "Troubleshooting:\n"
                            "1. Install required packages:\n"
                            "   pip install speechrecognition pyttsx3\n"
                            "2. For microphone (optional):\n"
                            "   pip install pipwin && pipwin install pyaudio\n"
                            "3. Restart the application")