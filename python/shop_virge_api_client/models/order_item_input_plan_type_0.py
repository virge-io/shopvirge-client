from enum import StrEnum


class OrderItemInputPlanType0(StrEnum):
    MONTHLY = "monthly"
    ONETIME = "onetime"
    YEARLY = "yearly"

    def __str__(self) -> str:
        return str(self.value)
