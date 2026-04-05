from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class PromptVariableCreate(BaseModel):
    name: str = Field(..., min_length=1, max_length=50)
    label: str = Field(..., min_length=1, max_length=100)
    input_type: str = Field(default="text", max_length=20)
    required: bool = True
    placeholder: str | None = Field(default=None, max_length=200)
    sort_order: int = 0


class PromptTranslationCreate(BaseModel):
    language_code: str = Field(..., min_length=2, max_length=20)
    content: str = Field(..., min_length=1)


class PromptCreate(BaseModel):
    title: str = Field(..., min_length=3, max_length=200)
    slug: str | None = Field(default=None, max_length=200)
    description: str = Field(..., min_length=3, max_length=500)
    default_language: str = Field(default="en", min_length=2, max_length=20)
    is_public: bool = True
    variables: list[PromptVariableCreate] = []
    translations: list[PromptTranslationCreate]


class PromptVariableResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    label: str
    input_type: str
    required: bool
    placeholder: str | None
    sort_order: int


class PromptTranslationResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    language_code: str
    content: str


class PromptResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    slug: str
    title: str
    description: str
    default_language: str
    is_public: bool
    created_at: datetime
    updated_at: datetime
    variables: list[PromptVariableResponse]
    translations: list[PromptTranslationResponse]


class PromptRenderRequest(BaseModel):
    language_code: str | None = None
    values: dict[str, str]


class PromptRenderResponse(BaseModel):
    prompt_id: int
    language_code: str
    rendered_prompt: str