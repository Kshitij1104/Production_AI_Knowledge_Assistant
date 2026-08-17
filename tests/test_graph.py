from services.assistant import KnowledgeAssistant
from graph.graph_builder import create_graph


def print_result(title, result):

    print("\n" + "=" * 60)
    print(title)
    print("=" * 60)

    print("\nRoute:")
    print(result.get("route"))

    print("\nAnswer:")
    print(result.get("answer"))

    print("\nCitations:")
    for citation in result.get("citations", []):
        print("-", citation)

    print("\nConfidence:")
    print(result.get("confidence"))

    print("\nHistory:")
    print(result.get("history"))


def main():

    print("\nSTEP 20 - LANGGRAPH WORKFLOW TEST")

    print("\n[1] Initializing Knowledge Assistant...")

    assistant = KnowledgeAssistant()

    print("Knowledge Assistant initialized successfully.")

    print("\n[2] Creating LangGraph workflow...")

    workflow = create_graph(assistant)

    print("LangGraph workflow created successfully.")

    history = []


    # ==================================================
    # 3. TEST RAG ROUTE
    # ==================================================

    question = (
        "What technologies are used "
        "in the Production AI Knowledge Assistant?"
    )

    print("\n[3] Testing RAG route...")
    print("Question:")
    print(question)

    result = workflow.invoke(
        {
            "question": question
        }
    )

    print_result(
        "RAG RESULT",
        result
    )

    # ==================================================
    # 4. TEST CALCULATOR ROUTE
    # ==================================================

    question = "Calculate 25 multiplied by 8"

    print("\n[4] Testing Calculator route...")
    print("Question:")
    print(question)

    result = workflow.invoke(
        {
            "question": question
        }
    )

    print_result(
        "CALCULATOR RESULT",
        result
    )

    # ==================================================
    # 5. TEST WEATHER ROUTE
    # ==================================================

    weather_question = "What is the weather in Pune today?"

    print("\n[5] Testing Weather route...")
    print("Question:")
    print(weather_question)

    result = workflow.invoke(
        {
            "question": weather_question
        }
    )

    print_result(
        "WEATHER RESULT",
        result
    )

    # ============================================================
    # SQL TESTS
    # ============================================================

    sql_questions = [
        "Show all employees",
        "Show employees in Sales",
        "Show employees in Engineering",
        "What is the average salary?",
        "How many employees are there?",
    ]

    for i, question in enumerate(sql_questions, start=6):

        print(f"\n[{i}] Testing SQL route...")
        print("Question:")
        print(question)

        result = workflow.invoke(
            {
                "question": question,
                "history": history
            }
        )

        print("\n============================================================")
        print("SQL RESULT")
        print("============================================================")

        print("\nRoute:")
        print(result.get("route"))

        print("\nAnswer:")
        print(result.get("answer"))

        print("\nCitations:")
        for citation in result.get("citations", []):
            print("-", citation)

        print("\nConfidence:")
        print(result.get("confidence"))

        history = result.get("history", history)

        print("\nHistory:")
        print(history)


    # ==================================================
    # 6. COMPLETE
    # ==================================================

    print("\n" + "=" * 60)
    print("STEP 20 TEST COMPLETED")
    print("=" * 60)


if __name__ == "__main__":
    main()