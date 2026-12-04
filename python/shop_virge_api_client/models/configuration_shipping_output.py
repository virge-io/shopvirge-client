from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ConfigurationShippingOutput")


@_attrs_define
class ConfigurationShippingOutput:
    """
    Attributes:
        enabled (bool | Unset):  Default: False.
        method (str | Unset):  Default: 'fixed'.
        fixed_fee (float | Unset):  Default: 0.0.
        vat_calculation_enabled (bool | Unset):  Default: True.
        free_shipping_above_enabled (bool | Unset):  Default: False.
        free_shipping_above_amount (float | Unset):  Default: 0.0.
    """

    enabled: bool | Unset = False
    method: str | Unset = "fixed"
    fixed_fee: float | Unset = 0.0
    vat_calculation_enabled: bool | Unset = True
    free_shipping_above_enabled: bool | Unset = False
    free_shipping_above_amount: float | Unset = 0.0
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        enabled = self.enabled

        method = self.method

        fixed_fee = self.fixed_fee

        vat_calculation_enabled = self.vat_calculation_enabled

        free_shipping_above_enabled = self.free_shipping_above_enabled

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

        fixed_fee = d.pop("fixed_fee", UNSET)

        vat_calculation_enabled = d.pop("vat_calculation_enabled", UNSET)

        free_shipping_above_enabled = d.pop("free_shipping_above_enabled", UNSET)

        free_shipping_above_amount = d.pop("free_shipping_above_amount", UNSET)

        configuration_shipping_output = cls(
            enabled=enabled,
            method=method,
            fixed_fee=fixed_fee,
            vat_calculation_enabled=vat_calculation_enabled,
            free_shipping_above_enabled=free_shipping_above_enabled,
            free_shipping_above_amount=free_shipping_above_amount,
        )

        configuration_shipping_output.additional_properties = d
        return configuration_shipping_output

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
