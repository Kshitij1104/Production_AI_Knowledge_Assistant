from memory import MemoryManager
from memory.history_formatter import HistoryFormatter


class MemoryService:

    def __init__(self):
        self.manager = MemoryManager()

    def save_user(self, message):
        self.manager.save_user(message)

    def save_assistant(self, message):
        self.manager.save_assistant(message)

    def formatted_history(self):

        history = self.manager.recent_history()

        summary = self.manager.conversation_summary()

        return HistoryFormatter.format(
            history,
            summary
        )

    def history(self):
        return self.manager.history()

    def clear(self):
        self.manager.clear()