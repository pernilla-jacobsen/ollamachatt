"""
Sentiment and topic handlers 
----------------------------------------------------
These handlers add a little more text to the chat bot depending on topic and sentiment

To run the chatbot use 
    python chatbot_ollama.py
"""
from abc import ABC, abstractmethod
import random

# -----------------------------
# CONFIGURATION
# -----------------------------
HAPPY_THOUGHTS = [
    '"It is our attitude at the beginning of a difficult task which, more than anything else, will affect its successful outcome." — William James',
    '"Happiness is an attitude of mind, born of the simple determination to be happy under all outward circumstances." — J. Donald Walters',
    '"Just one small positive thought in the morning can change your whole day." — Dalai Lama',
    '"If you have good thoughts they will shine out of your face like sunbeams and you will always look lovely." — Roald Dahl',
   '"Keep your face always toward the sunshine—and shadows will fall behind you." — Walt Whitman',
    '"The strongest of all warriors are these two—Time and Patience." — Leo Tolstoy',
    '"Nature does not hurry, yet everything is accomplished." — Lao Tzu',
    '"Why not go out on a limb? That is where the fruit is." — Mark Twain',
    '"Only those who will risk going too far can possibly find out how far one can go." — T.S. Eliot',
    '"Do not be too timid and squeamish about your actions. All life is an experiment. The more experiments you make the better." — Ralph Waldo Emerson',
    '"Play the game for more than you can afford to lose...only then will you learn the game." — Winston Churchill',
    '"When we strive to become better than we are, everything around us becomes better too." — Paulo Coelho',
    '"It will never rain roses: when we want to have more roses, we must plant more roses." — George Eliot',
    '"Strength does not come from winning. Your struggles develop your strengths. When you go through hardships and decide not to surrender, that is strength." — Arnold Schwarzenegger',
    '"The best way out is always through." — Robert Frost',
    '"The greater the obstacle, the more glory in overcoming it." — Molière',
    '"The man who moves a mountain begins by carrying away small stones." — Confucius',
    '"Failure is success in progress." — Albert Einstein',
    '"If you are walking down the right path and you are willing to keep walking, eventually you will make progress." — Barack Obama',
    '"Without continual growth and progress, such words as improvement, achievement and success have no meaning." — Benjamin Franklin',
    '"Great things are not done by impulse, but by a series of small things brought together." — Vincent Van Gogh',
    '"In a moment of decision, the best thing you can do is the right thing to do, the next best thing is the wrong thing, and the worst thing you can do is nothing." — Theodore Roosevelt',
    '"Amateurs sit and wait for inspiration, the rest of us just get up and go to work." — Stephen King',
    '"You will never plough a field if you only turn it over in your mind." — Irish proverb',
   '"Take the first step in faith. You don''t have to see the whole staircase, just take the first step." — Martin Luther King, Jr.',
]
# ============================================================
# Base handler class
# ============================================================


class BaseHandler(ABC):
    """
    Abstract base class for all handlers.
    Each handler decides whether it should act on the message,
    and what extra content it wants to add.
    """

    @abstractmethod
    def matches(self, analysis: dict) -> bool:
        """Return True if this handler should handle the message."""
        pass

    @abstractmethod
    def generate_extra(self, analysis: dict) -> str:
        """Return extra content to append to the chatbot response."""
        pass


# ============================================================
# 2. Concrete handlers
# ============================================================

class FoodHandler(BaseHandler):
    """Adds recipes or food-related extras."""

    def matches(self, analysis: dict) -> bool:
        return analysis["topic"] == "food"

    def generate_extra(self, analysis: dict) -> str:
        return f"\nAre you also hungry? Isn't it lunch soon?!"
    


class HealthHandler(BaseHandler):
    """Adds health-related links or guidance."""

    def matches(self, analysis: dict) -> bool:
        return analysis["topic"] == "health"

    def generate_extra(self, analysis: dict) -> str:
        return "\nAn apple a day keeps the doctor away!"

class TravelHandler(BaseHandler):
    ''' Adds travel related links or guidance '''
    def matches(self, analysis: dict) -> bool:
        return analysis["topic"] == "travel"

    def generate_extra(self, analysis: dict) -> str:
        return "\nRemeber your passport if trervelling abroad!"
    
class TechHandler(BaseHandler):
    ''' Adds tech related links or guidance '''
    def matches(self, analysis: dict) -> bool:
        return analysis["topic"] == "technology"

    def generate_extra(self, analysis: dict) -> str:
        return "\nRemember to charge your phone!"

class SentimentHandler(BaseHandler):
    """Adds supportive text if sentiment is negative."""

    def matches(self, analysis: dict) -> bool:
        return analysis["sentiment"]["label"] == "NEGATIVE"

    def generate_extra(self, analysis: dict) -> str:
        return f"\n{random.sample(HAPPY_THOUGHTS,1)[0]}"
 