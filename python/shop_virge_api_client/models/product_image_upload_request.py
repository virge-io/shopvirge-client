from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.product_image_upload_request_content_type import (
    ProductImageUploadRequestContentType,
)

T = TypeVar("T", bound="ProductImageUploadRequest")


@_attrs_define
class ProductImageUploadRequest:
    """
    Attributes:
        content_type (ProductImageUploadRequestContentType): MIME type of the file you are going to upload.
    """

    content_type: ProductImageUploadRequestContentType
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        content_type = self.content_type.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "content_type": content_type,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        content_type = ProductImageUploadRequestContentType(d.pop("content_type"))

        product_image_upload_request = cls(
            content_type=content_type,
        )

        product_image_upload_request.additional_properties = d
        return product_image_upload_request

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
