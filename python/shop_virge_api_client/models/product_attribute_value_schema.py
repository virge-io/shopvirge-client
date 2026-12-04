from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ProductAttributeValueSchema")


@_attrs_define
class ProductAttributeValueSchema:
    """Schema for representing a product attribute value.

    Attributes:
        product_id (UUID):
        attribute_id (UUID):
        id (UUID):
        option_id (None | Unset | UUID):
    """

    product_id: UUID
    attribute_id: UUID
    id: UUID
    option_id: None | Unset | UUID = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        product_id = str(self.product_id)

        attribute_id = str(self.attribute_id)

        id = str(self.id)

        option_id: None | str | Unset
        if isinstance(self.option_id, Unset):
            option_id = UNSET
        elif isinstance(self.option_id, UUID):
            option_id = str(self.option_id)
        else:
            option_id = self.option_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "product_id": product_id,
                "attribute_id": attribute_id,
                "id": id,
            }
        )
        if option_id is not UNSET:
            field_dict["option_id"] = option_id

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        product_id = UUID(d.pop("product_id"))

        attribute_id = UUID(d.pop("attribute_id"))

        id = UUID(d.pop("id"))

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

        product_attribute_value_schema = cls(
            product_id=product_id,
            attribute_id=attribute_id,
            id=id,
            option_id=option_id,
        )

        product_attribute_value_schema.additional_properties = d
        return product_attribute_value_schema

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
