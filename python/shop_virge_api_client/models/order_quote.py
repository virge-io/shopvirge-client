from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.order_item_output import OrderItemOutput


T = TypeVar("T", bound="OrderQuote")


@_attrs_define
class OrderQuote:
    """
    Attributes:
        order_info (list[OrderItemOutput]):
        subtotal (float):
        total (float):
        shipping_fee_inc_btw (float | None | Unset):
        free_shipping_applied (bool | Unset):  Default: False.
        free_shipping_threshold (float | None | Unset):
    """

    order_info: list[OrderItemOutput]
    subtotal: float
    total: float
    shipping_fee_inc_btw: float | None | Unset = UNSET
    free_shipping_applied: bool | Unset = False
    free_shipping_threshold: float | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        order_info = []
        for order_info_item_data in self.order_info:
            order_info_item = order_info_item_data.to_dict()
            order_info.append(order_info_item)

        subtotal = self.subtotal

        total = self.total

        shipping_fee_inc_btw: float | None | Unset
        if isinstance(self.shipping_fee_inc_btw, Unset):
            shipping_fee_inc_btw = UNSET
        else:
            shipping_fee_inc_btw = self.shipping_fee_inc_btw

        free_shipping_applied = self.free_shipping_applied

        free_shipping_threshold: float | None | Unset
        if isinstance(self.free_shipping_threshold, Unset):
            free_shipping_threshold = UNSET
        else:
            free_shipping_threshold = self.free_shipping_threshold

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "order_info": order_info,
                "subtotal": subtotal,
                "total": total,
            }
        )
        if shipping_fee_inc_btw is not UNSET:
            field_dict["shipping_fee_inc_btw"] = shipping_fee_inc_btw
        if free_shipping_applied is not UNSET:
            field_dict["free_shipping_applied"] = free_shipping_applied
        if free_shipping_threshold is not UNSET:
            field_dict["free_shipping_threshold"] = free_shipping_threshold

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.order_item_output import OrderItemOutput

        d = dict(src_dict)
        order_info = []
        _order_info = d.pop("order_info")
        for order_info_item_data in _order_info:
            order_info_item = OrderItemOutput.from_dict(order_info_item_data)

            order_info.append(order_info_item)

        subtotal = d.pop("subtotal")

        total = d.pop("total")

        def _parse_shipping_fee_inc_btw(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        shipping_fee_inc_btw = _parse_shipping_fee_inc_btw(
            d.pop("shipping_fee_inc_btw", UNSET)
        )

        free_shipping_applied = d.pop("free_shipping_applied", UNSET)

        def _parse_free_shipping_threshold(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        free_shipping_threshold = _parse_free_shipping_threshold(
            d.pop("free_shipping_threshold", UNSET)
        )

        order_quote = cls(
            order_info=order_info,
            subtotal=subtotal,
            total=total,
            shipping_fee_inc_btw=shipping_fee_inc_btw,
            free_shipping_applied=free_shipping_applied,
            free_shipping_threshold=free_shipping_threshold,
        )

        order_quote.additional_properties = d
        return order_quote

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
