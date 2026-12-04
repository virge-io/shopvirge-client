from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ConfigurationContact")


@_attrs_define
class ConfigurationContact:
    """
    Attributes:
        company (str):
        phone (str):
        email (str):
        address (str):
        zip_code (str):
        city (str):
        website (None | str | Unset):
        twitter (None | str | Unset):
        facebook (None | str | Unset):
        instagram (None | str | Unset):
        linkedin (None | str | Unset):
        tiktok (None | str | Unset):
    """

    company: str
    phone: str
    email: str
    address: str
    zip_code: str
    city: str
    website: None | str | Unset = UNSET
    twitter: None | str | Unset = UNSET
    facebook: None | str | Unset = UNSET
    instagram: None | str | Unset = UNSET
    linkedin: None | str | Unset = UNSET
    tiktok: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        company = self.company

        phone = self.phone

        email = self.email

        address = self.address

        zip_code = self.zip_code

        city = self.city

        website: None | str | Unset
        if isinstance(self.website, Unset):
            website = UNSET
        else:
            website = self.website

        twitter: None | str | Unset
        if isinstance(self.twitter, Unset):
            twitter = UNSET
        else:
            twitter = self.twitter

        facebook: None | str | Unset
        if isinstance(self.facebook, Unset):
            facebook = UNSET
        else:
            facebook = self.facebook

        instagram: None | str | Unset
        if isinstance(self.instagram, Unset):
            instagram = UNSET
        else:
            instagram = self.instagram

        linkedin: None | str | Unset
        if isinstance(self.linkedin, Unset):
            linkedin = UNSET
        else:
            linkedin = self.linkedin

        tiktok: None | str | Unset
        if isinstance(self.tiktok, Unset):
            tiktok = UNSET
        else:
            tiktok = self.tiktok

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "company": company,
                "phone": phone,
                "email": email,
                "address": address,
                "zip_code": zip_code,
                "city": city,
            }
        )
        if website is not UNSET:
            field_dict["website"] = website
        if twitter is not UNSET:
            field_dict["twitter"] = twitter
        if facebook is not UNSET:
            field_dict["facebook"] = facebook
        if instagram is not UNSET:
            field_dict["instagram"] = instagram
        if linkedin is not UNSET:
            field_dict["linkedin"] = linkedin
        if tiktok is not UNSET:
            field_dict["tiktok"] = tiktok

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        company = d.pop("company")

        phone = d.pop("phone")

        email = d.pop("email")

        address = d.pop("address")

        zip_code = d.pop("zip_code")

        city = d.pop("city")

        def _parse_website(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        website = _parse_website(d.pop("website", UNSET))

        def _parse_twitter(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        twitter = _parse_twitter(d.pop("twitter", UNSET))

        def _parse_facebook(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        facebook = _parse_facebook(d.pop("facebook", UNSET))

        def _parse_instagram(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        instagram = _parse_instagram(d.pop("instagram", UNSET))

        def _parse_linkedin(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        linkedin = _parse_linkedin(d.pop("linkedin", UNSET))

        def _parse_tiktok(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        tiktok = _parse_tiktok(d.pop("tiktok", UNSET))

        configuration_contact = cls(
            company=company,
            phone=phone,
            email=email,
            address=address,
            zip_code=zip_code,
            city=city,
            website=website,
            twitter=twitter,
            facebook=facebook,
            instagram=instagram,
            linkedin=linkedin,
            tiktok=tiktok,
        )

        configuration_contact.additional_properties = d
        return configuration_contact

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
