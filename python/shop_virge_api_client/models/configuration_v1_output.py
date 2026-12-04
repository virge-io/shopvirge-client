from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.configuration_contact import ConfigurationContact
    from ..models.configuration_languages import ConfigurationLanguages
    from ..models.configuration_legal import ConfigurationLegal
    from ..models.configuration_order_status_mails import ConfigurationOrderStatusMails
    from ..models.configuration_shipping_output import ConfigurationShippingOutput
    from ..models.toggles import Toggles


T = TypeVar("T", bound="ConfigurationV1Output")


@_attrs_define
class ConfigurationV1Output:
    """
    Attributes:
        short_shop_name (str):
        logo (str):
        main_banner (str):
        languages (ConfigurationLanguages):
        contact (ConfigurationContact):
        toggles (Toggles):
        alt1_banner (None | str | Unset):
        alt2_banner (None | str | Unset):
        gradient_percentage (int | Unset):  Default: 75.
        google_analytics_id (None | str | Unset):
        legal (ConfigurationLegal | None | Unset):
        shipping (ConfigurationShippingOutput | None | Unset):
        order_status_mails (ConfigurationOrderStatusMails | None | Unset):
    """

    short_shop_name: str
    logo: str
    main_banner: str
    languages: ConfigurationLanguages
    contact: ConfigurationContact
    toggles: Toggles
    alt1_banner: None | str | Unset = UNSET
    alt2_banner: None | str | Unset = UNSET
    gradient_percentage: int | Unset = 75
    google_analytics_id: None | str | Unset = UNSET
    legal: ConfigurationLegal | None | Unset = UNSET
    shipping: ConfigurationShippingOutput | None | Unset = UNSET
    order_status_mails: ConfigurationOrderStatusMails | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.configuration_legal import ConfigurationLegal
        from ..models.configuration_order_status_mails import (
            ConfigurationOrderStatusMails,
        )
        from ..models.configuration_shipping_output import ConfigurationShippingOutput

        short_shop_name = self.short_shop_name

        logo = self.logo

        main_banner = self.main_banner

        languages = self.languages.to_dict()

        contact = self.contact.to_dict()

        toggles = self.toggles.to_dict()

        alt1_banner: None | str | Unset
        if isinstance(self.alt1_banner, Unset):
            alt1_banner = UNSET
        else:
            alt1_banner = self.alt1_banner

        alt2_banner: None | str | Unset
        if isinstance(self.alt2_banner, Unset):
            alt2_banner = UNSET
        else:
            alt2_banner = self.alt2_banner

        gradient_percentage = self.gradient_percentage

        google_analytics_id: None | str | Unset
        if isinstance(self.google_analytics_id, Unset):
            google_analytics_id = UNSET
        else:
            google_analytics_id = self.google_analytics_id

        legal: dict[str, Any] | None | Unset
        if isinstance(self.legal, Unset):
            legal = UNSET
        elif isinstance(self.legal, ConfigurationLegal):
            legal = self.legal.to_dict()
        else:
            legal = self.legal

        shipping: dict[str, Any] | None | Unset
        if isinstance(self.shipping, Unset):
            shipping = UNSET
        elif isinstance(self.shipping, ConfigurationShippingOutput):
            shipping = self.shipping.to_dict()
        else:
            shipping = self.shipping

        order_status_mails: dict[str, Any] | None | Unset
        if isinstance(self.order_status_mails, Unset):
            order_status_mails = UNSET
        elif isinstance(self.order_status_mails, ConfigurationOrderStatusMails):
            order_status_mails = self.order_status_mails.to_dict()
        else:
            order_status_mails = self.order_status_mails

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "short_shop_name": short_shop_name,
                "logo": logo,
                "main_banner": main_banner,
                "languages": languages,
                "contact": contact,
                "toggles": toggles,
            }
        )
        if alt1_banner is not UNSET:
            field_dict["alt1_banner"] = alt1_banner
        if alt2_banner is not UNSET:
            field_dict["alt2_banner"] = alt2_banner
        if gradient_percentage is not UNSET:
            field_dict["gradient_percentage"] = gradient_percentage
        if google_analytics_id is not UNSET:
            field_dict["google_analytics_id"] = google_analytics_id
        if legal is not UNSET:
            field_dict["legal"] = legal
        if shipping is not UNSET:
            field_dict["shipping"] = shipping
        if order_status_mails is not UNSET:
            field_dict["order_status_mails"] = order_status_mails

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.configuration_contact import ConfigurationContact
        from ..models.configuration_languages import ConfigurationLanguages
        from ..models.configuration_legal import ConfigurationLegal
        from ..models.configuration_order_status_mails import (
            ConfigurationOrderStatusMails,
        )
        from ..models.configuration_shipping_output import ConfigurationShippingOutput
        from ..models.toggles import Toggles

        d = dict(src_dict)
        short_shop_name = d.pop("short_shop_name")

        logo = d.pop("logo")

        main_banner = d.pop("main_banner")

        languages = ConfigurationLanguages.from_dict(d.pop("languages"))

        contact = ConfigurationContact.from_dict(d.pop("contact"))

        toggles = Toggles.from_dict(d.pop("toggles"))

        def _parse_alt1_banner(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        alt1_banner = _parse_alt1_banner(d.pop("alt1_banner", UNSET))

        def _parse_alt2_banner(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        alt2_banner = _parse_alt2_banner(d.pop("alt2_banner", UNSET))

        gradient_percentage = d.pop("gradient_percentage", UNSET)

        def _parse_google_analytics_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        google_analytics_id = _parse_google_analytics_id(
            d.pop("google_analytics_id", UNSET)
        )

        def _parse_legal(data: object) -> ConfigurationLegal | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                legal_type_0 = ConfigurationLegal.from_dict(data)

                return legal_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ConfigurationLegal | None | Unset, data)

        legal = _parse_legal(d.pop("legal", UNSET))

        def _parse_shipping(data: object) -> ConfigurationShippingOutput | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                shipping_type_0 = ConfigurationShippingOutput.from_dict(data)

                return shipping_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ConfigurationShippingOutput | None | Unset, data)

        shipping = _parse_shipping(d.pop("shipping", UNSET))

        def _parse_order_status_mails(
            data: object,
        ) -> ConfigurationOrderStatusMails | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                order_status_mails_type_0 = ConfigurationOrderStatusMails.from_dict(
                    data
                )

                return order_status_mails_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ConfigurationOrderStatusMails | None | Unset, data)

        order_status_mails = _parse_order_status_mails(
            d.pop("order_status_mails", UNSET)
        )

        configuration_v1_output = cls(
            short_shop_name=short_shop_name,
            logo=logo,
            main_banner=main_banner,
            languages=languages,
            contact=contact,
            toggles=toggles,
            alt1_banner=alt1_banner,
            alt2_banner=alt2_banner,
            gradient_percentage=gradient_percentage,
            google_analytics_id=google_analytics_id,
            legal=legal,
            shipping=shipping,
            order_status_mails=order_status_mails,
        )

        configuration_v1_output.additional_properties = d
        return configuration_v1_output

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
