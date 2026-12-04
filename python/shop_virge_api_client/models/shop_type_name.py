from enum import StrEnum


class ShopTypeName(StrEnum):
    BUSINESS = "business"
    SMALL = "small"

    def __str__(self) -> str:
        return str(self.value)
