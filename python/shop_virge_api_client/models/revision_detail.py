from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.revision_detail_data import RevisionDetailData


T = TypeVar("T", bound="RevisionDetail")


@_attrs_define
class RevisionDetail:
    """
    Attributes:
        id (UUID):
        entity_type (str):
        entity_id (UUID):
        revision_no (int):
        action (str):
        schema_version (int):
        source (str):
        data (RevisionDetailData):
        created_by (None | str | Unset):
        created_at (datetime.datetime | None | Unset):
        name (None | str | Unset):
    """

    id: UUID
    entity_type: str
    entity_id: UUID
    revision_no: int
    action: str
    schema_version: int
    source: str
    data: RevisionDetailData
    created_by: None | str | Unset = UNSET
    created_at: datetime.datetime | None | Unset = UNSET
    name: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        entity_type = self.entity_type

        entity_id = str(self.entity_id)

        revision_no = self.revision_no

        action = self.action

        schema_version = self.schema_version

        source = self.source

        data = self.data.to_dict()

        created_by: None | str | Unset
        if isinstance(self.created_by, Unset):
            created_by = UNSET
        else:
            created_by = self.created_by

        created_at: None | str | Unset
        if isinstance(self.created_at, Unset):
            created_at = UNSET
        elif isinstance(self.created_at, datetime.datetime):
            created_at = self.created_at.isoformat()
        else:
            created_at = self.created_at

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "entity_type": entity_type,
                "entity_id": entity_id,
                "revision_no": revision_no,
                "action": action,
                "schema_version": schema_version,
                "source": source,
                "data": data,
            }
        )
        if created_by is not UNSET:
            field_dict["created_by"] = created_by
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if name is not UNSET:
            field_dict["name"] = name

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.revision_detail_data import RevisionDetailData

        d = dict(src_dict)
        id = UUID(d.pop("id"))

        entity_type = d.pop("entity_type")

        entity_id = UUID(d.pop("entity_id"))

        revision_no = d.pop("revision_no")

        action = d.pop("action")

        schema_version = d.pop("schema_version")

        source = d.pop("source")

        data = RevisionDetailData.from_dict(d.pop("data"))

        def _parse_created_by(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        created_by = _parse_created_by(d.pop("created_by", UNSET))

        def _parse_created_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                created_at_type_0 = datetime.datetime.fromisoformat(data)

                return created_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        created_at = _parse_created_at(d.pop("created_at", UNSET))

        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))

        revision_detail = cls(
            id=id,
            entity_type=entity_type,
            entity_id=entity_id,
            revision_no=revision_no,
            action=action,
            schema_version=schema_version,
            source=source,
            data=data,
            created_by=created_by,
            created_at=created_at,
            name=name,
        )

        revision_detail.additional_properties = d
        return revision_detail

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
