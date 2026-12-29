"""Shape checks do not establish factual accuracy."""
from typing import Annotated

from pydantic import BaseModel, ConfigDict, Field, StringConstraints, field_validator

Text = Annotated[str, StringConstraints(strip_whitespace=True, min_length=1)]


class StudyData(BaseModel):
    model_config = ConfigDict(extra="forbid")


class Flashcard(StudyData):
    question: Text = Field(description="Short recall question")
    answer: Text = Field(description="Concise answer")


class FlashcardSet(StudyData):
    topic: Text = Field(description="Requested programming topic")
    cards: list[Flashcard] = Field(min_length=5, max_length=5,
                                   description="Five beginner flashcards")


class QuizQuestion(StudyData):
    question: Text = Field(description="One unambiguous multiple-choice question")
    options: list[Text] = Field(min_length=4, max_length=4, description="Four distinct answers")
    correct_index: int = Field(strict=True, ge=0, le=3, description="Zero-based correct option index")

    @field_validator("options")
    @classmethod
    def unique(cls, options):
        if len({s.casefold() for s in options}) != 4:
            raise ValueError("Options must be distinct")
        return options


class Quiz(StudyData):
    questions: list[QuizQuestion] = Field(min_length=3, max_length=3,
                                          description="Three multiple-choice questions")
