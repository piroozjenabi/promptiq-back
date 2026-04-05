import re

from sqlalchemy.orm import Session, selectinload

from app.db.models.prompt import Prompt
from app.db.models.prompt_translation import PromptTranslation
from app.db.models.prompt_variable import PromptVariable
from app.schemas.prompt import PromptCreate
from app.utils.slug import slugify

VARIABLE_PATTERN = re.compile(r"{([a-zA-Z_][a-zA-Z0-9_]*)}")


class PromptService:
    @staticmethod
    def _unique_slug(db: Session, base_slug: str) -> str:
        slug = base_slug
        counter = 2

        while db.query(Prompt).filter(Prompt.slug == slug).first():
            slug = f"{base_slug}-{counter}"
            counter += 1

        return slug

    @staticmethod
    def create(db: Session, payload: PromptCreate) -> Prompt:
        base_slug = slugify(payload.slug or payload.title)
        slug = PromptService._unique_slug(db, base_slug)

        prompt = Prompt(
            slug=slug,
            title=payload.title,
            description=payload.description,
            default_language=payload.default_language,
            is_public=payload.is_public,
        )

        db.add(prompt)
        db.flush()

        for item in payload.variables:
            db.add(
                PromptVariable(
                    prompt_id=prompt.id,
                    name=item.name,
                    label=item.label,
                    input_type=item.input_type,
                    required=item.required,
                    placeholder=item.placeholder,
                    sort_order=item.sort_order,
                )
            )

        for item in payload.translations:
            db.add(
                PromptTranslation(
                    prompt_id=prompt.id,
                    language_code=item.language_code,
                    content=item.content,
                )
            )

        db.commit()
        db.refresh(prompt)
        return PromptService.get_by_id(db, prompt.id)

    @staticmethod
    def get_all(db: Session) -> list[Prompt]:
        return (
            db.query(Prompt)
            .options(
                selectinload(Prompt.variables),
                selectinload(Prompt.translations),
            )
            .order_by(Prompt.id.desc())
            .all()
        )

    @staticmethod
    def get_by_id(db: Session, prompt_id: int) -> Prompt | None:
        return (
            db.query(Prompt)
            .options(
                selectinload(Prompt.variables),
                selectinload(Prompt.translations),
            )
            .filter(Prompt.id == prompt_id)
            .first()
        )

    @staticmethod
    def render(prompt: Prompt, language_code: str | None, values: dict[str, str]) -> tuple[str, str]:
        chosen_language = language_code or prompt.default_language

        translation = next(
            (item for item in prompt.translations if item.language_code == chosen_language),
            None,
        )

        if translation is None:
            translation = next(
                (item for item in prompt.translations if item.language_code == prompt.default_language),
                None,
            )

        if translation is None:
            raise ValueError("No translation available")

        missing_required = []
        defined_names = {item.name for item in prompt.variables}
        required_names = {item.name for item in prompt.variables if item.required}
        used_names = set(VARIABLE_PATTERN.findall(translation.content))

        for name in required_names:
            if name in used_names and not values.get(name):
                missing_required.append(name)

        if missing_required:
            raise ValueError(f"Missing required variables: {', '.join(sorted(missing_required))}")

        rendered = translation.content
        for key, value in values.items():
            if key in defined_names:
                rendered = rendered.replace(f"{{{key}}}", str(value))

        return rendered, translation.language_code