from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.attribute_option_schema import AttributeOptionSchema
    from ..models.attribute_translation_base import AttributeTranslationBase


T = TypeVar("T", bound="AttributeWithOptionsSchema")


@_attrs_define
class AttributeWithOptionsSchema:
    """
    Attributes:
        shop_id (UUID):
        name (str):
        id (UUID):
        unit (None | str | Unset):
        translation (AttributeTranslationBase | None | Unset):
        options (list[AttributeOptionSchema] | Unset):
    """

    shop_id: UUID
    name: str
    id: UUID
    unit: None | str | Unset = UNSET
    translation: AttributeTranslationBase | None | Unset = UNSET
    options: list[AttributeOptionSchema] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.attribute_translation_base import AttributeTranslationBase

        shop_id = str(self.shop_id)

        name = self.name

        id = str(self.id)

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
                "shop_id": shop_id,
                "name": name,
                "id": id,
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
        from ..models.attribute_option_schema import AttributeOptionSchema
        from ..models.attribute_translation_base import AttributeTranslationBase

        d = dict(src_dict)
        shop_id = UUID(d.pop("shop_id"))

        name = d.pop("name")

        id = UUID(d.pop("id"))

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
        options: list[AttributeOptionSchema] | Unset = UNSET
        if _options is not UNSET:
            options = []
            for options_item_data in _options:
                options_item = AttributeOptionSchema.from_dict(options_item_data)

                options.append(options_item)

        attribute_with_options_schema = cls(
            shop_id=shop_id,
            name=name,
            id=id,
            unit=unit,
            translation=translation,
            options=options,
        )

        attribute_with_options_schema.additional_properties = d
        return attribute_with_options_schema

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
