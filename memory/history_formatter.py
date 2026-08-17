class HistoryFormatter:

    @staticmethod
    def format(

        history,

        summary=""

    ):

        lines = []

        if summary:

            lines.append(

                "Conversation Summary:"

            )

            lines.append(summary)

            lines.append("")

        for message in history:

            lines.append(

                f"{message['role'].capitalize()}: "

                f"{message['content']}"

            )

        return "\n".join(lines)