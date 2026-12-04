from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ShopLanguageSlot")


@_attrs_define
class ShopLanguageSlot:
    """
    Attributes:
        language_name (None | str | Unset):
        enabled (bool | Unset):  Default: True.
    """

    language_name: None | str | Unset = UNSET
    enabled: bool | Unset = True
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        language_name: None | str | Unset
        if isinstance(self.language_name, Unset):
            language_name = UNSET
        else:
            language_name = self.language_name

        enabled = self.enabled

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if language_name is not UNSET:
            field_dict["language_name"] = language_name
        if enabled is not UNSET:
            field_dict["enabled"] = enabled

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)

        def _parse_language_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        language_name = _parse_language_name(d.pop("language_name", UNSET))

        enabled = d.pop("enabled", UNSET)

        shop_language_slot = cls(
            language_name=language_name,
            enabled=enabled,
        )

        shop_language_slot.additional_properties = d
        return shop_language_slot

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
