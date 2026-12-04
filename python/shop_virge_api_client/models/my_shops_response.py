from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.my_shop_schema import MyShopSchema


T = TypeVar("T", bound="MyShopsResponse")


@_attrs_define
class MyShopsResponse:
    """
    Attributes:
        shops (list[MyShopSchema]):
        is_admin (bool):
        can_write (bool):
    """

    shops: list[MyShopSchema]
    is_admin: bool
    can_write: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        shops = []
        for shops_item_data in self.shops:
            shops_item = shops_item_data.to_dict()
            shops.append(shops_item)

        is_admin = self.is_admin

        can_write = self.can_write

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "shops": shops,
                "is_admin": is_admin,
                "can_write": can_write,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.my_shop_schema import MyShopSchema

        d = dict(src_dict)
        shops = []
        _shops = d.pop("shops")
        for shops_item_data in _shops:
            shops_item = MyShopSchema.from_dict(shops_item_data)

            shops.append(shops_item)

        is_admin = d.pop("is_admin")

        can_write = d.pop("can_write")

        my_shops_response = cls(
            shops=shops,
            is_admin=is_admin,
            can_write=can_write,
        )

        my_shops_response.additional_properties = d
        return my_shops_response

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
