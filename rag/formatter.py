from langchain_core.documents import Document


class ContextFormatter:

    @staticmethod
    def format(documents):

        context = []

        for doc in documents:

            context.append(doc.page_content)

        return "\n\n".join(context)