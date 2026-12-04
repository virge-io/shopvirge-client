from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="DefaultPrice")


@_attrs_define
class DefaultPrice:
    """
    Attributes:
        id (None | Unset | UUID):
        created_at (datetime.datetime | None | Unset):
        modified_at (datetime.datetime | None | Unset):
        internal_product_id (None | str | Unset):
        active (bool | None | Unset):
        new (bool | None | Unset):
        one (float | None | Unset):
        two_five (float | None | Unset):
        five (float | None | Unset):
        joint (float | None | Unset):
        piece (float | None | Unset):
    """

    id: None | Unset | UUID = UNSET
    created_at: datetime.datetime | None | Unset = UNSET
    modified_at: datetime.datetime | None | Unset = UNSET
    internal_product_id: None | str | Unset = UNSET
    active: bool | None | Unset = UNSET
    new: bool | None | Unset = UNSET
    one: float | None | Unset = UNSET
    two_five: float | None | Unset = UNSET
    five: float | None | Unset = UNSET
    joint: float | None | Unset = UNSET
    piece: float | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id: None | str | Unset
        if isinstance(self.id, Unset):
            id = UNSET
        elif isinstance(self.id, UUID):
            id = str(self.id)
        else:
            id = self.id

        created_at: None | str | Unset
        if isinstance(self.created_at, Unset):
            created_at = UNSET
        elif isinstance(self.created_at, datetime.datetime):
            created_at = self.created_at.isoformat()
        else:
            created_at = self.created_at

        modified_at: None | str | Unset
        if isinstance(self.modified_at, Unset):
            modified_at = UNSET
        elif isinstance(self.modified_at, datetime.datetime):
            modified_at = self.modified_at.isoformat()
        else:
            modified_at = self.modified_at

        internal_product_id: None | str | Unset
        if isinstance(self.internal_product_id, Unset):
            internal_product_id = UNSET
        else:
            internal_product_id = self.internal_product_id

        active: bool | None | Unset
        if isinstance(self.active, Unset):
            active = UNSET
        else:
            active = self.active

        new: bool | None | Unset
        if isinstance(self.new, Unset):
            new = UNSET
        else:
            new = self.new

        one: float | None | Unset
        if isinstance(self.one, Unset):
            one = UNSET
        else:
            one = self.one

        two_five: float | None | Unset
        if isinstance(self.two_five, Unset):
            two_five = UNSET
        else:
            two_five = self.two_five

        five: float | None | Unset
        if isinstance(self.five, Unset):
            five = UNSET
        else:
            five = self.five

        joint: float | None | Unset
        if isinstance(self.joint, Unset):
            joint = UNSET
        else:
            joint = self.joint

        piece: float | None | Unset
        if isinstance(self.piece, Unset):
            piece = UNSET
        else:
            piece = self.piece

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if modified_at is not UNSET:
            field_dict["modified_at"] = modified_at
        if internal_product_id is not UNSET:
            field_dict["internal_product_id"] = internal_product_id
        if active is not UNSET:
            field_dict["active"] = active
        if new is not UNSET:
            field_dict["new"] = new
        if one is not UNSET:
            field_dict["one"] = one
        if two_five is not UNSET:
            field_dict["two_five"] = two_five
        if five is not UNSET:
            field_dict["five"] = five
        if joint is not UNSET:
            field_dict["joint"] = joint
        if piece is not UNSET:
            field_dict["piece"] = piece

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)

        def _parse_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                id_type_0 = UUID(data)

                return id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        id = _parse_id(d.pop("id", UNSET))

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

        def _parse_modified_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                modified_at_type_0 = datetime.datetime.fromisoformat(data)

                return modified_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        modified_at = _parse_modified_at(d.pop("modified_at", UNSET))

        def _parse_internal_product_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        internal_product_id = _parse_internal_product_id(
            d.pop("internal_product_id", UNSET)
        )

        def _parse_active(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        active = _parse_active(d.pop("active", UNSET))

        def _parse_new(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        new = _parse_new(d.pop("new", UNSET))

        def _parse_one(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        one = _parse_one(d.pop("one", UNSET))

        def _parse_two_five(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        two_five = _parse_two_five(d.pop("two_five", UNSET))

        def _parse_five(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        five = _parse_five(d.pop("five", UNSET))

        def _parse_joint(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        joint = _parse_joint(d.pop("joint", UNSET))

        def _parse_piece(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        piece = _parse_piece(d.pop("piece", UNSET))

        default_price = cls(
            id=id,
            created_at=created_at,
            modified_at=modified_at,
            internal_product_id=internal_product_id,
            active=active,
            new=new,
            one=one,
            two_five=two_five,
            five=five,
            joint=joint,
            piece=piece,
        )

        default_price.additional_properties = d
        return default_price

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
