from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.shop_type_name import ShopTypeName
from ..types import UNSET, Unset

T = TypeVar("T", bound="ShopTypeUpdate")


@_attrs_define
class ShopTypeUpdate:
    """Body of the admin shop-type route; its own name keeps ``ShopType`` an output-only schema.

    Attributes:
        max_languages (float):
        max_products (float):
        stripe_access (bool):
        trial_mode (bool):
        name (ShopTypeName):
        trial_started (datetime.datetime | None | Unset):
    """

    max_languages: float
    max_products: float
    stripe_access: bool
    trial_mode: bool
    name: ShopTypeName
    trial_started: datetime.datetime | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        max_languages = self.max_languages

        max_products = self.max_products

        stripe_access = self.stripe_access

        trial_mode = self.trial_mode

        name = self.name.value

        trial_started: None | str | Unset
        if isinstance(self.trial_started, Unset):
            trial_started = UNSET
        elif isinstance(self.trial_started, datetime.datetime):
            trial_started = self.trial_started.isoformat()
        else:
            trial_started = self.trial_started

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "max_languages": max_languages,
                "max_products": max_products,
                "stripe_access": stripe_access,
                "trial_mode": trial_mode,
                "name": name,
            }
        )
        if trial_started is not UNSET:
            field_dict["trial_started"] = trial_started

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        max_languages = d.pop("max_languages")

        max_products = d.pop("max_products")

        stripe_access = d.pop("stripe_access")

        trial_mode = d.pop("trial_mode")

        name = ShopTypeName(d.pop("name"))

        def _parse_trial_started(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                trial_started_type_0 = datetime.datetime.fromisoformat(data)

                return trial_started_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        trial_started = _parse_trial_started(d.pop("trial_started", UNSET))

        shop_type_update = cls(
            max_languages=max_languages,
            max_products=max_products,
            stripe_access=stripe_access,
            trial_mode=trial_mode,
            name=name,
            trial_started=trial_started,
        )

        shop_type_update.additional_properties = d
        return shop_type_update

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
