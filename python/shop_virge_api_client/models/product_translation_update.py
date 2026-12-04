from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ProductTranslationUpdate")


@_attrs_define
class ProductTranslationUpdate:
    """
    Attributes:
        main_name (None | str | Unset):
        main_description (None | str | Unset):
        main_description_short (None | str | Unset):
        alt1_name (None | str | Unset):
        alt1_description (None | str | Unset):
        alt1_description_short (None | str | Unset):
        alt2_name (None | str | Unset):
        alt2_description (None | str | Unset):
        alt2_description_short (None | str | Unset):
    """

    main_name: None | str | Unset = UNSET
    main_description: None | str | Unset = UNSET
    main_description_short: None | str | Unset = UNSET
    alt1_name: None | str | Unset = UNSET
    alt1_description: None | str | Unset = UNSET
    alt1_description_short: None | str | Unset = UNSET
    alt2_name: None | str | Unset = UNSET
    alt2_description: None | str | Unset = UNSET
    alt2_description_short: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        main_name: None | str | Unset
        if isinstance(self.main_name, Unset):
            main_name = UNSET
        else:
            main_name = self.main_name

        main_description: None | str | Unset
        if isinstance(self.main_description, Unset):
            main_description = UNSET
        else:
            main_description = self.main_description

        main_description_short: None | str | Unset
        if isinstance(self.main_description_short, Unset):
            main_description_short = UNSET
        else:
            main_description_short = self.main_description_short

        alt1_name: None | str | Unset
        if isinstance(self.alt1_name, Unset):
            alt1_name = UNSET
        else:
            alt1_name = self.alt1_name

        alt1_description: None | str | Unset
        if isinstance(self.alt1_description, Unset):
            alt1_description = UNSET
        else:
            alt1_description = self.alt1_description

        alt1_description_short: None | str | Unset
        if isinstance(self.alt1_description_short, Unset):
            alt1_description_short = UNSET
        else:
            alt1_description_short = self.alt1_description_short

        alt2_name: None | str | Unset
        if isinstance(self.alt2_name, Unset):
            alt2_name = UNSET
        else:
            alt2_name = self.alt2_name

        alt2_description: None | str | Unset
        if isinstance(self.alt2_description, Unset):
            alt2_description = UNSET
        else:
            alt2_description = self.alt2_description

        alt2_description_short: None | str | Unset
        if isinstance(self.alt2_description_short, Unset):
            alt2_description_short = UNSET
        else:
            alt2_description_short = self.alt2_description_short

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if main_name is not UNSET:
            field_dict["main_name"] = main_name
        if main_description is not UNSET:
            field_dict["main_description"] = main_description
        if main_description_short is not UNSET:
            field_dict["main_description_short"] = main_description_short
        if alt1_name is not UNSET:
            field_dict["alt1_name"] = alt1_name
        if alt1_description is not UNSET:
            field_dict["alt1_description"] = alt1_description
        if alt1_description_short is not UNSET:
            field_dict["alt1_description_short"] = alt1_description_short
        if alt2_name is not UNSET:
            field_dict["alt2_name"] = alt2_name
        if alt2_description is not UNSET:
            field_dict["alt2_description"] = alt2_description
        if alt2_description_short is not UNSET:
            field_dict["alt2_description_short"] = alt2_description_short

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)

        def _parse_main_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        main_name = _parse_main_name(d.pop("main_name", UNSET))

        def _parse_main_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        main_description = _parse_main_description(d.pop("main_description", UNSET))

        def _parse_main_description_short(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        main_description_short = _parse_main_description_short(
            d.pop("main_description_short", UNSET)
        )

        def _parse_alt1_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        alt1_name = _parse_alt1_name(d.pop("alt1_name", UNSET))

        def _parse_alt1_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        alt1_description = _parse_alt1_description(d.pop("alt1_description", UNSET))

        def _parse_alt1_description_short(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        alt1_description_short = _parse_alt1_description_short(
            d.pop("alt1_description_short", UNSET)
        )

        def _parse_alt2_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        alt2_name = _parse_alt2_name(d.pop("alt2_name", UNSET))

        def _parse_alt2_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        alt2_description = _parse_alt2_description(d.pop("alt2_description", UNSET))

        def _parse_alt2_description_short(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        alt2_description_short = _parse_alt2_description_short(
            d.pop("alt2_description_short", UNSET)
        )

        product_translation_update = cls(
            main_name=main_name,
            main_description=main_description,
            main_description_short=main_description_short,
            alt1_name=alt1_name,
            alt1_description=alt1_description,
            alt1_description_short=alt1_description_short,
            alt2_name=alt2_name,
            alt2_description=alt2_description,
            alt2_description_short=alt2_description_short,
        )

        product_translation_update.additional_properties = d
        return product_translation_update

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
