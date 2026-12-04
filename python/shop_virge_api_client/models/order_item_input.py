from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.order_item_input_plan_type_0 import OrderItemInputPlanType0
from ..types import UNSET, Unset

T = TypeVar("T", bound="OrderItemInput")


@_attrs_define
class OrderItemInput:
    """
    Attributes:
        price (float | str):
        product_id (UUID):
        product_name (str):
        quantity (int):
        description (None | str | Unset):
        plan (None | OrderItemInputPlanType0 | Unset):
    """

    price: float | str
    product_id: UUID
    product_name: str
    quantity: int
    description: None | str | Unset = UNSET
    plan: None | OrderItemInputPlanType0 | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        price: float | str
        price = self.price

        product_id = str(self.product_id)

        product_name = self.product_name

        quantity = self.quantity

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        plan: None | str | Unset
        if isinstance(self.plan, Unset):
            plan = UNSET
        elif isinstance(self.plan, OrderItemInputPlanType0):
            plan = self.plan.value
        else:
            plan = self.plan

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "price": price,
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

        def _parse_price(data: object) -> float | str:
            return cast(float | str, data)

        price = _parse_price(d.pop("price"))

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

        def _parse_plan(data: object) -> None | OrderItemInputPlanType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                plan_type_0 = OrderItemInputPlanType0(data)

                return plan_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | OrderItemInputPlanType0 | Unset, data)

        plan = _parse_plan(d.pop("plan", UNSET))

        order_item_input = cls(
            price=price,
            product_id=product_id,
            product_name=product_name,
            quantity=quantity,
            description=description,
            plan=plan,
        )

        order_item_input.additional_properties = d
        return order_item_input

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
