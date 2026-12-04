from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="ProductAttributeOptionSelectionReplace")


@_attrs_define
class ProductAttributeOptionSelectionReplace:
    """Payload for creating or replacing selected attribute options for a product.

    Attributes:
        option_ids (list[UUID]):
    """

    option_ids: list[UUID]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        option_ids = []
        for option_ids_item_data in self.option_ids:
            option_ids_item = str(option_ids_item_data)
            option_ids.append(option_ids_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "option_ids": option_ids,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        option_ids = []
        _option_ids = d.pop("option_ids")
        for option_ids_item_data in _option_ids:
            option_ids_item = UUID(option_ids_item_data)

            option_ids.append(option_ids_item)

        product_attribute_option_selection_replace = cls(
            option_ids=option_ids,
        )

        product_attribute_option_selection_replace.additional_properties = d
        return product_attribute_option_selection_replace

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
