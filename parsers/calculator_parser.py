import re


class CalculatorParser:
    """
    Converts natural language into
    calculator tool arguments.
    """

    OPERATIONS = {
        "+": "add",
        "-": "subtract",
        "*": "multiply",
        "/": "divide",
    }

    WORD_OPERATIONS = {
 	   # Addition
 	   "add": "add",
 	   "plus": "add",
	    "sum": "add",
	    "addition": "add",

	    # Subtraction
	    "subtract": "subtract",
	    "subtracted": "subtract",
	    "minus": "subtract",
	    "difference": "subtract",

	    # Multiplication
	    "multiply": "multiply",
	    "multiplied": "multiply",
	    "multiplication": "multiply",
	    "times": "multiply",

	    # Division
	    "divide": "divide",
	    "divided": "divide",
	    "division": "divide",
    }

    @classmethod
    def parse(cls, question: str):

        question = question.lower()

        numbers = re.findall(
            r"-?\d+(?:\.\d+)?",
            question
        )

        if len(numbers) < 2:
            raise ValueError(
                "Could not find two numbers."
            )

        a = float(numbers[0])
        b = float(numbers[1])

        operation = None

        for symbol, name in cls.OPERATIONS.items():

            if symbol in question:
                operation = name
                break

        if operation is None:

            for word, name in cls.WORD_OPERATIONS.items():

                if word in question:
                    operation = name
                    break

        if operation is None:
            raise ValueError(
                "Unsupported operation."
            )

        return {
            "tool": "calculator",
            "function": operation,
            "arguments": {
                "a": a,
                "b": b,
            },
        }