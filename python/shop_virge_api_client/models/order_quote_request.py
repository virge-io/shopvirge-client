from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.order_item_create import OrderItemCreate


T = TypeVar("T", bound="OrderQuoteRequest")


@_attrs_define
class OrderQuoteRequest:
    """
    Attributes:
        shop_id (UUID):
        order_info (list[OrderItemCreate]):
    """

    shop_id: UUID
    order_info: list[OrderItemCreate]

    def to_dict(self) -> dict[str, Any]:
        shop_id = str(self.shop_id)

        order_info = []
        for order_info_item_data in self.order_info:
            order_info_item = order_info_item_data.to_dict()
            order_info.append(order_info_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "shop_id": shop_id,
                "order_info": order_info,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.order_item_create import OrderItemCreate

        d = dict(src_dict)
        shop_id = UUID(d.pop("shop_id"))

        order_info = []
        _order_info = d.pop("order_info")
        for order_info_item_data in _order_info:
            order_info_item = OrderItemCreate.from_dict(order_info_item_data)

            order_info.append(order_info_item)

        order_quote_request = cls(
            shop_id=shop_id,
            order_info=order_info,
        )

        return order_quote_request
