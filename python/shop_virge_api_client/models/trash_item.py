from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="TrashItem")


@_attrs_define
class TrashItem:
    """
    Attributes:
        entity_type (str):
        id (UUID):
        name (None | str | Unset):
        deleted_at (datetime.datetime | None | Unset):
        deleted_batch_id (None | Unset | UUID):
    """

    entity_type: str
    id: UUID
    name: None | str | Unset = UNSET
    deleted_at: datetime.datetime | None | Unset = UNSET
    deleted_batch_id: None | Unset | UUID = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        entity_type = self.entity_type

        id = str(self.id)

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        deleted_at: None | str | Unset
        if isinstance(self.deleted_at, Unset):
            deleted_at = UNSET
        elif isinstance(self.deleted_at, datetime.datetime):
            deleted_at = self.deleted_at.isoformat()
        else:
            deleted_at = self.deleted_at

        deleted_batch_id: None | str | Unset
        if isinstance(self.deleted_batch_id, Unset):
            deleted_batch_id = UNSET
        elif isinstance(self.deleted_batch_id, UUID):
            deleted_batch_id = str(self.deleted_batch_id)
        else:
            deleted_batch_id = self.deleted_batch_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "entity_type": entity_type,
                "id": id,
            }
        )
        if name is not UNSET:
            field_dict["name"] = name
        if deleted_at is not UNSET:
            field_dict["deleted_at"] = deleted_at
        if deleted_batch_id is not UNSET:
            field_dict["deleted_batch_id"] = deleted_batch_id

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        entity_type = d.pop("entity_type")

        id = UUID(d.pop("id"))

        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))

        def _parse_deleted_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                deleted_at_type_0 = datetime.datetime.fromisoformat(data)

                return deleted_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        deleted_at = _parse_deleted_at(d.pop("deleted_at", UNSET))

        def _parse_deleted_batch_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                deleted_batch_id_type_0 = UUID(data)

                return deleted_batch_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        deleted_batch_id = _parse_deleted_batch_id(d.pop("deleted_batch_id", UNSET))

        trash_item = cls(
            entity_type=entity_type,
            id=id,
            name=name,
            deleted_at=deleted_at,
            deleted_batch_id=deleted_batch_id,
        )

        trash_item.additional_properties = d
        return trash_item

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
