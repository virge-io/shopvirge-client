from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.product_translation_base import ProductTranslationBase
    from ..models.product_with_details_and_prices_image_1_type_0 import (
        ProductWithDetailsAndPricesImage1Type0,
    )
    from ..models.product_with_details_and_prices_image_2_type_0 import (
        ProductWithDetailsAndPricesImage2Type0,
    )
    from ..models.product_with_details_and_prices_image_3_type_0 import (
        ProductWithDetailsAndPricesImage3Type0,
    )
    from ..models.product_with_details_and_prices_image_4_type_0 import (
        ProductWithDetailsAndPricesImage4Type0,
    )
    from ..models.product_with_details_and_prices_image_5_type_0 import (
        ProductWithDetailsAndPricesImage5Type0,
    )
    from ..models.product_with_details_and_prices_image_6_type_0 import (
        ProductWithDetailsAndPricesImage6Type0,
    )
    from ..models.product_with_details_and_prices_prices_item import (
        ProductWithDetailsAndPricesPricesItem,
    )


T = TypeVar("T", bound="ProductWithDetailsAndPrices")


@_attrs_define
class ProductWithDetailsAndPrices:
    """
    Attributes:
        shop_id (UUID):
        max_one (bool):
        shippable (bool):
        featured (bool):
        new_product (bool):
        tax_category (str):
        translation (ProductTranslationBase):
        id (UUID):
        category_id (None | Unset | UUID):
        price (float | None | Unset): Unit price excluding VAT. Gross = price * (1 + tax_category rate).
        recurring_price_monthly (float | None | Unset):
        recurring_price_yearly (float | None | Unset):
        digital (None | str | Unset):
        discounted_price (float | None | Unset):
        discounted_from (datetime.datetime | None | Unset):
        discounted_to (datetime.datetime | None | Unset):
        order_number (int | None | Unset):
        stock (int | None | Unset):  Default: 1.
        sku (None | str | Unset):
        image_1 (None | ProductWithDetailsAndPricesImage1Type0 | str | Unset):
        image_2 (None | ProductWithDetailsAndPricesImage2Type0 | str | Unset):
        image_3 (None | ProductWithDetailsAndPricesImage3Type0 | str | Unset):
        image_4 (None | ProductWithDetailsAndPricesImage4Type0 | str | Unset):
        image_5 (None | ProductWithDetailsAndPricesImage5Type0 | str | Unset):
        image_6 (None | ProductWithDetailsAndPricesImage6Type0 | str | Unset):
        short_id (None | str | Unset):
        modified_at (datetime.datetime | None | Unset):
        approved_at (datetime.datetime | None | Unset):
        images_amount (int | Unset):  Default: 0.
        prices (list[ProductWithDetailsAndPricesPricesItem] | Unset):
    """

    shop_id: UUID
    max_one: bool
    shippable: bool
    featured: bool
    new_product: bool
    tax_category: str
    translation: ProductTranslationBase
    id: UUID
    category_id: None | Unset | UUID = UNSET
    price: float | None | Unset = UNSET
    recurring_price_monthly: float | None | Unset = UNSET
    recurring_price_yearly: float | None | Unset = UNSET
    digital: None | str | Unset = UNSET
    discounted_price: float | None | Unset = UNSET
    discounted_from: datetime.datetime | None | Unset = UNSET
    discounted_to: datetime.datetime | None | Unset = UNSET
    order_number: int | None | Unset = UNSET
    stock: int | None | Unset = 1
    sku: None | str | Unset = UNSET
    image_1: None | ProductWithDetailsAndPricesImage1Type0 | str | Unset = UNSET
    image_2: None | ProductWithDetailsAndPricesImage2Type0 | str | Unset = UNSET
    image_3: None | ProductWithDetailsAndPricesImage3Type0 | str | Unset = UNSET
    image_4: None | ProductWithDetailsAndPricesImage4Type0 | str | Unset = UNSET
    image_5: None | ProductWithDetailsAndPricesImage5Type0 | str | Unset = UNSET
    image_6: None | ProductWithDetailsAndPricesImage6Type0 | str | Unset = UNSET
    short_id: None | str | Unset = UNSET
    modified_at: datetime.datetime | None | Unset = UNSET
    approved_at: datetime.datetime | None | Unset = UNSET
    images_amount: int | Unset = 0
    prices: list[ProductWithDetailsAndPricesPricesItem] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.product_with_details_and_prices_image_1_type_0 import (
            ProductWithDetailsAndPricesImage1Type0,
        )
        from ..models.product_with_details_and_prices_image_2_type_0 import (
            ProductWithDetailsAndPricesImage2Type0,
        )
        from ..models.product_with_details_and_prices_image_3_type_0 import (
            ProductWithDetailsAndPricesImage3Type0,
        )
        from ..models.product_with_details_and_prices_image_4_type_0 import (
            ProductWithDetailsAndPricesImage4Type0,
        )
        from ..models.product_with_details_and_prices_image_5_type_0 import (
            ProductWithDetailsAndPricesImage5Type0,
        )
        from ..models.product_with_details_and_prices_image_6_type_0 import (
            ProductWithDetailsAndPricesImage6Type0,
        )

        shop_id = str(self.shop_id)

        max_one = self.max_one

        shippable = self.shippable

        featured = self.featured

        new_product = self.new_product

        tax_category = self.tax_category

        translation = self.translation.to_dict()

        id = str(self.id)

        category_id: None | str | Unset
        if isinstance(self.category_id, Unset):
            category_id = UNSET
        elif isinstance(self.category_id, UUID):
            category_id = str(self.category_id)
        else:
            category_id = self.category_id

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

        order_number: int | None | Unset
        if isinstance(self.order_number, Unset):
            order_number = UNSET
        else:
            order_number = self.order_number

        stock: int | None | Unset
        if isinstance(self.stock, Unset):
            stock = UNSET
        else:
            stock = self.stock

        sku: None | str | Unset
        if isinstance(self.sku, Unset):
            sku = UNSET
        else:
            sku = self.sku

        image_1: dict[str, Any] | None | str | Unset
        if isinstance(self.image_1, Unset):
            image_1 = UNSET
        elif isinstance(self.image_1, ProductWithDetailsAndPricesImage1Type0):
            image_1 = self.image_1.to_dict()
        else:
            image_1 = self.image_1

        image_2: dict[str, Any] | None | str | Unset
        if isinstance(self.image_2, Unset):
            image_2 = UNSET
        elif isinstance(self.image_2, ProductWithDetailsAndPricesImage2Type0):
            image_2 = self.image_2.to_dict()
        else:
            image_2 = self.image_2

        image_3: dict[str, Any] | None | str | Unset
        if isinstance(self.image_3, Unset):
            image_3 = UNSET
        elif isinstance(self.image_3, ProductWithDetailsAndPricesImage3Type0):
            image_3 = self.image_3.to_dict()
        else:
            image_3 = self.image_3

        image_4: dict[str, Any] | None | str | Unset
        if isinstance(self.image_4, Unset):
            image_4 = UNSET
        elif isinstance(self.image_4, ProductWithDetailsAndPricesImage4Type0):
            image_4 = self.image_4.to_dict()
        else:
            image_4 = self.image_4

        image_5: dict[str, Any] | None | str | Unset
        if isinstance(self.image_5, Unset):
            image_5 = UNSET
        elif isinstance(self.image_5, ProductWithDetailsAndPricesImage5Type0):
            image_5 = self.image_5.to_dict()
        else:
            image_5 = self.image_5

        image_6: dict[str, Any] | None | str | Unset
        if isinstance(self.image_6, Unset):
            image_6 = UNSET
        elif isinstance(self.image_6, ProductWithDetailsAndPricesImage6Type0):
            image_6 = self.image_6.to_dict()
        else:
            image_6 = self.image_6

        short_id: None | str | Unset
        if isinstance(self.short_id, Unset):
            short_id = UNSET
        else:
            short_id = self.short_id

        modified_at: None | str | Unset
        if isinstance(self.modified_at, Unset):
            modified_at = UNSET
        elif isinstance(self.modified_at, datetime.datetime):
            modified_at = self.modified_at.isoformat()
        else:
            modified_at = self.modified_at

        approved_at: None | str | Unset
        if isinstance(self.approved_at, Unset):
            approved_at = UNSET
        elif isinstance(self.approved_at, datetime.datetime):
            approved_at = self.approved_at.isoformat()
        else:
            approved_at = self.approved_at

        images_amount = self.images_amount

        prices: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.prices, Unset):
            prices = []
            for prices_item_data in self.prices:
                prices_item = prices_item_data.to_dict()
                prices.append(prices_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "shop_id": shop_id,
                "max_one": max_one,
                "shippable": shippable,
                "featured": featured,
                "new_product": new_product,
                "tax_category": tax_category,
                "translation": translation,
                "id": id,
            }
        )
        if category_id is not UNSET:
            field_dict["category_id"] = category_id
        if price is not UNSET:
            field_dict["price"] = price
        if recurring_price_monthly is not UNSET:
            field_dict["recurring_price_monthly"] = recurring_price_monthly
        if recurring_price_yearly is not UNSET:
            field_dict["recurring_price_yearly"] = recurring_price_yearly
        if digital is not UNSET:
            field_dict["digital"] = digital
        if discounted_price is not UNSET:
            field_dict["discounted_price"] = discounted_price
        if discounted_from is not UNSET:
            field_dict["discounted_from"] = discounted_from
        if discounted_to is not UNSET:
            field_dict["discounted_to"] = discounted_to
        if order_number is not UNSET:
            field_dict["order_number"] = order_number
        if stock is not UNSET:
            field_dict["stock"] = stock
        if sku is not UNSET:
            field_dict["sku"] = sku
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
        if short_id is not UNSET:
            field_dict["short_id"] = short_id
        if modified_at is not UNSET:
            field_dict["modified_at"] = modified_at
        if approved_at is not UNSET:
            field_dict["approved_at"] = approved_at
        if images_amount is not UNSET:
            field_dict["images_amount"] = images_amount
        if prices is not UNSET:
            field_dict["prices"] = prices

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.product_translation_base import ProductTranslationBase
        from ..models.product_with_details_and_prices_image_1_type_0 import (
            ProductWithDetailsAndPricesImage1Type0,
        )
        from ..models.product_with_details_and_prices_image_2_type_0 import (
            ProductWithDetailsAndPricesImage2Type0,
        )
        from ..models.product_with_details_and_prices_image_3_type_0 import (
            ProductWithDetailsAndPricesImage3Type0,
        )
        from ..models.product_with_details_and_prices_image_4_type_0 import (
            ProductWithDetailsAndPricesImage4Type0,
        )
        from ..models.product_with_details_and_prices_image_5_type_0 import (
            ProductWithDetailsAndPricesImage5Type0,
        )
        from ..models.product_with_details_and_prices_image_6_type_0 import (
            ProductWithDetailsAndPricesImage6Type0,
        )
        from ..models.product_with_details_and_prices_prices_item import (
            ProductWithDetailsAndPricesPricesItem,
        )

        d = dict(src_dict)
        shop_id = UUID(d.pop("shop_id"))

        max_one = d.pop("max_one")

        shippable = d.pop("shippable")

        featured = d.pop("featured")

        new_product = d.pop("new_product")

        tax_category = d.pop("tax_category")

        translation = ProductTranslationBase.from_dict(d.pop("translation"))

        id = UUID(d.pop("id"))

        def _parse_category_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                category_id_type_0 = UUID(data)

                return category_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        category_id = _parse_category_id(d.pop("category_id", UNSET))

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

        def _parse_order_number(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        order_number = _parse_order_number(d.pop("order_number", UNSET))

        def _parse_stock(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        stock = _parse_stock(d.pop("stock", UNSET))

        def _parse_sku(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sku = _parse_sku(d.pop("sku", UNSET))

        def _parse_image_1(
            data: object,
        ) -> None | ProductWithDetailsAndPricesImage1Type0 | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                image_1_type_0 = ProductWithDetailsAndPricesImage1Type0.from_dict(data)

                return image_1_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                None | ProductWithDetailsAndPricesImage1Type0 | str | Unset, data
            )

        image_1 = _parse_image_1(d.pop("image_1", UNSET))

        def _parse_image_2(
            data: object,
        ) -> None | ProductWithDetailsAndPricesImage2Type0 | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                image_2_type_0 = ProductWithDetailsAndPricesImage2Type0.from_dict(data)

                return image_2_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                None | ProductWithDetailsAndPricesImage2Type0 | str | Unset, data
            )

        image_2 = _parse_image_2(d.pop("image_2", UNSET))

        def _parse_image_3(
            data: object,
        ) -> None | ProductWithDetailsAndPricesImage3Type0 | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                image_3_type_0 = ProductWithDetailsAndPricesImage3Type0.from_dict(data)

                return image_3_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                None | ProductWithDetailsAndPricesImage3Type0 | str | Unset, data
            )

        image_3 = _parse_image_3(d.pop("image_3", UNSET))

        def _parse_image_4(
            data: object,
        ) -> None | ProductWithDetailsAndPricesImage4Type0 | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                image_4_type_0 = ProductWithDetailsAndPricesImage4Type0.from_dict(data)

                return image_4_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                None | ProductWithDetailsAndPricesImage4Type0 | str | Unset, data
            )

        image_4 = _parse_image_4(d.pop("image_4", UNSET))

        def _parse_image_5(
            data: object,
        ) -> None | ProductWithDetailsAndPricesImage5Type0 | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                image_5_type_0 = ProductWithDetailsAndPricesImage5Type0.from_dict(data)

                return image_5_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                None | ProductWithDetailsAndPricesImage5Type0 | str | Unset, data
            )

        image_5 = _parse_image_5(d.pop("image_5", UNSET))

        def _parse_image_6(
            data: object,
        ) -> None | ProductWithDetailsAndPricesImage6Type0 | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                image_6_type_0 = ProductWithDetailsAndPricesImage6Type0.from_dict(data)

                return image_6_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                None | ProductWithDetailsAndPricesImage6Type0 | str | Unset, data
            )

        image_6 = _parse_image_6(d.pop("image_6", UNSET))

        def _parse_short_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        short_id = _parse_short_id(d.pop("short_id", UNSET))

        def _parse_modified_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                modified_at_type_0 = datetime.datetime.fromisoformat(data)

                return modified_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        modified_at = _parse_modified_at(d.pop("modified_at", UNSET))

        def _parse_approved_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                approved_at_type_0 = datetime.datetime.fromisoformat(data)

                return approved_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        approved_at = _parse_approved_at(d.pop("approved_at", UNSET))

        images_amount = d.pop("images_amount", UNSET)

        _prices = d.pop("prices", UNSET)
        prices: list[ProductWithDetailsAndPricesPricesItem] | Unset = UNSET
        if _prices is not UNSET:
            prices = []
            for prices_item_data in _prices:
                prices_item = ProductWithDetailsAndPricesPricesItem.from_dict(
                    prices_item_data
                )

                prices.append(prices_item)

        product_with_details_and_prices = cls(
            shop_id=shop_id,
            max_one=max_one,
            shippable=shippable,
            featured=featured,
            new_product=new_product,
            tax_category=tax_category,
            translation=translation,
            id=id,
            category_id=category_id,
            price=price,
            recurring_price_monthly=recurring_price_monthly,
            recurring_price_yearly=recurring_price_yearly,
            digital=digital,
            discounted_price=discounted_price,
            discounted_from=discounted_from,
            discounted_to=discounted_to,
            order_number=order_number,
            stock=stock,
            sku=sku,
            image_1=image_1,
            image_2=image_2,
            image_3=image_3,
            image_4=image_4,
            image_5=image_5,
            image_6=image_6,
            short_id=short_id,
            modified_at=modified_at,
            approved_at=approved_at,
            images_amount=images_amount,
            prices=prices,
        )

        product_with_details_and_prices.additional_properties = d
        return product_with_details_and_prices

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
