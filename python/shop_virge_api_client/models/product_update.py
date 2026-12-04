from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.product_translation_update import ProductTranslationUpdate
    from ..models.product_update_image_1_type_0 import ProductUpdateImage1Type0
    from ..models.product_update_image_2_type_0 import ProductUpdateImage2Type0
    from ..models.product_update_image_3_type_0 import ProductUpdateImage3Type0
    from ..models.product_update_image_4_type_0 import ProductUpdateImage4Type0
    from ..models.product_update_image_5_type_0 import ProductUpdateImage5Type0
    from ..models.product_update_image_6_type_0 import ProductUpdateImage6Type0


T = TypeVar("T", bound="ProductUpdate")


@_attrs_define
class ProductUpdate:
    """
    Attributes:
        shop_id (None | Unset | UUID):
        category_id (None | Unset | UUID):
        price (float | None | str | Unset): Unit price excluding VAT. Gross = price * (1 + tax_category rate).
        recurring_price_monthly (float | None | str | Unset):
        recurring_price_yearly (float | None | str | Unset):
        max_one (bool | None | Unset):
        shippable (bool | None | Unset):
        digital (None | str | Unset):
        featured (bool | None | Unset):
        new_product (bool | None | Unset):
        tax_category (None | str | Unset):
        discounted_price (float | None | str | Unset):
        discounted_from (datetime.datetime | None | Unset):
        discounted_to (datetime.datetime | None | Unset):
        order_number (int | None | Unset):
        stock (int | None | Unset):  Default: 1.
        sku (None | str | Unset):
        image_1 (None | ProductUpdateImage1Type0 | str | Unset):
        image_2 (None | ProductUpdateImage2Type0 | str | Unset):
        image_3 (None | ProductUpdateImage3Type0 | str | Unset):
        image_4 (None | ProductUpdateImage4Type0 | str | Unset):
        image_5 (None | ProductUpdateImage5Type0 | str | Unset):
        image_6 (None | ProductUpdateImage6Type0 | str | Unset):
        translation (None | ProductTranslationUpdate | Unset):
        modified_at (datetime.datetime | None | Unset):
    """

    shop_id: None | Unset | UUID = UNSET
    category_id: None | Unset | UUID = UNSET
    price: float | None | str | Unset = UNSET
    recurring_price_monthly: float | None | str | Unset = UNSET
    recurring_price_yearly: float | None | str | Unset = UNSET
    max_one: bool | None | Unset = UNSET
    shippable: bool | None | Unset = UNSET
    digital: None | str | Unset = UNSET
    featured: bool | None | Unset = UNSET
    new_product: bool | None | Unset = UNSET
    tax_category: None | str | Unset = UNSET
    discounted_price: float | None | str | Unset = UNSET
    discounted_from: datetime.datetime | None | Unset = UNSET
    discounted_to: datetime.datetime | None | Unset = UNSET
    order_number: int | None | Unset = UNSET
    stock: int | None | Unset = 1
    sku: None | str | Unset = UNSET
    image_1: None | ProductUpdateImage1Type0 | str | Unset = UNSET
    image_2: None | ProductUpdateImage2Type0 | str | Unset = UNSET
    image_3: None | ProductUpdateImage3Type0 | str | Unset = UNSET
    image_4: None | ProductUpdateImage4Type0 | str | Unset = UNSET
    image_5: None | ProductUpdateImage5Type0 | str | Unset = UNSET
    image_6: None | ProductUpdateImage6Type0 | str | Unset = UNSET
    translation: None | ProductTranslationUpdate | Unset = UNSET
    modified_at: datetime.datetime | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.product_translation_update import ProductTranslationUpdate
        from ..models.product_update_image_1_type_0 import ProductUpdateImage1Type0
        from ..models.product_update_image_2_type_0 import ProductUpdateImage2Type0
        from ..models.product_update_image_3_type_0 import ProductUpdateImage3Type0
        from ..models.product_update_image_4_type_0 import ProductUpdateImage4Type0
        from ..models.product_update_image_5_type_0 import ProductUpdateImage5Type0
        from ..models.product_update_image_6_type_0 import ProductUpdateImage6Type0

        shop_id: None | str | Unset
        if isinstance(self.shop_id, Unset):
            shop_id = UNSET
        elif isinstance(self.shop_id, UUID):
            shop_id = str(self.shop_id)
        else:
            shop_id = self.shop_id

        category_id: None | str | Unset
        if isinstance(self.category_id, Unset):
            category_id = UNSET
        elif isinstance(self.category_id, UUID):
            category_id = str(self.category_id)
        else:
            category_id = self.category_id

        price: float | None | str | Unset
        if isinstance(self.price, Unset):
            price = UNSET
        else:
            price = self.price

        recurring_price_monthly: float | None | str | Unset
        if isinstance(self.recurring_price_monthly, Unset):
            recurring_price_monthly = UNSET
        else:
            recurring_price_monthly = self.recurring_price_monthly

        recurring_price_yearly: float | None | str | Unset
        if isinstance(self.recurring_price_yearly, Unset):
            recurring_price_yearly = UNSET
        else:
            recurring_price_yearly = self.recurring_price_yearly

        max_one: bool | None | Unset
        if isinstance(self.max_one, Unset):
            max_one = UNSET
        else:
            max_one = self.max_one

        shippable: bool | None | Unset
        if isinstance(self.shippable, Unset):
            shippable = UNSET
        else:
            shippable = self.shippable

        digital: None | str | Unset
        if isinstance(self.digital, Unset):
            digital = UNSET
        else:
            digital = self.digital

        featured: bool | None | Unset
        if isinstance(self.featured, Unset):
            featured = UNSET
        else:
            featured = self.featured

        new_product: bool | None | Unset
        if isinstance(self.new_product, Unset):
            new_product = UNSET
        else:
            new_product = self.new_product

        tax_category: None | str | Unset
        if isinstance(self.tax_category, Unset):
            tax_category = UNSET
        else:
            tax_category = self.tax_category

        discounted_price: float | None | str | Unset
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
        elif isinstance(self.image_1, ProductUpdateImage1Type0):
            image_1 = self.image_1.to_dict()
        else:
            image_1 = self.image_1

        image_2: dict[str, Any] | None | str | Unset
        if isinstance(self.image_2, Unset):
            image_2 = UNSET
        elif isinstance(self.image_2, ProductUpdateImage2Type0):
            image_2 = self.image_2.to_dict()
        else:
            image_2 = self.image_2

        image_3: dict[str, Any] | None | str | Unset
        if isinstance(self.image_3, Unset):
            image_3 = UNSET
        elif isinstance(self.image_3, ProductUpdateImage3Type0):
            image_3 = self.image_3.to_dict()
        else:
            image_3 = self.image_3

        image_4: dict[str, Any] | None | str | Unset
        if isinstance(self.image_4, Unset):
            image_4 = UNSET
        elif isinstance(self.image_4, ProductUpdateImage4Type0):
            image_4 = self.image_4.to_dict()
        else:
            image_4 = self.image_4

        image_5: dict[str, Any] | None | str | Unset
        if isinstance(self.image_5, Unset):
            image_5 = UNSET
        elif isinstance(self.image_5, ProductUpdateImage5Type0):
            image_5 = self.image_5.to_dict()
        else:
            image_5 = self.image_5

        image_6: dict[str, Any] | None | str | Unset
        if isinstance(self.image_6, Unset):
            image_6 = UNSET
        elif isinstance(self.image_6, ProductUpdateImage6Type0):
            image_6 = self.image_6.to_dict()
        else:
            image_6 = self.image_6

        translation: dict[str, Any] | None | Unset
        if isinstance(self.translation, Unset):
            translation = UNSET
        elif isinstance(self.translation, ProductTranslationUpdate):
            translation = self.translation.to_dict()
        else:
            translation = self.translation

        modified_at: None | str | Unset
        if isinstance(self.modified_at, Unset):
            modified_at = UNSET
        elif isinstance(self.modified_at, datetime.datetime):
            modified_at = self.modified_at.isoformat()
        else:
            modified_at = self.modified_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if shop_id is not UNSET:
            field_dict["shop_id"] = shop_id
        if category_id is not UNSET:
            field_dict["category_id"] = category_id
        if price is not UNSET:
            field_dict["price"] = price
        if recurring_price_monthly is not UNSET:
            field_dict["recurring_price_monthly"] = recurring_price_monthly
        if recurring_price_yearly is not UNSET:
            field_dict["recurring_price_yearly"] = recurring_price_yearly
        if max_one is not UNSET:
            field_dict["max_one"] = max_one
        if shippable is not UNSET:
            field_dict["shippable"] = shippable
        if digital is not UNSET:
            field_dict["digital"] = digital
        if featured is not UNSET:
            field_dict["featured"] = featured
        if new_product is not UNSET:
            field_dict["new_product"] = new_product
        if tax_category is not UNSET:
            field_dict["tax_category"] = tax_category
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
        if translation is not UNSET:
            field_dict["translation"] = translation
        if modified_at is not UNSET:
            field_dict["modified_at"] = modified_at

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.product_translation_update import ProductTranslationUpdate
        from ..models.product_update_image_1_type_0 import ProductUpdateImage1Type0
        from ..models.product_update_image_2_type_0 import ProductUpdateImage2Type0
        from ..models.product_update_image_3_type_0 import ProductUpdateImage3Type0
        from ..models.product_update_image_4_type_0 import ProductUpdateImage4Type0
        from ..models.product_update_image_5_type_0 import ProductUpdateImage5Type0
        from ..models.product_update_image_6_type_0 import ProductUpdateImage6Type0

        d = dict(src_dict)

        def _parse_shop_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                shop_id_type_0 = UUID(data)

                return shop_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        shop_id = _parse_shop_id(d.pop("shop_id", UNSET))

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

        def _parse_price(data: object) -> float | None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | str | Unset, data)

        price = _parse_price(d.pop("price", UNSET))

        def _parse_recurring_price_monthly(data: object) -> float | None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | str | Unset, data)

        recurring_price_monthly = _parse_recurring_price_monthly(
            d.pop("recurring_price_monthly", UNSET)
        )

        def _parse_recurring_price_yearly(data: object) -> float | None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | str | Unset, data)

        recurring_price_yearly = _parse_recurring_price_yearly(
            d.pop("recurring_price_yearly", UNSET)
        )

        def _parse_max_one(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        max_one = _parse_max_one(d.pop("max_one", UNSET))

        def _parse_shippable(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        shippable = _parse_shippable(d.pop("shippable", UNSET))

        def _parse_digital(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        digital = _parse_digital(d.pop("digital", UNSET))

        def _parse_featured(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        featured = _parse_featured(d.pop("featured", UNSET))

        def _parse_new_product(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        new_product = _parse_new_product(d.pop("new_product", UNSET))

        def _parse_tax_category(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        tax_category = _parse_tax_category(d.pop("tax_category", UNSET))

        def _parse_discounted_price(data: object) -> float | None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | str | Unset, data)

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
        ) -> None | ProductUpdateImage1Type0 | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                image_1_type_0 = ProductUpdateImage1Type0.from_dict(data)

                return image_1_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | ProductUpdateImage1Type0 | str | Unset, data)

        image_1 = _parse_image_1(d.pop("image_1", UNSET))

        def _parse_image_2(
            data: object,
        ) -> None | ProductUpdateImage2Type0 | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                image_2_type_0 = ProductUpdateImage2Type0.from_dict(data)

                return image_2_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | ProductUpdateImage2Type0 | str | Unset, data)

        image_2 = _parse_image_2(d.pop("image_2", UNSET))

        def _parse_image_3(
            data: object,
        ) -> None | ProductUpdateImage3Type0 | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                image_3_type_0 = ProductUpdateImage3Type0.from_dict(data)

                return image_3_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | ProductUpdateImage3Type0 | str | Unset, data)

        image_3 = _parse_image_3(d.pop("image_3", UNSET))

        def _parse_image_4(
            data: object,
        ) -> None | ProductUpdateImage4Type0 | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                image_4_type_0 = ProductUpdateImage4Type0.from_dict(data)

                return image_4_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | ProductUpdateImage4Type0 | str | Unset, data)

        image_4 = _parse_image_4(d.pop("image_4", UNSET))

        def _parse_image_5(
            data: object,
        ) -> None | ProductUpdateImage5Type0 | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                image_5_type_0 = ProductUpdateImage5Type0.from_dict(data)

                return image_5_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | ProductUpdateImage5Type0 | str | Unset, data)

        image_5 = _parse_image_5(d.pop("image_5", UNSET))

        def _parse_image_6(
            data: object,
        ) -> None | ProductUpdateImage6Type0 | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                image_6_type_0 = ProductUpdateImage6Type0.from_dict(data)

                return image_6_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | ProductUpdateImage6Type0 | str | Unset, data)

        image_6 = _parse_image_6(d.pop("image_6", UNSET))

        def _parse_translation(data: object) -> None | ProductTranslationUpdate | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                translation_type_0 = ProductTranslationUpdate.from_dict(data)

                return translation_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | ProductTranslationUpdate | Unset, data)

        translation = _parse_translation(d.pop("translation", UNSET))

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

        product_update = cls(
            shop_id=shop_id,
            category_id=category_id,
            price=price,
            recurring_price_monthly=recurring_price_monthly,
            recurring_price_yearly=recurring_price_yearly,
            max_one=max_one,
            shippable=shippable,
            digital=digital,
            featured=featured,
            new_product=new_product,
            tax_category=tax_category,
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
            translation=translation,
            modified_at=modified_at,
        )

        product_update.additional_properties = d
        return product_update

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
