from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ProductAttributeItem")


@_attrs_define
class ProductAttributeItem:
    """Lightweight representation of a product's attribute value used in responses.

    - attribute_id: the AttributeTable id
    - attribute_name: translated main_name for display (optional, may be omitted in some endpoints)
    - option_id: the AttributeOptionTable id when the value is an enum option
    - option_value_key: the option key (e.g., "XS", "M") when applicable

        Attributes:
            attribute_id (UUID):
            attribute_name (None | str | Unset):
            option_id (None | Unset | UUID):
            option_value_key (None | str | Unset):
    """

    attribute_id: UUID
    attribute_name: None | str | Unset = UNSET
    option_id: None | Unset | UUID = UNSET
    option_value_key: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        attribute_id = str(self.attribute_id)

        attribute_name: None | str | Unset
        if isinstance(self.attribute_name, Unset):
            attribute_name = UNSET
        else:
            attribute_name = self.attribute_name

        option_id: None | str | Unset
        if isinstance(self.option_id, Unset):
            option_id = UNSET
        elif isinstance(self.option_id, UUID):
            option_id = str(self.option_id)
        else:
            option_id = self.option_id

        option_value_key: None | str | Unset
        if isinstance(self.option_value_key, Unset):
            option_value_key = UNSET
        else:
            option_value_key = self.option_value_key

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "attribute_id": attribute_id,
            }
        )
        if attribute_name is not UNSET:
            field_dict["attribute_name"] = attribute_name
        if option_id is not UNSET:
            field_dict["option_id"] = option_id
        if option_value_key is not UNSET:
            field_dict["option_value_key"] = option_value_key

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        attribute_id = UUID(d.pop("attribute_id"))

        def _parse_attribute_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        attribute_name = _parse_attribute_name(d.pop("attribute_name", UNSET))

        def _parse_option_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                option_id_type_0 = UUID(data)

                return option_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        option_id = _parse_option_id(d.pop("option_id", UNSET))

        def _parse_option_value_key(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        option_value_key = _parse_option_value_key(d.pop("option_value_key", UNSET))

        product_attribute_item = cls(
            attribute_id=attribute_id,
            attribute_name=attribute_name,
            option_id=option_id,
            option_value_key=option_value_key,
        )

        product_attribute_item.additional_properties = d
        return product_attribute_item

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
