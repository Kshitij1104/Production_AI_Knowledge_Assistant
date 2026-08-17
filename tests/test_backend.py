from services.assistant import KnowledgeAssistant
from graph.workflow import Workflow


def main():

    print("\nInitializing AI Assistant...")

    assistant = KnowledgeAssistant()

    print("KnowledgeAssistant initialized.")

    workflow = Workflow(
        assistant
    )

    print("LangGraph workflow initialized.")

    question = "What is this system about?"

    print("\nQuestion:")
    print(question)

    result = workflow.invoke(
        question
    )

    print("\nResponse:")
    print(result)

    print("\nBackend test completed.")


if __name__ == "__main__":
    main()