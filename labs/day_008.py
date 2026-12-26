from dataclasses import dataclass

@dataclass(frozen=True)
class Principal:
    tenant: str
    user_id: str
    role: str

p = Principal("north", "ana", "reader")
print(p.tenant == "north" and p.role == "staff")
