from pydantic import BaseModel, Field


class QuestionRequest(BaseModel):
    question: str = Field(
        ...,
        min_length=1,
        description="Question for the AI assistant"
    )


class QuestionResponse(BaseModel):
    answer: str
    citations: list = Field(default_factory=list)
    confidence: float = 0.0


class HealthResponse(BaseModel):
    status: str
    service: str
    version: str