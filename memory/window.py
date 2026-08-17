class MemoryWindow:

    @staticmethod
    def recent(history, size):

        if len(history) <= size:
            return history

        return history[-size:]