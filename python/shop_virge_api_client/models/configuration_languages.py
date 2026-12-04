from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.configuration_language_fields import ConfigurationLanguageFields


T = TypeVar("T", bound="ConfigurationLanguages")


@_attrs_define
class ConfigurationLanguages:
    """
    Attributes:
        main (ConfigurationLanguageFields):
        alt1 (ConfigurationLanguageFields | None | Unset):
        alt2 (ConfigurationLanguageFields | None | Unset):
    """

    main: ConfigurationLanguageFields
    alt1: ConfigurationLanguageFields | None | Unset = UNSET
    alt2: ConfigurationLanguageFields | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.configuration_language_fields import ConfigurationLanguageFields

        main = self.main.to_dict()

        alt1: dict[str, Any] | None | Unset
        if isinstance(self.alt1, Unset):
            alt1 = UNSET
        elif isinstance(self.alt1, ConfigurationLanguageFields):
            alt1 = self.alt1.to_dict()
        else:
            alt1 = self.alt1

        alt2: dict[str, Any] | None | Unset
        if isinstance(self.alt2, Unset):
            alt2 = UNSET
        elif isinstance(self.alt2, ConfigurationLanguageFields):
            alt2 = self.alt2.to_dict()
        else:
            alt2 = self.alt2

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "main": main,
            }
        )
        if alt1 is not UNSET:
            field_dict["alt1"] = alt1
        if alt2 is not UNSET:
            field_dict["alt2"] = alt2

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.configuration_language_fields import ConfigurationLanguageFields

        d = dict(src_dict)
        main = ConfigurationLanguageFields.from_dict(d.pop("main"))

        def _parse_alt1(data: object) -> ConfigurationLanguageFields | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                alt1_type_0 = ConfigurationLanguageFields.from_dict(data)

                return alt1_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ConfigurationLanguageFields | None | Unset, data)

        alt1 = _parse_alt1(d.pop("alt1", UNSET))

        def _parse_alt2(data: object) -> ConfigurationLanguageFields | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                alt2_type_0 = ConfigurationLanguageFields.from_dict(data)

                return alt2_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ConfigurationLanguageFields | None | Unset, data)

        alt2 = _parse_alt2(d.pop("alt2", UNSET))

        configuration_languages = cls(
            main=main,
            alt1=alt1,
            alt2=alt2,
        )

        configuration_languages.additional_properties = d
        return configuration_languages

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
