from dataclasses import dataclass


@dataclass
class Project:

    title: str
    description: str
    installation: str
    usage: str
    license: str
    author: str
    contact: str