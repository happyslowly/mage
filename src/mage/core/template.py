from pathlib import Path

from jinja2 import Environment, FileSystemLoader


class TemplateManager:
    def __init__(self, template_dir: str | Path | None = None):
        if not template_dir:
            package_root = Path(__file__).resolve().parent
            template_dir = package_root.parent / "templates"
        self.template_dir = Path(template_dir)
        self.env = Environment(loader=FileSystemLoader(self.template_dir))

    def exists(self, template_name: str) -> bool:
        return (self.template_dir / template_name).exists()

    def render(self, template_name: str, context: dict | None = None) -> str:
        context = context or {}
        template = self.env.get_template(template_name)
        return template.render(**context)
