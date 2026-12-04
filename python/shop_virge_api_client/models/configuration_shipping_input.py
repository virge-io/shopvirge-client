from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ConfigurationShippingInput")


@_attrs_define
class ConfigurationShippingInput:
    """
    Attributes:
        enabled (bool | Unset):  Default: False.
        method (str | Unset):  Default: 'fixed'.
        fixed_fee (float | str | Unset):  Default: 0.0.
        vat_calculation_enabled (bool | Unset):  Default: True.
        free_shipping_above_enabled (bool | Unset):  Default: False.
        free_shipping_above_amount (float | str | Unset):  Default: 0.0.
    """

    enabled: bool | Unset = False
    method: str | Unset = "fixed"
    fixed_fee: float | str | Unset = 0.0
    vat_calculation_enabled: bool | Unset = True
    free_shipping_above_enabled: bool | Unset = False
    free_shipping_above_amount: float | str | Unset = 0.0
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        enabled = self.enabled

        method = self.method

        fixed_fee: float | str | Unset
        if isinstance(self.fixed_fee, Unset):
            fixed_fee = UNSET
        else:
            fixed_fee = self.fixed_fee

        vat_calculation_enabled = self.vat_calculation_enabled

        free_shipping_above_enabled = self.free_shipping_above_enabled

        free_shipping_above_amount: float | str | Unset
        if isinstance(self.free_shipping_above_amount, Unset):
            free_shipping_above_amount = UNSET
        else:
            free_shipping_above_amount = self.free_shipping_above_amount

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if enabled is not UNSET:
            field_dict["enabled"] = enabled
        if method is not UNSET:
            field_dict["method"] = method
        if fixed_fee is not UNSET:
            field_dict["fixed_fee"] = fixed_fee
        if vat_calculation_enabled is not UNSET:
            field_dict["vat_calculation_enabled"] = vat_calculation_enabled
        if free_shipping_above_enabled is not UNSET:
            field_dict["free_shipping_above_enabled"] = free_shipping_above_enabled
        if free_shipping_above_amount is not UNSET:
            field_dict["free_shipping_above_amount"] = free_shipping_above_amount

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        enabled = d.pop("enabled", UNSET)

        method = d.pop("method", UNSET)

        def _parse_fixed_fee(data: object) -> float | str | Unset:
            if isinstance(data, Unset):
                return data
            return cast(float | str | Unset, data)

        fixed_fee = _parse_fixed_fee(d.pop("fixed_fee", UNSET))

        vat_calculation_enabled = d.pop("vat_calculation_enabled", UNSET)

        free_shipping_above_enabled = d.pop("free_shipping_above_enabled", UNSET)

        def _parse_free_shipping_above_amount(data: object) -> float | str | Unset:
            if isinstance(data, Unset):
                return data
            return cast(float | str | Unset, data)

        free_shipping_above_amount = _parse_free_shipping_above_amount(
            d.pop("free_shipping_above_amount", UNSET)
        )

        configuration_shipping_input = cls(
            enabled=enabled,
            method=method,
            fixed_fee=fixed_fee,
            vat_calculation_enabled=vat_calculation_enabled,
            free_shipping_above_enabled=free_shipping_above_enabled,
            free_shipping_above_amount=free_shipping_above_amount,
        )

        configuration_shipping_input.additional_properties = d
        return configuration_shipping_input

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
