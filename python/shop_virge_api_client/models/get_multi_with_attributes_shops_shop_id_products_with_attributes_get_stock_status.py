from enum import StrEnum


class GetMultiWithAttributesShopsShopIdProductsWithAttributesGetStockStatus(StrEnum):
    ALL = "all"
    IN_STOCK = "in_stock"
    OUT_OF_STOCK = "out_of_stock"

    def __str__(self) -> str:
        return str(self.value)
