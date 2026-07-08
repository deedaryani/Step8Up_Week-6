from pathlib import Path
from readme_generator.project import Project


class ReadmeGenerator:

    def __init__(self, project: Project, output_path: str = "output.md"):
        self.project = project
        self.output_path = Path(output_path)

    def build(self) -> str:
        p = self.project

        sections = [
            f"# {p.title}\n",
            self._section("Description", p.description),
            self._code_section("Installation", p.installation),
            self._code_section("Usage", p.usage),
            self._section("License", p.license),
            self._section("Author", p.author),
            self._section("Contact", p.contact),
        ]

        return "\n".join(sections).strip() + "\n"

    def write(self) -> Path:
        content = self.build()
        self.output_path.write_text(content, encoding="utf-8")
        return self.output_path

    def _section(self, heading: str, body: str) -> str:
        return f"## {heading}\n\n{body.strip()}\n"

    def _code_section(self, heading: str, body: str) -> str:
        return f"## {heading}\n\n```bash\n{body.strip()}\n```\n"