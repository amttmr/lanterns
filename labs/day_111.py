from dataclasses import dataclass

@dataclass(frozen=True)
class Draft:
    subject: str
    revision: int = 1

draft = Draft("Laptop return question")
print(draft.subject, draft.revision)
print("pending")
