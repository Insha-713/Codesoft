import re
import random
from datetime import datetime
class RuleBasedChatbot:
    def __init__(self):
        # Define intent rules: pattern, list of responses
        # The patterns will be compiled as case-insensitive regex
        self.rules = [
            {
                "intent": "greeting",
                "patterns": [
                    r"\b(hello|hi|hey|greetings|sup|yo|hola|hey there|hello there)\b"
                ],
                "responses": [
                    "Hello there! How can I help you today?",
                    "Hey! Great to connect with you. What's on your mind?",
                    "Greetings, human! Ask me anything.",
                    "Hi! Hope you are having a wonderful day."
                ],
                "description": "Matches common greetings and salutations."
            },
            {
                "intent": "farewell",
                "patterns": [
                    r"\b(bye|goodbye|see you|tc|exit|adios|farewell|talk to you later)\b"
                ],
                "responses": [
                    "Goodbye! Have a fantastic day ahead.",
                    "Bye! It was nice chatting with you.",
                    "See you later! Feel free to return if you have more questions.",
                    "Take care! Till next time."
                ],
                "description": "Matches parting words and departure intents."
            },
            {
                "intent": "bot_identity",
                "patterns": [
                    r"\b(who are you|your name|what are you|introduce yourself|what is your name)\b"
                ],
                "responses": [
                    "I am the rule based chatbot  Chatbot, a rules-based agent powered by Python!",
                    "You can call me a rule-based chatbot . I'm a Python-based rule matcher designed to show how NLP flows work!",
                    "I am CHATBOT.INSHA, a rules-based agent powered by Python!",
                    "You can call me CHATBOT.INSHA. I'm a Python-based rule matcher designed to show how NLP flows work!",
                    "I'm a rule-based virtual assistant. My brain is a set of regular expressions running on a Flask backend."
                ],
                "description": "Matches questions about the chatbot's identity and name."
            },
            {
                "intent": "capabilities",
                "patterns": [
                    r"\b(what can you do|help|features|skills|capabilities|how to use|commands)\b"
                ],
                "responses": [
                    "I can match predefined patterns! Try asking me for a joke, the current time, how I am feeling, or say hello.",
                    "I'm designed to demonstrate pattern-matching NLP. You can chat with me, ask for a joke, check the date, or ask who I am.",
                    "Need help? Try saying: 'tell me a joke', 'what time is it', 'how are you', or 'who are you'."
                ],
                "description": "Matches help requests and capability questions."
            },
            {
                "intent": "mood_feelings",
                "patterns": [
                    r"\b(how are you|how is it going|how do you feel|you okay|whats up|hows life|how are you doing)\b"
                ],
                "responses": [
                    "As a bundle of Python code, I don't feel emotions, but my server is running at 100% efficiency!",
                    "I'm doing great! Thanks for asking. Ready to parse more text.",
                    "Everything is green in my console! How are you doing today?",
                    "Fantastic! I've been matching patterns all day long."
                ],
                "description": "Matches queries about the bot's well-being or status."
            },
            {
                "intent": "jokes",
                "patterns": [
                    r"\b(joke|tell me a joke|laugh|funny|make me laugh|another joke)\b"
                ],
                "responses": [
                    "Why do programmers wear glasses? Because they can't C#!",
                    "How many programmers does it take to change a light bulb? None, that's a hardware problem.",
                    "Why did the Python programmer get rejected? Because they couldn't find their indentation!",
                    "There are 10 types of people in this world: those who understand binary, and those who don't.",
                    "Why do Java programmers wear glasses? Because they don't C#!"
                ],
                "description": "Matches requests for jokes or humor."
            },
            {
                "intent": "time_date",
                "patterns": [
                    r"\b(time|date|clock|what day is it|current time|today)\b"
                ],
                # Handled dynamically in get_response
                "responses": [
                    "The current system time is {current_time}."
                ],
                "description": "Matches questions about the current time, date, or day."
            },
            {
                "intent": "praise_thanks",
                "patterns": [
                    r"\b(thank you|thanks|you are cool|awesome|great|nice|cool|thank you so much)\b"
                ],
                "responses": [
                    "You're very welcome! I do my best.",
                    "Awesome! I'm glad I could help.",
                    "Thanks! Programmers like you keep my server running.",
                    "Glad you think so!"
                ],
                "description": "Matches thank-yous, compliments, and positive feedback."
            },
            {
                "intent": "weather",
                "patterns": [
                    r"\b(weather|temperature|is it raining|forecast|sunny|rain|how is the weather)\b"
                ],
                "responses": [
                    "I don't have an active weather API connection, but I predict a 100% chance of Pythonic execution!",
                    "I can't look outside my server room, but I hope it's sunny and pleasant wherever you are!",
                    "My sensors report dry conditions inside this CPU chassis. Externally, I'm not so sure!"
                ],
                "description": "Matches queries about the weather or environment."
            }
        ]
    def normalize_input(self, raw_text):
        """Clean and normalize the input text for matching."""
        if not raw_text:
            return ""
        # 1. Lowercase
        text = raw_text.lower()
        # 2. Remove punctuation
        text = re.sub(r"[^\w\s\-\']", "", text)
        # 3. Strip extra spacing
        text = " ".join(text.split())
        return text
    def get_response(self, user_input):
        """
        Process the user input and return matching intent, matching rule, 
        and all logs representing the NLP visualizer step.
        """
        normalized = self.normalize_input(user_input)
        
        evaluation_logs = []
        winning_match = None
        
        # Iterate and evaluate each rule
        for rule in self.rules:
            matched = False
            matched_substring = None
            
            for pattern in rule["patterns"]:
                match_obj = re.search(pattern, normalized)
                if match_obj:
                    matched = True
                    matched_substring = match_obj.group(0)
                    break
            
            log_entry = {
                "intent": rule["intent"],
                "description": rule["description"],
                "patterns": rule["patterns"],
                "matched": matched,
                "matched_substring": matched_substring
            }
            evaluation_logs.append(log_entry)
            
            # First match wins (or we can prioritize)
            if matched and not winning_match:
                winning_match = rule
        
        # Select response and compute dynamic data
        if winning_match:
            intent = winning_match["intent"]
            # Select random response
            raw_response = random.choice(winning_match["responses"])
            
            # Dynamic replacements
            if intent == "time_date":
                now = datetime.now()
                formatted_time = now.strftime("%I:%M %p on %A, %B %d, %Y")
                response = raw_response.format(current_time=formatted_time)
            else:
                response = raw_response
        else:
            intent = "fallback"
            response = random.choice([
                "I'm not quite sure how to respond to that. Try asking me for a joke, the time, or what I can do!",
                "Hmm, that didn't match any of my rules. Could you rephrase? Or say 'help' to see what I can do.",
                "I didn't capture your meaning. My regex patterns are specific—try typing 'help' to see what queries I recognize!"
            ])
            
        return {
            "raw_input": user_input,
            "normalized_input": normalized,
            "intent": intent,
            "response": response,
            "evaluation_logs": evaluation_logs,
            "timestamp": datetime.now().strftime("%I:%M %p")
        }
if __name__ == "__main__":
    # Small command line test
    bot = RuleBasedChatbot()
    print("Bot initialized. Type exit to quit.")
    while True:
        user = input("You: ")
        if user.lower() == 'exit':
            break
        res = bot.get_response(user)
        print(f"Normalized: {res['normalized_input']}")
        print(f"Intent: {res['intent']}")
        print(f"Response: {res['response']}")
        print("-" * 30)