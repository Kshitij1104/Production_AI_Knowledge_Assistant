import json


class ToolResponseFormatter:

    @staticmethod
    def format(route: str, result):

        if route == "weather":
            return ToolResponseFormatter._format_weather(result)

        if route == "calculator":
            return ToolResponseFormatter._format_calculator(result)

        if route == "sql":
            return ToolResponseFormatter._format_sql(result)

        return str(result)

    # =========================================================
    # WEATHER
    # =========================================================

    @staticmethod
    def _format_weather(result):

        try:

            data = (
                json.loads(result)
                if isinstance(result, str)
                else result
            )

            city = data.get("city", "Unknown")
            country = data.get("country", "")
            temperature = data.get("temperature")
            wind_speed = data.get("wind_speed")

            return (
                f"Weather in {city}, {country}:\n"
                f"Temperature: {temperature}°C\n"
                f"Wind speed: {wind_speed} km/h"
            )

        except Exception:

            return str(result)

    # =========================================================
    # CALCULATOR
    # =========================================================

    @staticmethod
    def _format_calculator(result):

        return f"Result: {result}"

    # =========================================================
    # SQL
    # =========================================================

    @staticmethod
    def _format_sql(result):

        try:

            if isinstance(result, str):

                data = json.loads(
                    result.replace("'", '"')
                )

            else:

                data = result

            if not data:

                return "No records found."

            # -------------------------------------------------
            # Average salary
            # -------------------------------------------------

            if (
                isinstance(data, list)
                and len(data) == 1
                and "average_salary" in data[0]
            ):

                salary = data[0]["average_salary"]

                return (
                    f"Average salary: ₹{salary:,.2f}"
                )

            # -------------------------------------------------
            # Employee count
            # -------------------------------------------------

            if (
                isinstance(data, list)
                and len(data) == 1
                and "employee_count" in data[0]
            ):

                count = data[0]["employee_count"]

                return (
                    f"Total employees: {count}"
                )

            # -------------------------------------------------
            # Employee records
            # -------------------------------------------------

            if (
                isinstance(data, list)
                and isinstance(data[0], dict)
                and "name" in data[0]
                and "department" in data[0]
                and "salary" in data[0]
            ):

                lines = [
                    f"Employees found: {len(data)}",
                    ""
                ]

                for employee in data:

                    lines.append(
                        f"- {employee['name']} "
                        f"({employee['department']}) "
                        f"— ₹{employee['salary']:,}"
                    )

                return "\n".join(lines)

            return str(data)

        except Exception:

            return str(result)