from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.attribute_translation_base import AttributeTranslationBase
    from ..models.available_option_schema import AvailableOptionSchema


T = TypeVar("T", bound="AvailableAttributeSchema")


@_attrs_define
class AvailableAttributeSchema:
    """
    Attributes:
        id (UUID):
        name (str):
        unit (None | str | Unset):
        translation (AttributeTranslationBase | None | Unset):
        options (list[AvailableOptionSchema] | Unset):
    """

    id: UUID
    name: str
    unit: None | str | Unset = UNSET
    translation: AttributeTranslationBase | None | Unset = UNSET
    options: list[AvailableOptionSchema] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.attribute_translation_base import AttributeTranslationBase

        id = str(self.id)

        name = self.name

        unit: None | str | Unset
        if isinstance(self.unit, Unset):
            unit = UNSET
        else:
            unit = self.unit

        translation: dict[str, Any] | None | Unset
        if isinstance(self.translation, Unset):
            translation = UNSET
        elif isinstance(self.translation, AttributeTranslationBase):
            translation = self.translation.to_dict()
        else:
            translation = self.translation

        options: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.options, Unset):
            options = []
            for options_item_data in self.options:
                options_item = options_item_data.to_dict()
                options.append(options_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "name": name,
            }
        )
        if unit is not UNSET:
            field_dict["unit"] = unit
        if translation is not UNSET:
            field_dict["translation"] = translation
        if options is not UNSET:
            field_dict["options"] = options

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.attribute_translation_base import AttributeTranslationBase
        from ..models.available_option_schema import AvailableOptionSchema

        d = dict(src_dict)
        id = UUID(d.pop("id"))

        name = d.pop("name")

        def _parse_unit(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unit = _parse_unit(d.pop("unit", UNSET))

        def _parse_translation(data: object) -> AttributeTranslationBase | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                translation_type_0 = AttributeTranslationBase.from_dict(data)

                return translation_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(AttributeTranslationBase | None | Unset, data)

        translation = _parse_translation(d.pop("translation", UNSET))

        _options = d.pop("options", UNSET)
        options: list[AvailableOptionSchema] | Unset = UNSET
        if _options is not UNSET:
            options = []
            for options_item_data in _options:
                options_item = AvailableOptionSchema.from_dict(options_item_data)

                options.append(options_item)

        available_attribute_schema = cls(
            id=id,
            name=name,
            unit=unit,
            translation=translation,
            options=options,
        )

        available_attribute_schema.additional_properties = d
        return available_attribute_schema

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
