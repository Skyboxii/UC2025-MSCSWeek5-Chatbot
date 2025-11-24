"""
ChatterBot Terminal Client
A terminal-based chatbot application using Django and ChatterBot
Author: Skyler Troxell
Date: November 23, 2025
"""
import random
import sys

class SimpleBot:
    def __init__(self):
        # Response patterns
        self.responses = {
            'greetings': [
                "Hello! How can I help you today?",
                "Hi there! Nice to meet you.",
                "Hey! What's on your mind?"
            ],
            'how_are_you': [
                "I am doing very well, thank you for asking.",
                "I'm great! How about you?",
                "Doing well, thanks!"
            ],
            'hats': [
                "Yes, I think hats are quite fashionable!",
                "Hats are wonderful accessories!",
                "I like hats, they're both stylish and practical!"
            ],
            'color': [
                "I like blue, it's very calming.",
                "Blue is my favorite color!",
                "I think blue is beautiful."
            ],
            'about': [
                "I am a chatbot created to have conversations with you!",
                "I'm a simple chatbot here to chat!",
                "I'm an AI assistant designed for conversations."
            ],
            'thanks': [
                "You're welcome!",
                "My pleasure!",
                "Anytime!"
            ],
            'bye': [
                "Goodbye! Have a great day!",
                "See you later!",
                "Bye! Take care!"
            ]
        }
        
    def get_response(self, user_input):
        user_lower = user_input.lower()
        
        # Check for patterns
        if any(word in user_lower for word in ['hello', 'hi', 'hey', 'good morning', 'good evening']):
            return random.choice(self.responses['greetings'])
        
        elif any(phrase in user_lower for phrase in ['how are you', 'how do you do', 'how are you doing']):
            return random.choice(self.responses['how_are_you'])
        
        elif 'hat' in user_lower:
            return random.choice(self.responses['hats'])
        
        elif 'color' in user_lower or 'colour' in user_lower:
            return random.choice(self.responses['color'])
        
        elif any(word in user_lower for word in ['who are you', 'tell me about', 'what are you', 'about yourself']):
            return random.choice(self.responses['about'])
        
        elif any(word in user_lower for word in ['thank', 'thanks']):
            return random.choice(self.responses['thanks'])
        
        elif any(word in user_lower for word in ['bye', 'goodbye', 'see you']):
            return random.choice(self.responses['bye'])
        
        elif "you're welcome" in user_lower or 'your welcome' in user_lower:
            return "Do you like hats?"
        
        else:
            return "That's interesting! Tell me more."
    
    def run(self):
        print("=" * 60)
        print("Welcome to the Simple Terminal Chatbot!")
        print("=" * 60)
        print("Type 'quit' or 'exit' to end the conversation.\n")
        
        while True:
            try:
                user_input = input("user: ").strip()
                
                if user_input.lower() in ['quit', 'exit']:
                    print("bot: Goodbye! Have a great day!")
                    break
                
                if not user_input:
                    continue
                
                response = self.get_response(user_input)
                print(f"bot: {response}")
                
            except (KeyboardInterrupt, EOFError):
                print("\n\nbot: Goodbye! Have a great day!")
                break

if __name__ == "__main__":
    bot = SimpleBot()
    bot.run()