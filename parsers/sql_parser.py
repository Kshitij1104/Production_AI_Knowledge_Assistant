class SQLParser:

    @staticmethod
    def parse(question):

        q = question.lower()

        if "all employees" in q:

            sql = """
            SELECT *
            FROM employees
            """

        elif "sales" in q:

            sql = """
            SELECT *
            FROM employees
            WHERE department='Sales'
            """

        elif "engineering" in q:

            sql = """
            SELECT *
            FROM employees
            WHERE department='Engineering'
            """

        elif "average salary" in q:

            sql = """
            SELECT AVG(salary)
            AS average_salary
            FROM employees
            """

        elif "count" in q or "how many" in q:

            sql = """
            SELECT COUNT(*)
            AS employee_count
            FROM employees
            """

        else:

            raise ValueError(
                "Unsupported SQL query."
            )

        return {

            "tool": "sql",

            "function": "execute",

            "arguments": {

                "query": sql

            }

        }