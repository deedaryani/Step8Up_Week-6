from InquirerPy import prompt
from readme_generator.project import Project
 
LICENSE_CHOICES = [
    "MIT",
    "Apache 2.0",
    "BSD 2-Clause",
    "GNU GPLv3",
    "Mozilla Public License 2.0",
    "The Unlicense",
    "Creative Commons Zero",
    "None",
]
 
QUESTIONS = [
    {"type": "input", "name": "title", "message": "Project title:"},
    {"type": "input", "name": "description", "message": "Short description:"},
    {"type": "input", "name": "installation", "message": "Installation instructions:", "multiline": True},
    {"type": "input", "name": "usage", "message": "Usage information:", "multiline": True},
    {"type": "list", "name": "license", "message": "License:", "choices": LICENSE_CHOICES},
    {"type": "input", "name": "author", "message": "Author name:"},
    {"type": "input", "name": "contact", "message": "Contact information:"},
]
 
 
class ProjectQuestionnaire:
 
    def run(self) -> Project:
        answers = prompt(QUESTIONS)
 
        if not answers or len(answers) < len(QUESTIONS):
            raise KeyboardInterrupt
 
        return Project(**answers)