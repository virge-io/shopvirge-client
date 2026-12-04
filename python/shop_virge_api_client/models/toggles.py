from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="Toggles")


@_attrs_define
class Toggles:
    """
    Attributes:
        show_new_products (bool | Unset):  Default: True.
        show_featured_products (bool | Unset):  Default: True.
        show_categories (bool | Unset):  Default: True.
        show_shop_name (bool | Unset):  Default: True.
        show_nav_categories (bool | Unset):  Default: False.
        language_alt1_enabled (bool | Unset):  Default: False.
        language_alt2_enabled (bool | Unset):  Default: False.
        product_call_to_action_enabled (bool | Unset):  Default: False.
        enable_stock_on_products (bool | Unset):  Default: False.
        enable_attributes_for_categories (bool | Unset):  Default: False.
        force_unique_product_names (bool | Unset):  Default: False.
    """

    show_new_products: bool | Unset = True
    show_featured_products: bool | Unset = True
    show_categories: bool | Unset = True
    show_shop_name: bool | Unset = True
    show_nav_categories: bool | Unset = False
    language_alt1_enabled: bool | Unset = False
    language_alt2_enabled: bool | Unset = False
    product_call_to_action_enabled: bool | Unset = False
    enable_stock_on_products: bool | Unset = False
    enable_attributes_for_categories: bool | Unset = False
    force_unique_product_names: bool | Unset = False
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        show_new_products = self.show_new_products

        show_featured_products = self.show_featured_products

        show_categories = self.show_categories

        show_shop_name = self.show_shop_name

        show_nav_categories = self.show_nav_categories

        language_alt1_enabled = self.language_alt1_enabled

        language_alt2_enabled = self.language_alt2_enabled

        product_call_to_action_enabled = self.product_call_to_action_enabled

        enable_stock_on_products = self.enable_stock_on_products

        enable_attributes_for_categories = self.enable_attributes_for_categories

        force_unique_product_names = self.force_unique_product_names

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if show_new_products is not UNSET:
            field_dict["show_new_products"] = show_new_products
        if show_featured_products is not UNSET:
            field_dict["show_featured_products"] = show_featured_products
        if show_categories is not UNSET:
            field_dict["show_categories"] = show_categories
        if show_shop_name is not UNSET:
            field_dict["show_shop_name"] = show_shop_name
        if show_nav_categories is not UNSET:
            field_dict["show_nav_categories"] = show_nav_categories
        if language_alt1_enabled is not UNSET:
            field_dict["language_alt1_enabled"] = language_alt1_enabled
        if language_alt2_enabled is not UNSET:
            field_dict["language_alt2_enabled"] = language_alt2_enabled
        if product_call_to_action_enabled is not UNSET:
            field_dict["product_call_to_action_enabled"] = (
                product_call_to_action_enabled
            )
        if enable_stock_on_products is not UNSET:
            field_dict["enable_stock_on_products"] = enable_stock_on_products
        if enable_attributes_for_categories is not UNSET:
            field_dict["enable_attributes_for_categories"] = (
                enable_attributes_for_categories
            )
        if force_unique_product_names is not UNSET:
            field_dict["force_unique_product_names"] = force_unique_product_names

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        show_new_products = d.pop("show_new_products", UNSET)

        show_featured_products = d.pop("show_featured_products", UNSET)

        show_categories = d.pop("show_categories", UNSET)

        show_shop_name = d.pop("show_shop_name", UNSET)

        show_nav_categories = d.pop("show_nav_categories", UNSET)

        language_alt1_enabled = d.pop("language_alt1_enabled", UNSET)

        language_alt2_enabled = d.pop("language_alt2_enabled", UNSET)

        product_call_to_action_enabled = d.pop("product_call_to_action_enabled", UNSET)

        enable_stock_on_products = d.pop("enable_stock_on_products", UNSET)

        enable_attributes_for_categories = d.pop(
            "enable_attributes_for_categories", UNSET
        )

        force_unique_product_names = d.pop("force_unique_product_names", UNSET)

        toggles = cls(
            show_new_products=show_new_products,
            show_featured_products=show_featured_products,
            show_categories=show_categories,
            show_shop_name=show_shop_name,
            show_nav_categories=show_nav_categories,
            language_alt1_enabled=language_alt1_enabled,
            language_alt2_enabled=language_alt2_enabled,
            product_call_to_action_enabled=product_call_to_action_enabled,
            enable_stock_on_products=enable_stock_on_products,
            enable_attributes_for_categories=enable_attributes_for_categories,
            force_unique_product_names=force_unique_product_names,
        )

        toggles.additional_properties = d
        return toggles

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
