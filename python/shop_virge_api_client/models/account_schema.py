from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.account_schema_details import AccountSchemaDetails


T = TypeVar("T", bound="AccountSchema")


@_attrs_define
class AccountSchema:
    """
    Attributes:
        shop_id (UUID):
        name (str):
        details (AccountSchemaDetails):
        id (UUID):
    """

    shop_id: UUID
    name: str
    details: AccountSchemaDetails
    id: UUID
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        shop_id = str(self.shop_id)

        name = self.name

        details = self.details.to_dict()

        id = str(self.id)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "shop_id": shop_id,
                "name": name,
                "details": details,
                "id": id,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.account_schema_details import AccountSchemaDetails

        d = dict(src_dict)
        shop_id = UUID(d.pop("shop_id"))

        name = d.pop("name")

        details = AccountSchemaDetails.from_dict(d.pop("details"))

        id = UUID(d.pop("id"))

        account_schema = cls(
            shop_id=shop_id,
            name=name,
            details=details,
            id=id,
        )

        account_schema.additional_properties = d
        return account_schema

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
