from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.shop_about_slot import ShopAboutSlot


T = TypeVar("T", bound="ShopAbout")


@_attrs_define
class ShopAbout:
    """What a shop says about itself, per translation slot: the markdown of its storefront "About" page.

    Attributes:
        name (str):
        main (ShopAboutSlot):
        alt1 (ShopAboutSlot):
        alt2 (ShopAboutSlot):
    """

    name: str
    main: ShopAboutSlot
    alt1: ShopAboutSlot
    alt2: ShopAboutSlot
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        main = self.main.to_dict()

        alt1 = self.alt1.to_dict()

        alt2 = self.alt2.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "name": name,
                "main": main,
                "alt1": alt1,
                "alt2": alt2,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.shop_about_slot import ShopAboutSlot

        d = dict(src_dict)
        name = d.pop("name")

        main = ShopAboutSlot.from_dict(d.pop("main"))

        alt1 = ShopAboutSlot.from_dict(d.pop("alt1"))

        alt2 = ShopAboutSlot.from_dict(d.pop("alt2"))

        shop_about = cls(
            name=name,
            main=main,
            alt1=alt1,
            alt2=alt2,
        )

        shop_about.additional_properties = d
        return shop_about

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
