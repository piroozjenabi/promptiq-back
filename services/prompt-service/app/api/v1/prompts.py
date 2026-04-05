from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.schemas.prompt import (
    PromptCreate,
    PromptRenderRequest,
    PromptRenderResponse,
    PromptResponse,
)
from app.services.prompt_service import PromptService

router = APIRouter(prefix="/prompts", tags=["Prompts"])


@router.post("/", response_model=PromptResponse, status_code=status.HTTP_201_CREATED)
def create_prompt(payload: PromptCreate, db: Session = Depends(get_db)):
    return PromptService.create(db, payload)


@router.get("/", response_model=list[PromptResponse])
def list_prompts(db: Session = Depends(get_db)):
    return PromptService.get_all(db)


@router.get("/{prompt_id}", response_model=PromptResponse)
def get_prompt(prompt_id: int, db: Session = Depends(get_db)):
    prompt = PromptService.get_by_id(db, prompt_id)
    if not prompt:
        raise HTTPException(status_code=404, detail="Prompt not found")
    return prompt


@router.post("/{prompt_id}/render", response_model=PromptRenderResponse)
def render_prompt(prompt_id: int, payload: PromptRenderRequest, db: Session = Depends(get_db)):
    prompt = PromptService.get_by_id(db, prompt_id)
    if not prompt:
        raise HTTPException(status_code=404, detail="Prompt not found")

    try:
        rendered, language_code = PromptService.render(
            prompt=prompt,
            language_code=payload.language_code,
            values=payload.values,
        )
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc

    return PromptRenderResponse(
        prompt_id=prompt.id,
        language_code=language_code,
        rendered_prompt=rendered,
    )