from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ProductResponse")


@_attrs_define
class ProductResponse:
    """
    Attributes:
        id (str):
        category (str):
        category_order_number (int):
        order_number (int):
        name (str):
        description_short (str):
        description (str):
        tax_category (str):
        tax_percentage (float):
        max_one (bool):
        shippable (bool):
        featured (bool):
        new_product (bool):
        short_id (None | str | Unset):
        sku (None | str | Unset):
        category_image (None | str | Unset):
        stock (int | None | Unset):
        tags (list[str] | Unset):
        price (float | None | Unset):
        recurring_price_monthly (float | None | Unset):
        recurring_price_yearly (float | None | Unset):
        attributes (list[str] | Unset):
        digital (None | str | Unset):
        discounted_price (float | None | Unset):
        discounted_from (datetime.datetime | None | Unset):
        discounted_to (datetime.datetime | None | Unset):
        image_1 (None | str | Unset):
        image_2 (None | str | Unset):
        image_3 (None | str | Unset):
        image_4 (None | str | Unset):
        image_5 (None | str | Unset):
        image_6 (None | str | Unset):
    """

    id: str
    category: str
    category_order_number: int
    order_number: int
    name: str
    description_short: str
    description: str
    tax_category: str
    tax_percentage: float
    max_one: bool
    shippable: bool
    featured: bool
    new_product: bool
    short_id: None | str | Unset = UNSET
    sku: None | str | Unset = UNSET
    category_image: None | str | Unset = UNSET
    stock: int | None | Unset = UNSET
    tags: list[str] | Unset = UNSET
    price: float | None | Unset = UNSET
    recurring_price_monthly: float | None | Unset = UNSET
    recurring_price_yearly: float | None | Unset = UNSET
    attributes: list[str] | Unset = UNSET
    digital: None | str | Unset = UNSET
    discounted_price: float | None | Unset = UNSET
    discounted_from: datetime.datetime | None | Unset = UNSET
    discounted_to: datetime.datetime | None | Unset = UNSET
    image_1: None | str | Unset = UNSET
    image_2: None | str | Unset = UNSET
    image_3: None | str | Unset = UNSET
    image_4: None | str | Unset = UNSET
    image_5: None | str | Unset = UNSET
    image_6: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        category = self.category

        category_order_number = self.category_order_number

        order_number = self.order_number

        name = self.name

        description_short = self.description_short

        description = self.description

        tax_category = self.tax_category

        tax_percentage = self.tax_percentage

        max_one = self.max_one

        shippable = self.shippable

        featured = self.featured

        new_product = self.new_product

        short_id: None | str | Unset
        if isinstance(self.short_id, Unset):
            short_id = UNSET
        else:
            short_id = self.short_id

        sku: None | str | Unset
        if isinstance(self.sku, Unset):
            sku = UNSET
        else:
            sku = self.sku

        category_image: None | str | Unset
        if isinstance(self.category_image, Unset):
            category_image = UNSET
        else:
            category_image = self.category_image

        stock: int | None | Unset
        if isinstance(self.stock, Unset):
            stock = UNSET
        else:
            stock = self.stock

        tags: list[str] | Unset = UNSET
        if not isinstance(self.tags, Unset):
            tags = self.tags

        price: float | None | Unset
        if isinstance(self.price, Unset):
            price = UNSET
        else:
            price = self.price

        recurring_price_monthly: float | None | Unset
        if isinstance(self.recurring_price_monthly, Unset):
            recurring_price_monthly = UNSET
        else:
            recurring_price_monthly = self.recurring_price_monthly

        recurring_price_yearly: float | None | Unset
        if isinstance(self.recurring_price_yearly, Unset):
            recurring_price_yearly = UNSET
        else:
            recurring_price_yearly = self.recurring_price_yearly

        attributes: list[str] | Unset = UNSET
        if not isinstance(self.attributes, Unset):
            attributes = self.attributes

        digital: None | str | Unset
        if isinstance(self.digital, Unset):
            digital = UNSET
        else:
            digital = self.digital

        discounted_price: float | None | Unset
        if isinstance(self.discounted_price, Unset):
            discounted_price = UNSET
        else:
            discounted_price = self.discounted_price

        discounted_from: None | str | Unset
        if isinstance(self.discounted_from, Unset):
            discounted_from = UNSET
        elif isinstance(self.discounted_from, datetime.datetime):
            discounted_from = self.discounted_from.isoformat()
        else:
            discounted_from = self.discounted_from

        discounted_to: None | str | Unset
        if isinstance(self.discounted_to, Unset):
            discounted_to = UNSET
        elif isinstance(self.discounted_to, datetime.datetime):
            discounted_to = self.discounted_to.isoformat()
        else:
            discounted_to = self.discounted_to

        image_1: None | str | Unset
        if isinstance(self.image_1, Unset):
            image_1 = UNSET
        else:
            image_1 = self.image_1

        image_2: None | str | Unset
        if isinstance(self.image_2, Unset):
            image_2 = UNSET
        else:
            image_2 = self.image_2

        image_3: None | str | Unset
        if isinstance(self.image_3, Unset):
            image_3 = UNSET
        else:
            image_3 = self.image_3

        image_4: None | str | Unset
        if isinstance(self.image_4, Unset):
            image_4 = UNSET
        else:
            image_4 = self.image_4

        image_5: None | str | Unset
        if isinstance(self.image_5, Unset):
            image_5 = UNSET
        else:
            image_5 = self.image_5

        image_6: None | str | Unset
        if isinstance(self.image_6, Unset):
            image_6 = UNSET
        else:
            image_6 = self.image_6

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "category": category,
                "category_order_number": category_order_number,
                "order_number": order_number,
                "name": name,
                "description_short": description_short,
                "description": description,
                "tax_category": tax_category,
                "tax_percentage": tax_percentage,
                "max_one": max_one,
                "shippable": shippable,
                "featured": featured,
                "new_product": new_product,
            }
        )
        if short_id is not UNSET:
            field_dict["short_id"] = short_id
        if sku is not UNSET:
            field_dict["sku"] = sku
        if category_image is not UNSET:
            field_dict["category_image"] = category_image
        if stock is not UNSET:
            field_dict["stock"] = stock
        if tags is not UNSET:
            field_dict["tags"] = tags
        if price is not UNSET:
            field_dict["price"] = price
        if recurring_price_monthly is not UNSET:
            field_dict["recurring_price_monthly"] = recurring_price_monthly
        if recurring_price_yearly is not UNSET:
            field_dict["recurring_price_yearly"] = recurring_price_yearly
        if attributes is not UNSET:
            field_dict["attributes"] = attributes
        if digital is not UNSET:
            field_dict["digital"] = digital
        if discounted_price is not UNSET:
            field_dict["discounted_price"] = discounted_price
        if discounted_from is not UNSET:
            field_dict["discounted_from"] = discounted_from
        if discounted_to is not UNSET:
            field_dict["discounted_to"] = discounted_to
        if image_1 is not UNSET:
            field_dict["image_1"] = image_1
        if image_2 is not UNSET:
            field_dict["image_2"] = image_2
        if image_3 is not UNSET:
            field_dict["image_3"] = image_3
        if image_4 is not UNSET:
            field_dict["image_4"] = image_4
        if image_5 is not UNSET:
            field_dict["image_5"] = image_5
        if image_6 is not UNSET:
            field_dict["image_6"] = image_6

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        id = d.pop("id")

        category = d.pop("category")

        category_order_number = d.pop("category_order_number")

        order_number = d.pop("order_number")

        name = d.pop("name")

        description_short = d.pop("description_short")

        description = d.pop("description")

        tax_category = d.pop("tax_category")

        tax_percentage = d.pop("tax_percentage")

        max_one = d.pop("max_one")

        shippable = d.pop("shippable")

        featured = d.pop("featured")

        new_product = d.pop("new_product")

        def _parse_short_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        short_id = _parse_short_id(d.pop("short_id", UNSET))

        def _parse_sku(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sku = _parse_sku(d.pop("sku", UNSET))

        def _parse_category_image(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        category_image = _parse_category_image(d.pop("category_image", UNSET))

        def _parse_stock(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        stock = _parse_stock(d.pop("stock", UNSET))

        tags = cast(list[str], d.pop("tags", UNSET))

        def _parse_price(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        price = _parse_price(d.pop("price", UNSET))

        def _parse_recurring_price_monthly(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        recurring_price_monthly = _parse_recurring_price_monthly(
            d.pop("recurring_price_monthly", UNSET)
        )

        def _parse_recurring_price_yearly(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        recurring_price_yearly = _parse_recurring_price_yearly(
            d.pop("recurring_price_yearly", UNSET)
        )

        attributes = cast(list[str], d.pop("attributes", UNSET))

        def _parse_digital(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        digital = _parse_digital(d.pop("digital", UNSET))

        def _parse_discounted_price(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        discounted_price = _parse_discounted_price(d.pop("discounted_price", UNSET))

        def _parse_discounted_from(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                discounted_from_type_0 = datetime.datetime.fromisoformat(data)

                return discounted_from_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        discounted_from = _parse_discounted_from(d.pop("discounted_from", UNSET))

        def _parse_discounted_to(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                discounted_to_type_0 = datetime.datetime.fromisoformat(data)

                return discounted_to_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        discounted_to = _parse_discounted_to(d.pop("discounted_to", UNSET))

        def _parse_image_1(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        image_1 = _parse_image_1(d.pop("image_1", UNSET))

        def _parse_image_2(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        image_2 = _parse_image_2(d.pop("image_2", UNSET))

        def _parse_image_3(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        image_3 = _parse_image_3(d.pop("image_3", UNSET))

        def _parse_image_4(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        image_4 = _parse_image_4(d.pop("image_4", UNSET))

        def _parse_image_5(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        image_5 = _parse_image_5(d.pop("image_5", UNSET))

        def _parse_image_6(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        image_6 = _parse_image_6(d.pop("image_6", UNSET))

        product_response = cls(
            id=id,
            category=category,
            category_order_number=category_order_number,
            order_number=order_number,
            name=name,
            description_short=description_short,
            description=description,
            tax_category=tax_category,
            tax_percentage=tax_percentage,
            max_one=max_one,
            shippable=shippable,
            featured=featured,
            new_product=new_product,
            short_id=short_id,
            sku=sku,
            category_image=category_image,
            stock=stock,
            tags=tags,
            price=price,
            recurring_price_monthly=recurring_price_monthly,
            recurring_price_yearly=recurring_price_yearly,
            attributes=attributes,
            digital=digital,
            discounted_price=discounted_price,
            discounted_from=discounted_from,
            discounted_to=discounted_to,
            image_1=image_1,
            image_2=image_2,
            image_3=image_3,
            image_4=image_4,
            image_5=image_5,
            image_6=image_6,
        )

        product_response.additional_properties = d
        return product_response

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
