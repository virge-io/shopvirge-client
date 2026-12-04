from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ConfigurationLegal")


@_attrs_define
class ConfigurationLegal:
    """
    Attributes:
        kvk_number (None | str | Unset):
        btw_number (None | str | Unset):
    """

    kvk_number: None | str | Unset = UNSET
    btw_number: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        kvk_number: None | str | Unset
        if isinstance(self.kvk_number, Unset):
            kvk_number = UNSET
        else:
            kvk_number = self.kvk_number

        btw_number: None | str | Unset
        if isinstance(self.btw_number, Unset):
            btw_number = UNSET
        else:
            btw_number = self.btw_number

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if kvk_number is not UNSET:
            field_dict["kvk_number"] = kvk_number
        if btw_number is not UNSET:
            field_dict["btw_number"] = btw_number

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)

        def _parse_kvk_number(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        kvk_number = _parse_kvk_number(d.pop("kvk_number", UNSET))

        def _parse_btw_number(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        btw_number = _parse_btw_number(d.pop("btw_number", UNSET))

        configuration_legal = cls(
            kvk_number=kvk_number,
            btw_number=btw_number,
        )

        configuration_legal.additional_properties = d
        return configuration_legal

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
