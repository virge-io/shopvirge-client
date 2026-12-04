from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.shipping_line import ShippingLine


T = TypeVar("T", bound="ShippingCalculation")


@_attrs_define
class ShippingCalculation:
    """
    Attributes:
        enabled (bool):
        fee_inc_btw (float):
        fee_ex_btw (float):
        fee_btw (float):
        free_shipping_applied (bool):
        lines (list[ShippingLine]):
        method (None | str | Unset):
        free_shipping_threshold (float | None | Unset):
    """

    enabled: bool
    fee_inc_btw: float
    fee_ex_btw: float
    fee_btw: float
    free_shipping_applied: bool
    lines: list[ShippingLine]
    method: None | str | Unset = UNSET
    free_shipping_threshold: float | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        enabled = self.enabled

        fee_inc_btw = self.fee_inc_btw

        fee_ex_btw = self.fee_ex_btw

        fee_btw = self.fee_btw

        free_shipping_applied = self.free_shipping_applied

        lines = []
        for lines_item_data in self.lines:
            lines_item = lines_item_data.to_dict()
            lines.append(lines_item)

        method: None | str | Unset
        if isinstance(self.method, Unset):
            method = UNSET
        else:
            method = self.method

        free_shipping_threshold: float | None | Unset
        if isinstance(self.free_shipping_threshold, Unset):
            free_shipping_threshold = UNSET
        else:
            free_shipping_threshold = self.free_shipping_threshold

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "enabled": enabled,
                "fee_inc_btw": fee_inc_btw,
                "fee_ex_btw": fee_ex_btw,
                "fee_btw": fee_btw,
                "free_shipping_applied": free_shipping_applied,
                "lines": lines,
            }
        )
        if method is not UNSET:
            field_dict["method"] = method
        if free_shipping_threshold is not UNSET:
            field_dict["free_shipping_threshold"] = free_shipping_threshold

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.shipping_line import ShippingLine

        d = dict(src_dict)
        enabled = d.pop("enabled")

        fee_inc_btw = d.pop("fee_inc_btw")

        fee_ex_btw = d.pop("fee_ex_btw")

        fee_btw = d.pop("fee_btw")

        free_shipping_applied = d.pop("free_shipping_applied")

        lines = []
        _lines = d.pop("lines")
        for lines_item_data in _lines:
            lines_item = ShippingLine.from_dict(lines_item_data)

            lines.append(lines_item)

        def _parse_method(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        method = _parse_method(d.pop("method", UNSET))

        def _parse_free_shipping_threshold(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        free_shipping_threshold = _parse_free_shipping_threshold(
            d.pop("free_shipping_threshold", UNSET)
        )

        shipping_calculation = cls(
            enabled=enabled,
            fee_inc_btw=fee_inc_btw,
            fee_ex_btw=fee_ex_btw,
            fee_btw=fee_btw,
            free_shipping_applied=free_shipping_applied,
            lines=lines,
            method=method,
            free_shipping_threshold=free_shipping_threshold,
        )

        shipping_calculation.additional_properties = d
        return shipping_calculation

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
