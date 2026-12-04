from enum import StrEnum


class OrderItemCreatePlan(StrEnum):
    MONTHLY = "monthly"
    ONETIME = "onetime"
    YEARLY = "yearly"

    def __str__(self) -> str:
        return str(self.value)
