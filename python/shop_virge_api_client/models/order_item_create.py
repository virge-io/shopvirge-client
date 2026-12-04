from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define

from ..models.order_item_create_plan import OrderItemCreatePlan
from ..types import UNSET, Unset

T = TypeVar("T", bound="OrderItemCreate")


@_attrs_define
class OrderItemCreate:
    """
    Attributes:
        product_id (UUID):
        product_name (str):
        quantity (int):
        description (None | str | Unset):
        plan (OrderItemCreatePlan | Unset):  Default: OrderItemCreatePlan.ONETIME.
    """

    product_id: UUID
    product_name: str
    quantity: int
    description: None | str | Unset = UNSET
    plan: OrderItemCreatePlan | Unset = OrderItemCreatePlan.ONETIME

    def to_dict(self) -> dict[str, Any]:
        product_id = str(self.product_id)

        product_name = self.product_name

        quantity = self.quantity

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        plan: str | Unset = UNSET
        if not isinstance(self.plan, Unset):
            plan = self.plan.value

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "product_id": product_id,
                "product_name": product_name,
                "quantity": quantity,
            }
        )
        if description is not UNSET:
            field_dict["description"] = description
        if plan is not UNSET:
            field_dict["plan"] = plan

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        product_id = UUID(d.pop("product_id"))

        product_name = d.pop("product_name")

        quantity = d.pop("quantity")

        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))

        _plan = d.pop("plan", UNSET)
        plan: OrderItemCreatePlan | Unset
        if isinstance(_plan, Unset):
            plan = UNSET
        else:
            plan = OrderItemCreatePlan(_plan)

        order_item_create = cls(
            product_id=product_id,
            product_name=product_name,
            quantity=quantity,
            description=description,
            plan=plan,
        )

        return order_item_create
