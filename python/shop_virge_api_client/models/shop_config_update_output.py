from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.configuration_v1_output import ConfigurationV1Output


T = TypeVar("T", bound="ShopConfigUpdateOutput")


@_attrs_define
class ShopConfigUpdateOutput:
    """
    Attributes:
        config (ConfigurationV1Output):
        config_version (int):
    """

    config: ConfigurationV1Output
    config_version: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        config = self.config.to_dict()

        config_version = self.config_version

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "config": config,
                "config_version": config_version,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.configuration_v1_output import ConfigurationV1Output

        d = dict(src_dict)
        config = ConfigurationV1Output.from_dict(d.pop("config"))

        config_version = d.pop("config_version")

        shop_config_update_output = cls(
            config=config,
            config_version=config_version,
        )

        shop_config_update_output.additional_properties = d
        return shop_config_update_output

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
