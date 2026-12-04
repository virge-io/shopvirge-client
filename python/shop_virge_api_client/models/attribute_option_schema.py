from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="AttributeOptionSchema")


@_attrs_define
class AttributeOptionSchema:
    """
    Attributes:
        attribute_id (UUID):
        value_key (str):
        id (UUID):
    """

    attribute_id: UUID
    value_key: str
    id: UUID
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        attribute_id = str(self.attribute_id)

        value_key = self.value_key

        id = str(self.id)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "attribute_id": attribute_id,
                "value_key": value_key,
                "id": id,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        attribute_id = UUID(d.pop("attribute_id"))

        value_key = d.pop("value_key")

        id = UUID(d.pop("id"))

        attribute_option_schema = cls(
            attribute_id=attribute_id,
            value_key=value_key,
            id=id,
        )

        attribute_option_schema.additional_properties = d
        return attribute_option_schema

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
