class ConversationSummary:

    def __init__(self):

        self.summary = ""

    def update(self, history):

        """
        Placeholder.

        Later we'll summarize
        old conversations using Gemini.
        """

        if len(history) > 20:

            self.summary = (
                "Earlier conversation summarized."
            )

    def get(self):

        return self.summary