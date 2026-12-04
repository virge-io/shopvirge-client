from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.resurrected_entity import ResurrectedEntity
    from ..models.unresolved_reference import UnresolvedReference


T = TypeVar("T", bound="RestoreReport")


@_attrs_define
class RestoreReport:
    """What a restore actually did — agents should read this to see what didn't come back.

    Attributes:
        restored (bool):
        entity_type (str):
        entity_id (UUID):
        restored_from_revision_no (int | None | Unset):
        new_revision_no (int | None | Unset):
        resurrected (list[ResurrectedEntity] | Unset):
        skipped_fields (list[str] | Unset):
        unresolved (list[UnresolvedReference] | Unset):
        warnings (list[str] | Unset):
    """

    restored: bool
    entity_type: str
    entity_id: UUID
    restored_from_revision_no: int | None | Unset = UNSET
    new_revision_no: int | None | Unset = UNSET
    resurrected: list[ResurrectedEntity] | Unset = UNSET
    skipped_fields: list[str] | Unset = UNSET
    unresolved: list[UnresolvedReference] | Unset = UNSET
    warnings: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        restored = self.restored

        entity_type = self.entity_type

        entity_id = str(self.entity_id)

        restored_from_revision_no: int | None | Unset
        if isinstance(self.restored_from_revision_no, Unset):
            restored_from_revision_no = UNSET
        else:
            restored_from_revision_no = self.restored_from_revision_no

        new_revision_no: int | None | Unset
        if isinstance(self.new_revision_no, Unset):
            new_revision_no = UNSET
        else:
            new_revision_no = self.new_revision_no

        resurrected: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.resurrected, Unset):
            resurrected = []
            for resurrected_item_data in self.resurrected:
                resurrected_item = resurrected_item_data.to_dict()
                resurrected.append(resurrected_item)

        skipped_fields: list[str] | Unset = UNSET
        if not isinstance(self.skipped_fields, Unset):
            skipped_fields = self.skipped_fields

        unresolved: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.unresolved, Unset):
            unresolved = []
            for unresolved_item_data in self.unresolved:
                unresolved_item = unresolved_item_data.to_dict()
                unresolved.append(unresolved_item)

        warnings: list[str] | Unset = UNSET
        if not isinstance(self.warnings, Unset):
            warnings = self.warnings

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "restored": restored,
                "entity_type": entity_type,
                "entity_id": entity_id,
            }
        )
        if restored_from_revision_no is not UNSET:
            field_dict["restored_from_revision_no"] = restored_from_revision_no
        if new_revision_no is not UNSET:
            field_dict["new_revision_no"] = new_revision_no
        if resurrected is not UNSET:
            field_dict["resurrected"] = resurrected
        if skipped_fields is not UNSET:
            field_dict["skipped_fields"] = skipped_fields
        if unresolved is not UNSET:
            field_dict["unresolved"] = unresolved
        if warnings is not UNSET:
            field_dict["warnings"] = warnings

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.resurrected_entity import ResurrectedEntity
        from ..models.unresolved_reference import UnresolvedReference

        d = dict(src_dict)
        restored = d.pop("restored")

        entity_type = d.pop("entity_type")

        entity_id = UUID(d.pop("entity_id"))

        def _parse_restored_from_revision_no(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        restored_from_revision_no = _parse_restored_from_revision_no(
            d.pop("restored_from_revision_no", UNSET)
        )

        def _parse_new_revision_no(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        new_revision_no = _parse_new_revision_no(d.pop("new_revision_no", UNSET))

        _resurrected = d.pop("resurrected", UNSET)
        resurrected: list[ResurrectedEntity] | Unset = UNSET
        if _resurrected is not UNSET:
            resurrected = []
            for resurrected_item_data in _resurrected:
                resurrected_item = ResurrectedEntity.from_dict(resurrected_item_data)

                resurrected.append(resurrected_item)

        skipped_fields = cast(list[str], d.pop("skipped_fields", UNSET))

        _unresolved = d.pop("unresolved", UNSET)
        unresolved: list[UnresolvedReference] | Unset = UNSET
        if _unresolved is not UNSET:
            unresolved = []
            for unresolved_item_data in _unresolved:
                unresolved_item = UnresolvedReference.from_dict(unresolved_item_data)

                unresolved.append(unresolved_item)

        warnings = cast(list[str], d.pop("warnings", UNSET))

        restore_report = cls(
            restored=restored,
            entity_type=entity_type,
            entity_id=entity_id,
            restored_from_revision_no=restored_from_revision_no,
            new_revision_no=new_revision_no,
            resurrected=resurrected,
            skipped_fields=skipped_fields,
            unresolved=unresolved,
            warnings=warnings,
        )

        restore_report.additional_properties = d
        return restore_report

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
