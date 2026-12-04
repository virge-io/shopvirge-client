from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.get_multi_with_attributes_shops_shop_id_products_with_attributes_get_stock_status import (
    GetMultiWithAttributesShopsShopIdProductsWithAttributesGetStockStatus,
)
from ...models.http_validation_error import HTTPValidationError
from ...types import UNSET, Response, Unset


def _get_kwargs(
    shop_id: UUID,
    *,
    option_id: list[UUID] | Unset = UNSET,
    attribute_id: UUID | Unset = UNSET,
    option_value_key: list[str] | Unset = UNSET,
    attribute_name: str | Unset = UNSET,
    stock_status: GetMultiWithAttributesShopsShopIdProductsWithAttributesGetStockStatus
    | Unset = GetMultiWithAttributesShopsShopIdProductsWithAttributesGetStockStatus.ALL,
    skip: int | Unset = 0,
    limit: int | Unset = 100,
    filter_: list[str] | Unset = UNSET,
    sort: list[str] | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_option_id: list[str] | Unset = UNSET
    if not isinstance(option_id, Unset):
        json_option_id = []
        for option_id_item_data in option_id:
            option_id_item = str(option_id_item_data)
            json_option_id.append(option_id_item)

    params["option_id"] = json_option_id

    json_attribute_id: str | Unset = UNSET
    if not isinstance(attribute_id, Unset):
        json_attribute_id = str(attribute_id)
    params["attribute_id"] = json_attribute_id

    json_option_value_key: list[str] | Unset = UNSET
    if not isinstance(option_value_key, Unset):
        json_option_value_key = option_value_key

    params["option_value_key"] = json_option_value_key

    params["attribute_name"] = attribute_name

    json_stock_status: str | Unset = UNSET
    if not isinstance(stock_status, Unset):
        json_stock_status = stock_status.value

    params["stock_status"] = json_stock_status

    params["skip"] = skip

    params["limit"] = limit

    json_filter_: list[str] | Unset = UNSET
    if not isinstance(filter_, Unset):
        json_filter_ = filter_

    params["filter"] = json_filter_

    json_sort: list[str] | Unset = UNSET
    if not isinstance(sort, Unset):
        json_sort = sort

    params["sort"] = json_sort

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/shops/{shop_id}/products/with_attributes".format(
            shop_id=quote(str(shop_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> HTTPValidationError | None:
    if response.status_code == 422:
        response_422 = HTTPValidationError.from_dict(response.json())

        return response_422

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[HTTPValidationError]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    shop_id: UUID,
    *,
    client: AuthenticatedClient,
    option_id: list[UUID] | Unset = UNSET,
    attribute_id: UUID | Unset = UNSET,
    option_value_key: list[str] | Unset = UNSET,
    attribute_name: str | Unset = UNSET,
    stock_status: GetMultiWithAttributesShopsShopIdProductsWithAttributesGetStockStatus
    | Unset = GetMultiWithAttributesShopsShopIdProductsWithAttributesGetStockStatus.ALL,
    skip: int | Unset = 0,
    limit: int | Unset = 100,
    filter_: list[str] | Unset = UNSET,
    sort: list[str] | Unset = UNSET,
) -> Response[HTTPValidationError]:
    """List products with attributes

     Fetch a list of products along with their associated attributes.

    You can filter the results using one of the following mutually exclusive attribute filters:

    * `option_id` array[UUID]: Filter by one or multiple attribute option UUIDs.
    * `attribute_id` UUID: Filter by attribute UUID.
    * `option_value_key` array[str]: Filter by option value (e.g., 'Red', 'XL').
    * `attribute_name` array[str]: Filter by one or multiple attribute names (e.g., 'Color', 'Size').

    Only one attribute filter can be used at a time.

    You can additionally narrow results by inventory state with `stock_status`:
    `in_stock` (stock > 0), `out_of_stock` (stock = 0), or `all` (default).

    Args:
        shop_id (UUID):
        option_id (list[UUID] | Unset):
        attribute_id (UUID | Unset):
        option_value_key (list[str] | Unset):
        attribute_name (str | Unset):
        stock_status (GetMultiWithAttributesShopsShopIdProductsWithAttributesGetStockStatus |
            Unset): Filter products by inventory state. `in_stock` returns products with stock > 0,
            `out_of_stock` returns products with stock = 0, `all` (default) returns everything.
            Default: GetMultiWithAttributesShopsShopIdProductsWithAttributesGetStockStatus.ALL.
        skip (int | Unset): Number of rows to skip. Default: 0.
        limit (int | Unset): Page size, at most 1000. `0` returns all rows. Default: 100.
        filter_ (list[str] | Unset): This filter can accept search query's like `key:value` and
            will split on the `:`. If it detects more than one `:`, or does not find a `:` it will
            search for the string in all columns.
        sort (list[str] | Unset): The sort will accept parameters like `col:ASC` or `col:DESC` and
            will split on the `:`. If it does not find a `:` it will sort ascending on that column.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[HTTPValidationError]
    """

    kwargs = _get_kwargs(
        shop_id=shop_id,
        option_id=option_id,
        attribute_id=attribute_id,
        option_value_key=option_value_key,
        attribute_name=attribute_name,
        stock_status=stock_status,
        skip=skip,
        limit=limit,
        filter_=filter_,
        sort=sort,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    shop_id: UUID,
    *,
    client: AuthenticatedClient,
    option_id: list[UUID] | Unset = UNSET,
    attribute_id: UUID | Unset = UNSET,
    option_value_key: list[str] | Unset = UNSET,
    attribute_name: str | Unset = UNSET,
    stock_status: GetMultiWithAttributesShopsShopIdProductsWithAttributesGetStockStatus
    | Unset = GetMultiWithAttributesShopsShopIdProductsWithAttributesGetStockStatus.ALL,
    skip: int | Unset = 0,
    limit: int | Unset = 100,
    filter_: list[str] | Unset = UNSET,
    sort: list[str] | Unset = UNSET,
) -> HTTPValidationError | None:
    """List products with attributes

     Fetch a list of products along with their associated attributes.

    You can filter the results using one of the following mutually exclusive attribute filters:

    * `option_id` array[UUID]: Filter by one or multiple attribute option UUIDs.
    * `attribute_id` UUID: Filter by attribute UUID.
    * `option_value_key` array[str]: Filter by option value (e.g., 'Red', 'XL').
    * `attribute_name` array[str]: Filter by one or multiple attribute names (e.g., 'Color', 'Size').

    Only one attribute filter can be used at a time.

    You can additionally narrow results by inventory state with `stock_status`:
    `in_stock` (stock > 0), `out_of_stock` (stock = 0), or `all` (default).

    Args:
        shop_id (UUID):
        option_id (list[UUID] | Unset):
        attribute_id (UUID | Unset):
        option_value_key (list[str] | Unset):
        attribute_name (str | Unset):
        stock_status (GetMultiWithAttributesShopsShopIdProductsWithAttributesGetStockStatus |
            Unset): Filter products by inventory state. `in_stock` returns products with stock > 0,
            `out_of_stock` returns products with stock = 0, `all` (default) returns everything.
            Default: GetMultiWithAttributesShopsShopIdProductsWithAttributesGetStockStatus.ALL.
        skip (int | Unset): Number of rows to skip. Default: 0.
        limit (int | Unset): Page size, at most 1000. `0` returns all rows. Default: 100.
        filter_ (list[str] | Unset): This filter can accept search query's like `key:value` and
            will split on the `:`. If it detects more than one `:`, or does not find a `:` it will
            search for the string in all columns.
        sort (list[str] | Unset): The sort will accept parameters like `col:ASC` or `col:DESC` and
            will split on the `:`. If it does not find a `:` it will sort ascending on that column.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        HTTPValidationError
    """

    return sync_detailed(
        shop_id=shop_id,
        client=client,
        option_id=option_id,
        attribute_id=attribute_id,
        option_value_key=option_value_key,
        attribute_name=attribute_name,
        stock_status=stock_status,
        skip=skip,
        limit=limit,
        filter_=filter_,
        sort=sort,
    ).parsed


async def asyncio_detailed(
    shop_id: UUID,
    *,
    client: AuthenticatedClient,
    option_id: list[UUID] | Unset = UNSET,
    attribute_id: UUID | Unset = UNSET,
    option_value_key: list[str] | Unset = UNSET,
    attribute_name: str | Unset = UNSET,
    stock_status: GetMultiWithAttributesShopsShopIdProductsWithAttributesGetStockStatus
    | Unset = GetMultiWithAttributesShopsShopIdProductsWithAttributesGetStockStatus.ALL,
    skip: int | Unset = 0,
    limit: int | Unset = 100,
    filter_: list[str] | Unset = UNSET,
    sort: list[str] | Unset = UNSET,
) -> Response[HTTPValidationError]:
    """List products with attributes

     Fetch a list of products along with their associated attributes.

    You can filter the results using one of the following mutually exclusive attribute filters:

    * `option_id` array[UUID]: Filter by one or multiple attribute option UUIDs.
    * `attribute_id` UUID: Filter by attribute UUID.
    * `option_value_key` array[str]: Filter by option value (e.g., 'Red', 'XL').
    * `attribute_name` array[str]: Filter by one or multiple attribute names (e.g., 'Color', 'Size').

    Only one attribute filter can be used at a time.

    You can additionally narrow results by inventory state with `stock_status`:
    `in_stock` (stock > 0), `out_of_stock` (stock = 0), or `all` (default).

    Args:
        shop_id (UUID):
        option_id (list[UUID] | Unset):
        attribute_id (UUID | Unset):
        option_value_key (list[str] | Unset):
        attribute_name (str | Unset):
        stock_status (GetMultiWithAttributesShopsShopIdProductsWithAttributesGetStockStatus |
            Unset): Filter products by inventory state. `in_stock` returns products with stock > 0,
            `out_of_stock` returns products with stock = 0, `all` (default) returns everything.
            Default: GetMultiWithAttributesShopsShopIdProductsWithAttributesGetStockStatus.ALL.
        skip (int | Unset): Number of rows to skip. Default: 0.
        limit (int | Unset): Page size, at most 1000. `0` returns all rows. Default: 100.
        filter_ (list[str] | Unset): This filter can accept search query's like `key:value` and
            will split on the `:`. If it detects more than one `:`, or does not find a `:` it will
            search for the string in all columns.
        sort (list[str] | Unset): The sort will accept parameters like `col:ASC` or `col:DESC` and
            will split on the `:`. If it does not find a `:` it will sort ascending on that column.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[HTTPValidationError]
    """

    kwargs = _get_kwargs(
        shop_id=shop_id,
        option_id=option_id,
        attribute_id=attribute_id,
        option_value_key=option_value_key,
        attribute_name=attribute_name,
        stock_status=stock_status,
        skip=skip,
        limit=limit,
        filter_=filter_,
        sort=sort,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    shop_id: UUID,
    *,
    client: AuthenticatedClient,
    option_id: list[UUID] | Unset = UNSET,
    attribute_id: UUID | Unset = UNSET,
    option_value_key: list[str] | Unset = UNSET,
    attribute_name: str | Unset = UNSET,
    stock_status: GetMultiWithAttributesShopsShopIdProductsWithAttributesGetStockStatus
    | Unset = GetMultiWithAttributesShopsShopIdProductsWithAttributesGetStockStatus.ALL,
    skip: int | Unset = 0,
    limit: int | Unset = 100,
    filter_: list[str] | Unset = UNSET,
    sort: list[str] | Unset = UNSET,
) -> HTTPValidationError | None:
    """List products with attributes

     Fetch a list of products along with their associated attributes.

    You can filter the results using one of the following mutually exclusive attribute filters:

    * `option_id` array[UUID]: Filter by one or multiple attribute option UUIDs.
    * `attribute_id` UUID: Filter by attribute UUID.
    * `option_value_key` array[str]: Filter by option value (e.g., 'Red', 'XL').
    * `attribute_name` array[str]: Filter by one or multiple attribute names (e.g., 'Color', 'Size').

    Only one attribute filter can be used at a time.

    You can additionally narrow results by inventory state with `stock_status`:
    `in_stock` (stock > 0), `out_of_stock` (stock = 0), or `all` (default).

    Args:
        shop_id (UUID):
        option_id (list[UUID] | Unset):
        attribute_id (UUID | Unset):
        option_value_key (list[str] | Unset):
        attribute_name (str | Unset):
        stock_status (GetMultiWithAttributesShopsShopIdProductsWithAttributesGetStockStatus |
            Unset): Filter products by inventory state. `in_stock` returns products with stock > 0,
            `out_of_stock` returns products with stock = 0, `all` (default) returns everything.
            Default: GetMultiWithAttributesShopsShopIdProductsWithAttributesGetStockStatus.ALL.
        skip (int | Unset): Number of rows to skip. Default: 0.
        limit (int | Unset): Page size, at most 1000. `0` returns all rows. Default: 100.
        filter_ (list[str] | Unset): This filter can accept search query's like `key:value` and
            will split on the `:`. If it detects more than one `:`, or does not find a `:` it will
            search for the string in all columns.
        sort (list[str] | Unset): The sort will accept parameters like `col:ASC` or `col:DESC` and
            will split on the `:`. If it does not find a `:` it will sort ascending on that column.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        HTTPValidationError
    """

    return (
        await asyncio_detailed(
            shop_id=shop_id,
            client=client,
            option_id=option_id,
            attribute_id=attribute_id,
            option_value_key=option_value_key,
            attribute_name=attribute_name,
            stock_status=stock_status,
            skip=skip,
            limit=limit,
            filter_=filter_,
            sort=sort,
        )
    ).parsed
