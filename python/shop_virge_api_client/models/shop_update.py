from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ShopUpdate")


@_attrs_define
class ShopUpdate:
    """
    Attributes:
        name (str):
        description (str):
        vat_standard (float | str):
        vat_lower_1 (float | str):
        vat_lower_2 (float | str):
        vat_lower_3 (float | str):
        vat_special (float | str):
        vat_zero (float | str):
        modified_at (datetime.datetime | None):
        internal_url (None | str | Unset):
        external_url (None | str | Unset):
        allowed_ips (list[str] | None | Unset):
    """

    name: str
    description: str
    vat_standard: float | str
    vat_lower_1: float | str
    vat_lower_2: float | str
    vat_lower_3: float | str
    vat_special: float | str
    vat_zero: float | str
    modified_at: datetime.datetime | None
    internal_url: None | str | Unset = UNSET
    external_url: None | str | Unset = UNSET
    allowed_ips: list[str] | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        description = self.description

        vat_standard: float | str
        vat_standard = self.vat_standard

        vat_lower_1: float | str
        vat_lower_1 = self.vat_lower_1

        vat_lower_2: float | str
        vat_lower_2 = self.vat_lower_2

        vat_lower_3: float | str
        vat_lower_3 = self.vat_lower_3

        vat_special: float | str
        vat_special = self.vat_special

        vat_zero: float | str
        vat_zero = self.vat_zero

        modified_at: None | str
        if isinstance(self.modified_at, datetime.datetime):
            modified_at = self.modified_at.isoformat()
        else:
            modified_at = self.modified_at

        internal_url: None | str | Unset
        if isinstance(self.internal_url, Unset):
            internal_url = UNSET
        else:
            internal_url = self.internal_url

        external_url: None | str | Unset
        if isinstance(self.external_url, Unset):
            external_url = UNSET
        else:
            external_url = self.external_url

        allowed_ips: list[str] | None | Unset
        if isinstance(self.allowed_ips, Unset):
            allowed_ips = UNSET
        elif isinstance(self.allowed_ips, list):
            allowed_ips = self.allowed_ips

        else:
            allowed_ips = self.allowed_ips

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "name": name,
                "description": description,
                "vat_standard": vat_standard,
                "vat_lower_1": vat_lower_1,
                "vat_lower_2": vat_lower_2,
                "vat_lower_3": vat_lower_3,
                "vat_special": vat_special,
                "vat_zero": vat_zero,
                "modified_at": modified_at,
            }
        )
        if internal_url is not UNSET:
            field_dict["internal_url"] = internal_url
        if external_url is not UNSET:
            field_dict["external_url"] = external_url
        if allowed_ips is not UNSET:
            field_dict["allowed_ips"] = allowed_ips

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        name = d.pop("name")

        description = d.pop("description")

        def _parse_vat_standard(data: object) -> float | str:
            return cast(float | str, data)

        vat_standard = _parse_vat_standard(d.pop("vat_standard"))

        def _parse_vat_lower_1(data: object) -> float | str:
            return cast(float | str, data)

        vat_lower_1 = _parse_vat_lower_1(d.pop("vat_lower_1"))

        def _parse_vat_lower_2(data: object) -> float | str:
            return cast(float | str, data)

        vat_lower_2 = _parse_vat_lower_2(d.pop("vat_lower_2"))

        def _parse_vat_lower_3(data: object) -> float | str:
            return cast(float | str, data)

        vat_lower_3 = _parse_vat_lower_3(d.pop("vat_lower_3"))

        def _parse_vat_special(data: object) -> float | str:
            return cast(float | str, data)

        vat_special = _parse_vat_special(d.pop("vat_special"))

        def _parse_vat_zero(data: object) -> float | str:
            return cast(float | str, data)

        vat_zero = _parse_vat_zero(d.pop("vat_zero"))

        def _parse_modified_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                modified_at_type_0 = datetime.datetime.fromisoformat(data)

                return modified_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        modified_at = _parse_modified_at(d.pop("modified_at"))

        def _parse_internal_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        internal_url = _parse_internal_url(d.pop("internal_url", UNSET))

        def _parse_external_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        external_url = _parse_external_url(d.pop("external_url", UNSET))

        def _parse_allowed_ips(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                allowed_ips_type_0 = cast(list[str], data)

                return allowed_ips_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        allowed_ips = _parse_allowed_ips(d.pop("allowed_ips", UNSET))

        shop_update = cls(
            name=name,
            description=description,
            vat_standard=vat_standard,
            vat_lower_1=vat_lower_1,
            vat_lower_2=vat_lower_2,
            vat_lower_3=vat_lower_3,
            vat_special=vat_special,
            vat_zero=vat_zero,
            modified_at=modified_at,
            internal_url=internal_url,
            external_url=external_url,
            allowed_ips=allowed_ips,
        )

        shop_update.additional_properties = d
        return shop_update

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
