from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.category_schema_alt_1_image_type_0 import CategorySchemaAlt1ImageType0
    from ..models.category_schema_alt_2_image_type_0 import CategorySchemaAlt2ImageType0
    from ..models.category_schema_main_image_type_0 import CategorySchemaMainImageType0
    from ..models.category_translation_base import CategoryTranslationBase


T = TypeVar("T", bound="CategorySchema")


@_attrs_define
class CategorySchema:
    """
    Attributes:
        shop_id (UUID):
        color (str):
        translation (CategoryTranslationBase):
        id (UUID):
        icon (None | str | Unset):
        order_number (int | None | Unset):
        main_image (CategorySchemaMainImageType0 | None | str | Unset):
        alt1_image (CategorySchemaAlt1ImageType0 | None | str | Unset):
        alt2_image (CategorySchemaAlt2ImageType0 | None | str | Unset):
    """

    shop_id: UUID
    color: str
    translation: CategoryTranslationBase
    id: UUID
    icon: None | str | Unset = UNSET
    order_number: int | None | Unset = UNSET
    main_image: CategorySchemaMainImageType0 | None | str | Unset = UNSET
    alt1_image: CategorySchemaAlt1ImageType0 | None | str | Unset = UNSET
    alt2_image: CategorySchemaAlt2ImageType0 | None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.category_schema_alt_1_image_type_0 import (
            CategorySchemaAlt1ImageType0,
        )
        from ..models.category_schema_alt_2_image_type_0 import (
            CategorySchemaAlt2ImageType0,
        )
        from ..models.category_schema_main_image_type_0 import (
            CategorySchemaMainImageType0,
        )

        shop_id = str(self.shop_id)

        color = self.color

        translation = self.translation.to_dict()

        id = str(self.id)

        icon: None | str | Unset
        if isinstance(self.icon, Unset):
            icon = UNSET
        else:
            icon = self.icon

        order_number: int | None | Unset
        if isinstance(self.order_number, Unset):
            order_number = UNSET
        else:
            order_number = self.order_number

        main_image: dict[str, Any] | None | str | Unset
        if isinstance(self.main_image, Unset):
            main_image = UNSET
        elif isinstance(self.main_image, CategorySchemaMainImageType0):
            main_image = self.main_image.to_dict()
        else:
            main_image = self.main_image

        alt1_image: dict[str, Any] | None | str | Unset
        if isinstance(self.alt1_image, Unset):
            alt1_image = UNSET
        elif isinstance(self.alt1_image, CategorySchemaAlt1ImageType0):
            alt1_image = self.alt1_image.to_dict()
        else:
            alt1_image = self.alt1_image

        alt2_image: dict[str, Any] | None | str | Unset
        if isinstance(self.alt2_image, Unset):
            alt2_image = UNSET
        elif isinstance(self.alt2_image, CategorySchemaAlt2ImageType0):
            alt2_image = self.alt2_image.to_dict()
        else:
            alt2_image = self.alt2_image

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "shop_id": shop_id,
                "color": color,
                "translation": translation,
                "id": id,
            }
        )
        if icon is not UNSET:
            field_dict["icon"] = icon
        if order_number is not UNSET:
            field_dict["order_number"] = order_number
        if main_image is not UNSET:
            field_dict["main_image"] = main_image
        if alt1_image is not UNSET:
            field_dict["alt1_image"] = alt1_image
        if alt2_image is not UNSET:
            field_dict["alt2_image"] = alt2_image

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.category_schema_alt_1_image_type_0 import (
            CategorySchemaAlt1ImageType0,
        )
        from ..models.category_schema_alt_2_image_type_0 import (
            CategorySchemaAlt2ImageType0,
        )
        from ..models.category_schema_main_image_type_0 import (
            CategorySchemaMainImageType0,
        )
        from ..models.category_translation_base import CategoryTranslationBase

        d = dict(src_dict)
        shop_id = UUID(d.pop("shop_id"))

        color = d.pop("color")

        translation = CategoryTranslationBase.from_dict(d.pop("translation"))

        id = UUID(d.pop("id"))

        def _parse_icon(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        icon = _parse_icon(d.pop("icon", UNSET))

        def _parse_order_number(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        order_number = _parse_order_number(d.pop("order_number", UNSET))

        def _parse_main_image(
            data: object,
        ) -> CategorySchemaMainImageType0 | None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                main_image_type_0 = CategorySchemaMainImageType0.from_dict(data)

                return main_image_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CategorySchemaMainImageType0 | None | str | Unset, data)

        main_image = _parse_main_image(d.pop("main_image", UNSET))

        def _parse_alt1_image(
            data: object,
        ) -> CategorySchemaAlt1ImageType0 | None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                alt1_image_type_0 = CategorySchemaAlt1ImageType0.from_dict(data)

                return alt1_image_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CategorySchemaAlt1ImageType0 | None | str | Unset, data)

        alt1_image = _parse_alt1_image(d.pop("alt1_image", UNSET))

        def _parse_alt2_image(
            data: object,
        ) -> CategorySchemaAlt2ImageType0 | None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                alt2_image_type_0 = CategorySchemaAlt2ImageType0.from_dict(data)

                return alt2_image_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CategorySchemaAlt2ImageType0 | None | str | Unset, data)

        alt2_image = _parse_alt2_image(d.pop("alt2_image", UNSET))

        category_schema = cls(
            shop_id=shop_id,
            color=color,
            translation=translation,
            id=id,
            icon=icon,
            order_number=order_number,
            main_image=main_image,
            alt1_image=alt1_image,
            alt2_image=alt2_image,
        )

        category_schema.additional_properties = d
        return category_schema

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
