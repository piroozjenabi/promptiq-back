from sqladmin import Admin, ModelView

from app.db.models.prompt import Prompt
from app.db.models.prompt_translation import PromptTranslation
from app.db.models.prompt_variable import PromptVariable
from app.db.session import engine


class PromptAdmin(ModelView, model=Prompt):
    name = "Prompt"
    name_plural = "Prompts"
    icon = "fa-solid fa-file-lines"

    column_list = [
        Prompt.id,
        Prompt.slug,
        Prompt.title,
        Prompt.default_language,
        Prompt.is_public,
        Prompt.created_at,
    ]
    column_searchable_list = [Prompt.slug, Prompt.title, Prompt.description]
    column_sortable_list = [Prompt.id, Prompt.slug, Prompt.title, Prompt.created_at]


class PromptVariableAdmin(ModelView, model=PromptVariable):
    name = "Prompt Variable"
    name_plural = "Prompt Variables"

    column_list = [
        PromptVariable.id,
        PromptVariable.prompt_id,
        PromptVariable.name,
        PromptVariable.label,
        PromptVariable.input_type,
        PromptVariable.required,
        PromptVariable.sort_order,
    ]


class PromptTranslationAdmin(ModelView, model=PromptTranslation):
    name = "Prompt Translation"
    name_plural = "Prompt Translations"

    column_list = [
        PromptTranslation.id,
        PromptTranslation.prompt_id,
        PromptTranslation.language_code,
        PromptTranslation.content,
    ]
    column_searchable_list = [PromptTranslation.language_code, PromptTranslation.content]


def setup_admin(app):
    admin = Admin(app, engine)
    admin.add_view(PromptAdmin)
    admin.add_view(PromptVariableAdmin)
    admin.add_view(PromptTranslationAdmin)