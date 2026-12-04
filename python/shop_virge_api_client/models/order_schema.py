from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.order_item_output import OrderItemOutput


T = TypeVar("T", bound="OrderSchema")


@_attrs_define
class OrderSchema:
    """
    Attributes:
        total (float | None):
        notes (None | str):
        customer_order_id (int | None):
        status (None | str):
        id (UUID):
        shop_id (UUID):
        order_info (list[OrderItemOutput]):
        created_at (datetime.datetime):
        account_name (None | str):
        shop_name (None | str):
        account_id (None | Unset | UUID):
        shipping_fee_inc_btw (float | None | Unset):
        completed_at (datetime.datetime | None | Unset):
    """

    total: float | None
    notes: None | str
    customer_order_id: int | None
    status: None | str
    id: UUID
    shop_id: UUID
    order_info: list[OrderItemOutput]
    created_at: datetime.datetime
    account_name: None | str
    shop_name: None | str
    account_id: None | Unset | UUID = UNSET
    shipping_fee_inc_btw: float | None | Unset = UNSET
    completed_at: datetime.datetime | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        total: float | None
        total = self.total

        notes: None | str
        notes = self.notes

        customer_order_id: int | None
        customer_order_id = self.customer_order_id

        status: None | str
        status = self.status

        id = str(self.id)

        shop_id = str(self.shop_id)

        order_info = []
        for order_info_item_data in self.order_info:
            order_info_item = order_info_item_data.to_dict()
            order_info.append(order_info_item)

        created_at = self.created_at.isoformat()

        account_name: None | str
        account_name = self.account_name

        shop_name: None | str
        shop_name = self.shop_name

        account_id: None | str | Unset
        if isinstance(self.account_id, Unset):
            account_id = UNSET
        elif isinstance(self.account_id, UUID):
            account_id = str(self.account_id)
        else:
            account_id = self.account_id

        shipping_fee_inc_btw: float | None | Unset
        if isinstance(self.shipping_fee_inc_btw, Unset):
            shipping_fee_inc_btw = UNSET
        else:
            shipping_fee_inc_btw = self.shipping_fee_inc_btw

        completed_at: None | str | Unset
        if isinstance(self.completed_at, Unset):
            completed_at = UNSET
        elif isinstance(self.completed_at, datetime.datetime):
            completed_at = self.completed_at.isoformat()
        else:
            completed_at = self.completed_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "total": total,
                "notes": notes,
                "customer_order_id": customer_order_id,
                "status": status,
                "id": id,
                "shop_id": shop_id,
                "order_info": order_info,
                "created_at": created_at,
                "account_name": account_name,
                "shop_name": shop_name,
            }
        )
        if account_id is not UNSET:
            field_dict["account_id"] = account_id
        if shipping_fee_inc_btw is not UNSET:
            field_dict["shipping_fee_inc_btw"] = shipping_fee_inc_btw
        if completed_at is not UNSET:
            field_dict["completed_at"] = completed_at

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.order_item_output import OrderItemOutput

        d = dict(src_dict)

        def _parse_total(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        total = _parse_total(d.pop("total"))

        def _parse_notes(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        notes = _parse_notes(d.pop("notes"))

        def _parse_customer_order_id(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        customer_order_id = _parse_customer_order_id(d.pop("customer_order_id"))

        def _parse_status(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        status = _parse_status(d.pop("status"))

        id = UUID(d.pop("id"))

        shop_id = UUID(d.pop("shop_id"))

        order_info = []
        _order_info = d.pop("order_info")
        for order_info_item_data in _order_info:
            order_info_item = OrderItemOutput.from_dict(order_info_item_data)

            order_info.append(order_info_item)

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        def _parse_account_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        account_name = _parse_account_name(d.pop("account_name"))

        def _parse_shop_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        shop_name = _parse_shop_name(d.pop("shop_name"))

        def _parse_account_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                account_id_type_0 = UUID(data)

                return account_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        account_id = _parse_account_id(d.pop("account_id", UNSET))

        def _parse_shipping_fee_inc_btw(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        shipping_fee_inc_btw = _parse_shipping_fee_inc_btw(
            d.pop("shipping_fee_inc_btw", UNSET)
        )

        def _parse_completed_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                completed_at_type_0 = datetime.datetime.fromisoformat(data)

                return completed_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        completed_at = _parse_completed_at(d.pop("completed_at", UNSET))

        order_schema = cls(
            total=total,
            notes=notes,
            customer_order_id=customer_order_id,
            status=status,
            id=id,
            shop_id=shop_id,
            order_info=order_info,
            created_at=created_at,
            account_name=account_name,
            shop_name=shop_name,
            account_id=account_id,
            shipping_fee_inc_btw=shipping_fee_inc_btw,
            completed_at=completed_at,
        )

        order_schema.additional_properties = d
        return order_schema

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
