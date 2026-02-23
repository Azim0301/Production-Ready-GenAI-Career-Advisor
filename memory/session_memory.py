class SessionMemory:
    def __init__(self, existing_history=None):
        if existing_history:
            self.chat_history = existing_history
        else:
            self.chat_history = []

    def add_message(self, role, content):
        self.chat_history.append({
            "role": role,
            "content": content
        })

    def get_conversation(self):
        return self.chat_history

    def clear(self):
        self.chat_history = []