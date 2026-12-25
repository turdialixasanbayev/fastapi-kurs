from dataclasses import dataclass, field


@dataclass
class Mahsulot:
    nom: str
    narx: float
    miqdor: int = 0
    teglar: list[str] = field(default_factory=list)

m = Mahsulot(nom="olma", narx=5_000.00)

print(m)
