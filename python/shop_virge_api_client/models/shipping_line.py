from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="ShippingLine")


@_attrs_define
class ShippingLine:
    """
    Attributes:
        btw_rate (float):
        amount_ex_btw (float):
        amount_inc_btw (float):
        amount_btw (float):
    """

    btw_rate: float
    amount_ex_btw: float
    amount_inc_btw: float
    amount_btw: float
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        btw_rate = self.btw_rate

        amount_ex_btw = self.amount_ex_btw

        amount_inc_btw = self.amount_inc_btw

        amount_btw = self.amount_btw

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "btw_rate": btw_rate,
                "amount_ex_btw": amount_ex_btw,
                "amount_inc_btw": amount_inc_btw,
                "amount_btw": amount_btw,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        btw_rate = d.pop("btw_rate")

        amount_ex_btw = d.pop("amount_ex_btw")

        amount_inc_btw = d.pop("amount_inc_btw")

        amount_btw = d.pop("amount_btw")

        shipping_line = cls(
            btw_rate=btw_rate,
            amount_ex_btw=amount_ex_btw,
            amount_inc_btw=amount_inc_btw,
            amount_btw=amount_btw,
        )

        shipping_line.additional_properties = d
        return shipping_line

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
