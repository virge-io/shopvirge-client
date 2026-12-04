from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.configuration_language_field_menu_items import (
        ConfigurationLanguageFieldMenuItems,
    )
    from ..models.configuration_language_field_static_texts import (
        ConfigurationLanguageFieldStaticTexts,
    )


T = TypeVar("T", bound="ConfigurationLanguageFields")


@_attrs_define
class ConfigurationLanguageFields:
    """
    Attributes:
        language_name (str):
        menu_items (ConfigurationLanguageFieldMenuItems):
        static_texts (ConfigurationLanguageFieldStaticTexts):
    """

    language_name: str
    menu_items: ConfigurationLanguageFieldMenuItems
    static_texts: ConfigurationLanguageFieldStaticTexts
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        language_name = self.language_name

        menu_items = self.menu_items.to_dict()

        static_texts = self.static_texts.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "language_name": language_name,
                "menu_items": menu_items,
                "static_texts": static_texts,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.configuration_language_field_menu_items import (
            ConfigurationLanguageFieldMenuItems,
        )
        from ..models.configuration_language_field_static_texts import (
            ConfigurationLanguageFieldStaticTexts,
        )

        d = dict(src_dict)
        language_name = d.pop("language_name")

        menu_items = ConfigurationLanguageFieldMenuItems.from_dict(d.pop("menu_items"))

        static_texts = ConfigurationLanguageFieldStaticTexts.from_dict(
            d.pop("static_texts")
        )

        configuration_language_fields = cls(
            language_name=language_name,
            menu_items=menu_items,
            static_texts=static_texts,
        )

        configuration_language_fields.additional_properties = d
        return configuration_language_fields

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
