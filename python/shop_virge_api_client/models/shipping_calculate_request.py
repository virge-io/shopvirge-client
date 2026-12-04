from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.order_item_input import OrderItemInput


T = TypeVar("T", bound="ShippingCalculateRequest")


@_attrs_define
class ShippingCalculateRequest:
    """
    Attributes:
        shop_id (UUID):
        order_info (list[OrderItemInput]):
    """

    shop_id: UUID
    order_info: list[OrderItemInput]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        shop_id = str(self.shop_id)

        order_info = []
        for order_info_item_data in self.order_info:
            order_info_item = order_info_item_data.to_dict()
            order_info.append(order_info_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "shop_id": shop_id,
                "order_info": order_info,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.order_item_input import OrderItemInput

        d = dict(src_dict)
        shop_id = UUID(d.pop("shop_id"))

        order_info = []
        _order_info = d.pop("order_info")
        for order_info_item_data in _order_info:
            order_info_item = OrderItemInput.from_dict(order_info_item_data)

            order_info.append(order_info_item)

        shipping_calculate_request = cls(
            shop_id=shop_id,
            order_info=order_info,
        )

        shipping_calculate_request.additional_properties = d
        return shipping_calculate_request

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
