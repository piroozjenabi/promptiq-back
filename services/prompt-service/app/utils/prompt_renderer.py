import re


VARIABLE_PATTERN = re.compile(r"{([a-zA-Z_][a-zA-Z0-9_]*)}")


def extract_variables(template: str) -> list[str]:
    return sorted(set(VARIABLE_PATTERN.findall(template)))


def render_prompt(template: str, values: dict) -> str:
    rendered = template
    for key, value in values.items():
        rendered = rendered.replace(f"{{{key}}}", str(value))
    return rendered