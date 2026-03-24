"""
Student Chatbot with Ollama 
----------------------------------------------------
Made for having a local chat bot. 
The model used depends on your computers RAM 
The llama3.1 works, albeit slowly, on a 
Setup:
1. Install Ollama app: https://ollama.com
2. Install Python library:
   pip install ollama
3. Download a model (I used this and if you dont want to change code use):
   ollama pull llama3.2 # smaller, but makes more nonsens answers (at least in swedish)
   or
   ollama pull llama3.1:8b-instruct-q4_K_M # works on my laptop but heavy

Run this script:
    python chatbot_ollama.py
"""

# Add Chatbot
from chatbot import ChatBot

# -----------------------------
# HELPER FUNCTIONS
# -----------------------------
def get_user_name() -> str:
    """
    Ask the user for their name.
    """
    name = input("What is your name? ").strip()
    return name.title() if name else "Student"


# -----------------------------
# ENTRY POINT
# -----------------------------
def main() -> None:
    """
    Start the program.
    """
    name = get_user_name()
    bot = ChatBot(name)
    bot.run()


if __name__ == "__main__":
    main()
