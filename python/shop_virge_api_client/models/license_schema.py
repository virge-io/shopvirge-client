from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="LicenseSchema")


@_attrs_define
class LicenseSchema:
    """
    Attributes:
        name (str):
        improviser_user (UUID):
        is_recurring (bool):
        seats (float):
        order_id (UUID):
        end_date (datetime.datetime | None):
        id (UUID):
        modified_at (datetime.datetime):
        created_at (datetime.datetime):
        start_date (datetime.datetime):
    """

    name: str
    improviser_user: UUID
    is_recurring: bool
    seats: float
    order_id: UUID
    end_date: datetime.datetime | None
    id: UUID
    modified_at: datetime.datetime
    created_at: datetime.datetime
    start_date: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        improviser_user = str(self.improviser_user)

        is_recurring = self.is_recurring

        seats = self.seats

        order_id = str(self.order_id)

        end_date: None | str
        if isinstance(self.end_date, datetime.datetime):
            end_date = self.end_date.isoformat()
        else:
            end_date = self.end_date

        id = str(self.id)

        modified_at = self.modified_at.isoformat()

        created_at = self.created_at.isoformat()

        start_date = self.start_date.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "name": name,
                "improviser_user": improviser_user,
                "is_recurring": is_recurring,
                "seats": seats,
                "order_id": order_id,
                "end_date": end_date,
                "id": id,
                "modified_at": modified_at,
                "created_at": created_at,
                "start_date": start_date,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        name = d.pop("name")

        improviser_user = UUID(d.pop("improviser_user"))

        is_recurring = d.pop("is_recurring")

        seats = d.pop("seats")

        order_id = UUID(d.pop("order_id"))

        def _parse_end_date(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                end_date_type_0 = datetime.datetime.fromisoformat(data)

                return end_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        end_date = _parse_end_date(d.pop("end_date"))

        id = UUID(d.pop("id"))

        modified_at = datetime.datetime.fromisoformat(d.pop("modified_at"))

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        start_date = datetime.datetime.fromisoformat(d.pop("start_date"))

        license_schema = cls(
            name=name,
            improviser_user=improviser_user,
            is_recurring=is_recurring,
            seats=seats,
            order_id=order_id,
            end_date=end_date,
            id=id,
            modified_at=modified_at,
            created_at=created_at,
            start_date=start_date,
        )

        license_schema.additional_properties = d
        return license_schema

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
