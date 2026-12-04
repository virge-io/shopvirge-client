from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ConfigurationOrderStatusMails")


@_attrs_define
class ConfigurationOrderStatusMails:
    """
    Attributes:
        owner_notification_enabled (bool | Unset):  Default: True.
        owner_notification_email (None | str | Unset):
        copy_enabled (bool | Unset):  Default: False.
        copy_email (None | str | Unset):
    """

    owner_notification_enabled: bool | Unset = True
    owner_notification_email: None | str | Unset = UNSET
    copy_enabled: bool | Unset = False
    copy_email: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        owner_notification_enabled = self.owner_notification_enabled

        owner_notification_email: None | str | Unset
        if isinstance(self.owner_notification_email, Unset):
            owner_notification_email = UNSET
        else:
            owner_notification_email = self.owner_notification_email

        copy_enabled = self.copy_enabled

        copy_email: None | str | Unset
        if isinstance(self.copy_email, Unset):
            copy_email = UNSET
        else:
            copy_email = self.copy_email

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if owner_notification_enabled is not UNSET:
            field_dict["owner_notification_enabled"] = owner_notification_enabled
        if owner_notification_email is not UNSET:
            field_dict["owner_notification_email"] = owner_notification_email
        if copy_enabled is not UNSET:
            field_dict["copy_enabled"] = copy_enabled
        if copy_email is not UNSET:
            field_dict["copy_email"] = copy_email

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        owner_notification_enabled = d.pop("owner_notification_enabled", UNSET)

        def _parse_owner_notification_email(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        owner_notification_email = _parse_owner_notification_email(
            d.pop("owner_notification_email", UNSET)
        )

        copy_enabled = d.pop("copy_enabled", UNSET)

        def _parse_copy_email(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        copy_email = _parse_copy_email(d.pop("copy_email", UNSET))

        configuration_order_status_mails = cls(
            owner_notification_enabled=owner_notification_enabled,
            owner_notification_email=owner_notification_email,
            copy_enabled=copy_enabled,
            copy_email=copy_email,
        )

        configuration_order_status_mails.additional_properties = d
        return configuration_order_status_mails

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
