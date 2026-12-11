import dataclasses


@dataclasses.dataclass
class Requirement:
    name: str
    count: int