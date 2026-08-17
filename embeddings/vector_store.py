from pathlib import Path

from langchain_community.vectorstores import FAISS

from embeddings.embedding_model import EmbeddingModel


class VectorStore:

    def __init__(self):

        self.embedding_model = (
            EmbeddingModel().get_model()
        )

    def create(self, documents):

        vector_db = FAISS.from_documents(
            documents,
            self.embedding_model
        )

        return vector_db

    def save(self, vector_db, save_path):

        save_path = Path(save_path)

        save_path.mkdir(
            parents=True,
            exist_ok=True
        )

        vector_db.save_local(
            str(save_path)
        )

    def load(self, save_path):

        save_path = Path(save_path)

        return FAISS.load_local(

            folder_path=str(save_path),

            embeddings=self.embedding_model,

            allow_dangerous_deserialization=True

        )