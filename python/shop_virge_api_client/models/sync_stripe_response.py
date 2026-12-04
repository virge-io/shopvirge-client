from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.sync_stripe_response_stripe_customer import (
        SyncStripeResponseStripeCustomer,
    )


T = TypeVar("T", bound="SyncStripeResponse")


@_attrs_define
class SyncStripeResponse:
    """
    Attributes:
        id (UUID):
        stripe_customer_id (str):
        stripe_synced_at (datetime.datetime):
        stripe_customer (SyncStripeResponseStripeCustomer):
    """

    id: UUID
    stripe_customer_id: str
    stripe_synced_at: datetime.datetime
    stripe_customer: SyncStripeResponseStripeCustomer
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        stripe_customer_id = self.stripe_customer_id

        stripe_synced_at = self.stripe_synced_at.isoformat()

        stripe_customer = self.stripe_customer.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "stripe_customer_id": stripe_customer_id,
                "stripe_synced_at": stripe_synced_at,
                "stripe_customer": stripe_customer,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.sync_stripe_response_stripe_customer import (
            SyncStripeResponseStripeCustomer,
        )

        d = dict(src_dict)
        id = UUID(d.pop("id"))

        stripe_customer_id = d.pop("stripe_customer_id")

        stripe_synced_at = datetime.datetime.fromisoformat(d.pop("stripe_synced_at"))

        stripe_customer = SyncStripeResponseStripeCustomer.from_dict(
            d.pop("stripe_customer")
        )

        sync_stripe_response = cls(
            id=id,
            stripe_customer_id=stripe_customer_id,
            stripe_synced_at=stripe_synced_at,
            stripe_customer=stripe_customer,
        )

        sync_stripe_response.additional_properties = d
        return sync_stripe_response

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
