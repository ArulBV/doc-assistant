from pydantic import BaseModel, Field, field_validator


class Heading(BaseModel):
    level: int = Field(ge=1, le=6)
    text: str


class Document(BaseModel):
    path: str
    title: str
    headings: list[Heading] = Field(default_factory=list)
    requirement_ids: list[str] = Field(default_factory=list)

    @field_validator("title")
    @classmethod
    def title_not_blank(cls, value: str) -> str:
        value = value.strip()
        if not value:
            raise ValueError("title must not be blank")
        return value
