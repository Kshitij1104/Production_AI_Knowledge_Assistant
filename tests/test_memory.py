from memory import MemoryManager

memory = MemoryManager()

memory.save_user("Hello")

memory.save_assistant("Hi!")

memory.save_user("What is AI?")

for message in memory.history():

    print(message)