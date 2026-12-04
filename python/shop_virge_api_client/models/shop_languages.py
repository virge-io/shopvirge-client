from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.shop_language_slot import ShopLanguageSlot


T = TypeVar("T", bound="ShopLanguages")


@_attrs_define
class ShopLanguages:
    """Which real language each translation slot (`main_*`, `alt1_*`, `alt2_*`) holds in one shop.

    Attributes:
        main (ShopLanguageSlot | Unset):
        alt1 (ShopLanguageSlot | Unset):
        alt2 (ShopLanguageSlot | Unset):
    """

    main: ShopLanguageSlot | Unset = UNSET
    alt1: ShopLanguageSlot | Unset = UNSET
    alt2: ShopLanguageSlot | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        main: dict[str, Any] | Unset = UNSET
        if not isinstance(self.main, Unset):
            main = self.main.to_dict()

        alt1: dict[str, Any] | Unset = UNSET
        if not isinstance(self.alt1, Unset):
            alt1 = self.alt1.to_dict()

        alt2: dict[str, Any] | Unset = UNSET
        if not isinstance(self.alt2, Unset):
            alt2 = self.alt2.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if main is not UNSET:
            field_dict["main"] = main
        if alt1 is not UNSET:
            field_dict["alt1"] = alt1
        if alt2 is not UNSET:
            field_dict["alt2"] = alt2

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.shop_language_slot import ShopLanguageSlot

        d = dict(src_dict)
        _main = d.pop("main", UNSET)
        main: ShopLanguageSlot | Unset
        if isinstance(_main, Unset):
            main = UNSET
        else:
            main = ShopLanguageSlot.from_dict(_main)

        _alt1 = d.pop("alt1", UNSET)
        alt1: ShopLanguageSlot | Unset
        if isinstance(_alt1, Unset):
            alt1 = UNSET
        else:
            alt1 = ShopLanguageSlot.from_dict(_alt1)

        _alt2 = d.pop("alt2", UNSET)
        alt2: ShopLanguageSlot | Unset
        if isinstance(_alt2, Unset):
            alt2 = UNSET
        else:
            alt2 = ShopLanguageSlot.from_dict(_alt2)

        shop_languages = cls(
            main=main,
            alt1=alt1,
            alt2=alt2,
        )

        shop_languages.additional_properties = d
        return shop_languages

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
