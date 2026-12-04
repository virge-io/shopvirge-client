from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="AttributeTranslationBase")


@_attrs_define
class AttributeTranslationBase:
    """
    Attributes:
        main_name (str):
        alt1_name (None | str | Unset):
        alt2_name (None | str | Unset):
    """

    main_name: str
    alt1_name: None | str | Unset = UNSET
    alt2_name: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        main_name = self.main_name

        alt1_name: None | str | Unset
        if isinstance(self.alt1_name, Unset):
            alt1_name = UNSET
        else:
            alt1_name = self.alt1_name

        alt2_name: None | str | Unset
        if isinstance(self.alt2_name, Unset):
            alt2_name = UNSET
        else:
            alt2_name = self.alt2_name

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "main_name": main_name,
            }
        )
        if alt1_name is not UNSET:
            field_dict["alt1_name"] = alt1_name
        if alt2_name is not UNSET:
            field_dict["alt2_name"] = alt2_name

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        main_name = d.pop("main_name")

        def _parse_alt1_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        alt1_name = _parse_alt1_name(d.pop("alt1_name", UNSET))

        def _parse_alt2_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        alt2_name = _parse_alt2_name(d.pop("alt2_name", UNSET))

        attribute_translation_base = cls(
            main_name=main_name,
            alt1_name=alt1_name,
            alt2_name=alt2_name,
        )

        attribute_translation_base.additional_properties = d
        return attribute_translation_base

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
