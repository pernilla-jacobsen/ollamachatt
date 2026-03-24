"""
Student Chatbot with Ollama 
----------------------------------------------------
Made for having a local chat bot. 

Adds extra content based on topics it finds in the question and a strengthening thought if it sense negativity

run by
python chatbot_ollama.py

"""
import ollama
from transformers import pipeline
from handlers import *

# -----------------------------
# CONFIGURATION
# -----------------------------
MODEL_NAME = "llama3.2"  # Change if you downloaded a different model


# Kategorier som topic‑klassificeringen ska kunna välja mellan
TOPIC_LABELS = ["food", "health", "travel", "technology","other"]



# -----------------------------
# HELPER FUNCTIONS
# -----------------------------
def build_messages(name: str, user_input: str) -> list:
    """
    Build messages in chat format.

    Ollama expects a list of messages with roles:
    - system: instructions for the AI
    - user: what the user says
    """
    return [
        {
            "role": "system",
            "content": (
                "You are a helpful study assistant for students. "
                "Explain clearly and simply like a teacher."
            ),
        },
        {
            "role": "user",
            "content": f"My name is {name}. {user_input}",
        },
    ]



# -----------------------------
# CHATBOT CLASS
# -----------------------------
class ChatBot:
    """
    A simple chatbot that uses Ollama for AI responses.
    """

    def __init__(self, user_name: str):
        self.user_name = user_name

        # Initialize HuggingFace pipelines
        self.sentiment_analyzer = pipeline("sentiment-analysis")
        self.topic_classifier = pipeline(
            "zero-shot-classification",
            model="facebook/bart-large-mnli"
        )

        # Available topic labels
        self.topic_labels = TOPIC_LABELS

        # Register handlers, remember to add if you add a handler
        self.handlers = [
            FoodHandler(),
            HealthHandler(),
            TravelHandler(), 
            TechHandler(),
            SentimentHandler()
        ]
# ChatBot - check for exit
    def should_exit(self, text: str) -> bool:
        """
        Check if the user wants to quit.
        """
        return text.lower().strip() in {"hej då", "hejdå", "bye", "goodbye"}

# ChatBot - get ai generated response
    def get_ai_response(self, user_input: str) -> str:
        """
        Send user input to Ollama and return the AI response.
        """
        try:
            response = ollama.chat(
                model=MODEL_NAME,
                messages=build_messages(self.user_name, user_input),
            )

            # Extract text from response
            return response["message"]["content"].strip()

        except Exception as e:
            # Beginner-friendly error message
            return (
                "⚠️  Ollama is not responding.\n"
                "Make sure:\n"
                "- That Ollama is running\n"
                "- That correct model is in place (ollama pull llama3.1:8b-instruct-q4_K_M)\n"
                f"Error: {e}"
            )
# ChatBot - analyse the user input for sentiment and topic
    def analyze(self, user_message: str) -> dict:
        """
        Runs sentiment + topic classification on the user message.
        Returns a dictionary with analysis results.
        """
        sentiment = self.sentiment_analyzer(user_message)[0]
        topic = self.topic_classifier(user_message, self.topic_labels)

        return {
            "sentiment": sentiment,
            "topic": topic["labels"][0]
        }

# ChatBot - find extra text from current handlers
    def run_handlers(self, analysis: dict) -> str:
        """
        Iterates through all handlers and collects extra content
        from those that match the analysis.
        """
        extras = []

        for handler in self.handlers:
            if handler.matches(analysis):
                extras.append(handler.generate_extra(analysis))

        return "".join(extras)

    def run(self) -> None:
        """
        Main loop of the chatbot.
        """
        print(f"Hello {self.user_name}! I am your friendly study buddy 'Bot' 🤖")
        print("Write 'hej då' or 'bye' to quit.\n")

        while True:
            user_input = input(f"{self.user_name} > ")

            if self.should_exit(user_input):
                print(f"Bot: Bye {self.user_name}! 👋")
                break

            response = self.get_ai_response(user_input)

            # adding things based on sentiment of input
            analysis = self.analyze(user_input)
            # print(f"DEBUG: {analysis}")
            extra = self.run_handlers(analysis)
            if extra == "":
                print(f"Bot: {response}")
            else:
                print(f"Bot: {response}\nSomething to think about: {extra}")