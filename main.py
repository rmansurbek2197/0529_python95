class DialogueEngine:
    def __init__(self):
        self.dialogues = {
            "greeting": ["Hello", "Hi", "Hey"],
            "farewell": ["Bye", "See you later", "Goodbye"],
            "thanks": ["Thanks", "Thank you", "Appreciate it"]
        }

    def get_random_dialogue(self, type):
        import random
        return random.choice(self.dialogues[type])

    def add_dialogue(self, type, dialogue):
        if type in self.dialogues:
            self.dialogues[type].append(dialogue)
        else:
            self.dialogues[type] = [dialogue]

class User:
    def __init__(self, name):
        self.name = name
        self.engine = DialogueEngine()

    def greet(self):
        print(f"{self.name}: {self.engine.get_random_dialogue('greeting')}")

    def farewell(self):
        print(f"{self.name}: {self.engine.get_random_dialogue('farewell')}")

    def thank(self):
        print(f"{self.name}: {self.engine.get_random_dialogue('thanks')}")

class Conversation:
    def __init__(self, user1, user2):
        self.user1 = user1
        self.user2 = user2

    def start(self):
        self.user1.greet()
        self.user2.greet()
        self.user1.thank()
        self.user2.thank()
        self.user1.farewell()
        self.user2.farewell()

user1 = User("John")
user2 = User("Jane")
conversation = Conversation(user1, user2)
conversation.start()
user1.engine.add_dialogue("greeting", "Hey there")
conversation.start()