from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="ConfigurationLanguageFieldMenuItems")


@_attrs_define
class ConfigurationLanguageFieldMenuItems:
    """
    Attributes:
        about (str):
        cart (str):
        checkout (str):
        products (str):
        contact (str):
        policies (str):
        terms (str):
        privacy_policy (str):
        return_policy (str):
        website (str):
        phone (str):
        email (str):
        address (str):
    """

    about: str
    cart: str
    checkout: str
    products: str
    contact: str
    policies: str
    terms: str
    privacy_policy: str
    return_policy: str
    website: str
    phone: str
    email: str
    address: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        about = self.about

        cart = self.cart

        checkout = self.checkout

        products = self.products

        contact = self.contact

        policies = self.policies

        terms = self.terms

        privacy_policy = self.privacy_policy

        return_policy = self.return_policy

        website = self.website

        phone = self.phone

        email = self.email

        address = self.address

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "about": about,
                "cart": cart,
                "checkout": checkout,
                "products": products,
                "contact": contact,
                "policies": policies,
                "terms": terms,
                "privacy_policy": privacy_policy,
                "return_policy": return_policy,
                "website": website,
                "phone": phone,
                "email": email,
                "address": address,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        about = d.pop("about")

        cart = d.pop("cart")

        checkout = d.pop("checkout")

        products = d.pop("products")

        contact = d.pop("contact")

        policies = d.pop("policies")

        terms = d.pop("terms")

        privacy_policy = d.pop("privacy_policy")

        return_policy = d.pop("return_policy")

        website = d.pop("website")

        phone = d.pop("phone")

        email = d.pop("email")

        address = d.pop("address")

        configuration_language_field_menu_items = cls(
            about=about,
            cart=cart,
            checkout=checkout,
            products=products,
            contact=contact,
            policies=policies,
            terms=terms,
            privacy_policy=privacy_policy,
            return_policy=return_policy,
            website=website,
            phone=phone,
            email=email,
            address=address,
        )

        configuration_language_field_menu_items.additional_properties = d
        return configuration_language_field_menu_items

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
