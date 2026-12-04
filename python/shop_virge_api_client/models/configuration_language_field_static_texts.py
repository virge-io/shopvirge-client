from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="ConfigurationLanguageFieldStaticTexts")


@_attrs_define
class ConfigurationLanguageFieldStaticTexts:
    """
    Attributes:
        about (str):
        terms (str):
        privacy_policy (str):
        return_policy (str):
    """

    about: str
    terms: str
    privacy_policy: str
    return_policy: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        about = self.about

        terms = self.terms

        privacy_policy = self.privacy_policy

        return_policy = self.return_policy

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "about": about,
                "terms": terms,
                "privacy_policy": privacy_policy,
                "return_policy": return_policy,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        about = d.pop("about")

        terms = d.pop("terms")

        privacy_policy = d.pop("privacy_policy")

        return_policy = d.pop("return_policy")

        configuration_language_field_static_texts = cls(
            about=about,
            terms=terms,
            privacy_policy=privacy_policy,
            return_policy=return_policy,
        )

        configuration_language_field_static_texts.additional_properties = d
        return configuration_language_field_static_texts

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
