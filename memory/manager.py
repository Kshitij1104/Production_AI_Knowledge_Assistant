from memory.conversation import ConversationMemory
from memory.summary import ConversationSummary
from memory.window import MemoryWindow

from config.settings import MEMORY_WINDOW_SIZE


class MemoryManager:

    def __init__(self):
        self.memory = ConversationMemory()
        self.summary = ConversationSummary()

    def save_user(self, message: str):
        self.memory.add_message(
            "user",
            message
        )

        self.summary.update(
            self.memory.get_history()
        )

    def save_assistant(self, message: str):
        self.memory.add_message(
            "assistant",
            message
        )

        self.summary.update(
            self.memory.get_history()
        )

    def recent_history(self):
        history = self.memory.get_history()

        return MemoryWindow.recent(
            history,
            MEMORY_WINDOW_SIZE
        )

    def history(self):
        return self.memory.get_history()

    def conversation_summary(self):
        return self.summary.get()

    def clear(self):
        self.memory.clear()