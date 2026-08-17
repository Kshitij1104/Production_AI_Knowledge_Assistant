from pathlib import Path
import tempfile
import logging

from fastapi import (
    APIRouter,
    HTTPException,
    UploadFile,
    File
)

from api.schemas import (
    QuestionRequest,
    QuestionResponse
)

from config.paths import VECTOR_STORE_DIR

from services.assistant import KnowledgeAssistant
from services.document_service import DocumentService

from graph.workflow import Workflow


logger = logging.getLogger(__name__)

router = APIRouter()

assistant = KnowledgeAssistant()
workflow = Workflow(assistant)


@router.post(
    "/ask",
    response_model=QuestionResponse
)
def ask_question(
    request: QuestionRequest
):
    try:
        question = request.question.strip()

        if not question:
            raise HTTPException(
                status_code=400,
                detail="Question cannot be empty."
            )

        logger.info(
            "Processing question: %s",
            question
        )

        result = workflow.invoke(question)

        logger.info(
            "Question processed successfully."
        )

        return QuestionResponse(
            answer=result.get(
                "answer",
                ""
            ),
            citations=result.get(
                "citations",
                []
            ),
            confidence=result.get(
                "confidence",
                0.0
            )
        )

    except HTTPException:
        raise

    except Exception:
        logger.exception(
            "Failed to process question."
        )

        raise HTTPException(
            status_code=500,
            detail="Unable to process the question."
        )


@router.post(
    "/documents/upload"
)
async def upload_document(
    file: UploadFile = File(...)
):

    # -------------------------------------------------
    # Validate file type
    # -------------------------------------------------

    allowed_extensions = {
        ".pdf",
        ".docx",
        ".txt",
        ".md"
    }

    extension = Path(
        file.filename
    ).suffix.lower()

    if extension not in allowed_extensions:

        raise HTTPException(
            status_code=400,
            detail=(
                "Unsupported file type. "
                "Supported formats: "
                "PDF, DOCX, TXT, MD."
            )
        )


    # -------------------------------------------------
    # Validate filename
    # -------------------------------------------------

    if not file.filename:

        raise HTTPException(
            status_code=400,
            detail="Filename is required."
        )


    temporary_path = None


    try:

        # -------------------------------------------------
        # Create temporary file
        # -------------------------------------------------

        with tempfile.NamedTemporaryFile(
            delete=False,
            suffix=extension
        ) as temporary_file:

            temporary_path = Path(
                temporary_file.name
            )

            content = await file.read()

            temporary_file.write(
                content
            )


        # -------------------------------------------------
        # Index document
        # -------------------------------------------------

        document_service = DocumentService(
            VECTOR_STORE_DIR
        )

        result = document_service.index_document(
            str(temporary_path)
        )


        # -------------------------------------------------
        # Return result
        # -------------------------------------------------

        return {
            "status": "success",
            "message": (
                "Document uploaded and indexed successfully."
            ),
            "filename": file.filename,
            "chunks": result["chunks"]
        }


    except ValueError as error:

        if temporary_path and temporary_path.exists():
            temporary_path.unlink()

        raise HTTPException(
            status_code=400,
            detail=str(error)
        )


    except Exception as error:

        print(
            f"Document upload error: {error}"
        )

        raise HTTPException(
            status_code=500,
            detail=str(error)
        )