from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.configuration_v1_output import ConfigurationV1Output
    from ..models.shop_type import ShopType


T = TypeVar("T", bound="ShopConfig")


@_attrs_define
class ShopConfig:
    """
    Attributes:
        config (ConfigurationV1Output):
        config_version (int):
        shop_type (ShopType):
        stripe_public_key (None | str):
    """

    config: ConfigurationV1Output
    config_version: int
    shop_type: ShopType
    stripe_public_key: None | str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        config = self.config.to_dict()

        config_version = self.config_version

        shop_type = self.shop_type.to_dict()

        stripe_public_key: None | str
        stripe_public_key = self.stripe_public_key

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "config": config,
                "config_version": config_version,
                "shop_type": shop_type,
                "stripe_public_key": stripe_public_key,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.configuration_v1_output import ConfigurationV1Output
        from ..models.shop_type import ShopType

        d = dict(src_dict)
        config = ConfigurationV1Output.from_dict(d.pop("config"))

        config_version = d.pop("config_version")

        shop_type = ShopType.from_dict(d.pop("shop_type"))

        def _parse_stripe_public_key(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        stripe_public_key = _parse_stripe_public_key(d.pop("stripe_public_key"))

        shop_config = cls(
            config=config,
            config_version=config_version,
            shop_type=shop_type,
            stripe_public_key=stripe_public_key,
        )

        shop_config.additional_properties = d
        return shop_config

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
