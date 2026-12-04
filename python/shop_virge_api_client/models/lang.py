from enum import StrEnum


class Lang(StrEnum):
    ALT1 = "alt1"
    ALT2 = "alt2"
    MAIN = "main"

    def __str__(self) -> str:
        return str(self.value)
