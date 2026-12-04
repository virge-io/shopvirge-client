from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.admin_account_schema_details_type_0 import (
        AdminAccountSchemaDetailsType0,
    )


T = TypeVar("T", bound="AdminAccountSchema")


@_attrs_define
class AdminAccountSchema:
    """
    Attributes:
        id (UUID):
        shop_id (None | Unset | UUID):
        shop_name (None | str | Unset):
        name (None | str | Unset):
        hash_name (None | str | Unset):
        details (AdminAccountSchemaDetailsType0 | None | Unset):
        stripe_customer_id (None | str | Unset):
        stripe_synced_at (datetime.datetime | None | Unset):
    """

    id: UUID
    shop_id: None | Unset | UUID = UNSET
    shop_name: None | str | Unset = UNSET
    name: None | str | Unset = UNSET
    hash_name: None | str | Unset = UNSET
    details: AdminAccountSchemaDetailsType0 | None | Unset = UNSET
    stripe_customer_id: None | str | Unset = UNSET
    stripe_synced_at: datetime.datetime | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.admin_account_schema_details_type_0 import (
            AdminAccountSchemaDetailsType0,
        )

        id = str(self.id)

        shop_id: None | str | Unset
        if isinstance(self.shop_id, Unset):
            shop_id = UNSET
        elif isinstance(self.shop_id, UUID):
            shop_id = str(self.shop_id)
        else:
            shop_id = self.shop_id

        shop_name: None | str | Unset
        if isinstance(self.shop_name, Unset):
            shop_name = UNSET
        else:
            shop_name = self.shop_name

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        hash_name: None | str | Unset
        if isinstance(self.hash_name, Unset):
            hash_name = UNSET
        else:
            hash_name = self.hash_name

        details: dict[str, Any] | None | Unset
        if isinstance(self.details, Unset):
            details = UNSET
        elif isinstance(self.details, AdminAccountSchemaDetailsType0):
            details = self.details.to_dict()
        else:
            details = self.details

        stripe_customer_id: None | str | Unset
        if isinstance(self.stripe_customer_id, Unset):
            stripe_customer_id = UNSET
        else:
            stripe_customer_id = self.stripe_customer_id

        stripe_synced_at: None | str | Unset
        if isinstance(self.stripe_synced_at, Unset):
            stripe_synced_at = UNSET
        elif isinstance(self.stripe_synced_at, datetime.datetime):
            stripe_synced_at = self.stripe_synced_at.isoformat()
        else:
            stripe_synced_at = self.stripe_synced_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
            }
        )
        if shop_id is not UNSET:
            field_dict["shop_id"] = shop_id
        if shop_name is not UNSET:
            field_dict["shop_name"] = shop_name
        if name is not UNSET:
            field_dict["name"] = name
        if hash_name is not UNSET:
            field_dict["hash_name"] = hash_name
        if details is not UNSET:
            field_dict["details"] = details
        if stripe_customer_id is not UNSET:
            field_dict["stripe_customer_id"] = stripe_customer_id
        if stripe_synced_at is not UNSET:
            field_dict["stripe_synced_at"] = stripe_synced_at

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.admin_account_schema_details_type_0 import (
            AdminAccountSchemaDetailsType0,
        )

        d = dict(src_dict)
        id = UUID(d.pop("id"))

        def _parse_shop_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                shop_id_type_0 = UUID(data)

                return shop_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        shop_id = _parse_shop_id(d.pop("shop_id", UNSET))

        def _parse_shop_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        shop_name = _parse_shop_name(d.pop("shop_name", UNSET))

        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))

        def _parse_hash_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        hash_name = _parse_hash_name(d.pop("hash_name", UNSET))

        def _parse_details(
            data: object,
        ) -> AdminAccountSchemaDetailsType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                details_type_0 = AdminAccountSchemaDetailsType0.from_dict(data)

                return details_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(AdminAccountSchemaDetailsType0 | None | Unset, data)

        details = _parse_details(d.pop("details", UNSET))

        def _parse_stripe_customer_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        stripe_customer_id = _parse_stripe_customer_id(
            d.pop("stripe_customer_id", UNSET)
        )

        def _parse_stripe_synced_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                stripe_synced_at_type_0 = datetime.datetime.fromisoformat(data)

                return stripe_synced_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        stripe_synced_at = _parse_stripe_synced_at(d.pop("stripe_synced_at", UNSET))

        admin_account_schema = cls(
            id=id,
            shop_id=shop_id,
            shop_name=shop_name,
            name=name,
            hash_name=hash_name,
            details=details,
            stripe_customer_id=stripe_customer_id,
            stripe_synced_at=stripe_synced_at,
        )

        admin_account_schema.additional_properties = d
        return admin_account_schema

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
