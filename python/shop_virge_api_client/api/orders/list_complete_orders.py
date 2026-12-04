from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.http_validation_error import HTTPValidationError
from ...models.order_schema import OrderSchema
from ...types import UNSET, Response, Unset


def _get_kwargs(
    shop_id: UUID,
    *,
    skip: int | Unset = 0,
    limit: int | Unset = 100,
    filter_: list[str] | Unset = UNSET,
    sort: list[str] | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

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
        "url": "/orders/shop/{shop_id}/complete".format(
            shop_id=quote(str(shop_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> HTTPValidationError | list[OrderSchema] | None:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in _response_200:
            response_200_item = OrderSchema.from_dict(response_200_item_data)

            response_200.append(response_200_item)

        return response_200

    if response.status_code == 422:
        response_422 = HTTPValidationError.from_dict(response.json())

        return response_422

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[HTTPValidationError | list[OrderSchema]]:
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
    skip: int | Unset = 0,
    limit: int | Unset = 100,
    filter_: list[str] | Unset = UNSET,
    sort: list[str] | Unset = UNSET,
) -> Response[HTTPValidationError | list[OrderSchema]]:
    """List completed orders for a shop

     Read-only. Returns the shop's orders with status `complete` or `cancelled` - the order history,
    useful for reporting. Scoped to the shop in the path; you cannot read other shops' orders. Results
    include customer names and totals, so treat them as personal data. Supports pagination
    (`skip`/`limit`), filtering and sorting via the common query parameters. `filter` matches order
    fields only (status, dates, totals, etc.) and does NOT match customer name or email - to find a
    customer's orders, list the shop's orders and match on `account_name` client-side.

    Args:
        shop_id (UUID):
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
        Response[HTTPValidationError | list[OrderSchema]]
    """

    kwargs = _get_kwargs(
        shop_id=shop_id,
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
    skip: int | Unset = 0,
    limit: int | Unset = 100,
    filter_: list[str] | Unset = UNSET,
    sort: list[str] | Unset = UNSET,
) -> HTTPValidationError | list[OrderSchema] | None:
    """List completed orders for a shop

     Read-only. Returns the shop's orders with status `complete` or `cancelled` - the order history,
    useful for reporting. Scoped to the shop in the path; you cannot read other shops' orders. Results
    include customer names and totals, so treat them as personal data. Supports pagination
    (`skip`/`limit`), filtering and sorting via the common query parameters. `filter` matches order
    fields only (status, dates, totals, etc.) and does NOT match customer name or email - to find a
    customer's orders, list the shop's orders and match on `account_name` client-side.

    Args:
        shop_id (UUID):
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
        HTTPValidationError | list[OrderSchema]
    """

    return sync_detailed(
        shop_id=shop_id,
        client=client,
        skip=skip,
        limit=limit,
        filter_=filter_,
        sort=sort,
    ).parsed


async def asyncio_detailed(
    shop_id: UUID,
    *,
    client: AuthenticatedClient,
    skip: int | Unset = 0,
    limit: int | Unset = 100,
    filter_: list[str] | Unset = UNSET,
    sort: list[str] | Unset = UNSET,
) -> Response[HTTPValidationError | list[OrderSchema]]:
    """List completed orders for a shop

     Read-only. Returns the shop's orders with status `complete` or `cancelled` - the order history,
    useful for reporting. Scoped to the shop in the path; you cannot read other shops' orders. Results
    include customer names and totals, so treat them as personal data. Supports pagination
    (`skip`/`limit`), filtering and sorting via the common query parameters. `filter` matches order
    fields only (status, dates, totals, etc.) and does NOT match customer name or email - to find a
    customer's orders, list the shop's orders and match on `account_name` client-side.

    Args:
        shop_id (UUID):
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
        Response[HTTPValidationError | list[OrderSchema]]
    """

    kwargs = _get_kwargs(
        shop_id=shop_id,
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
    skip: int | Unset = 0,
    limit: int | Unset = 100,
    filter_: list[str] | Unset = UNSET,
    sort: list[str] | Unset = UNSET,
) -> HTTPValidationError | list[OrderSchema] | None:
    """List completed orders for a shop

     Read-only. Returns the shop's orders with status `complete` or `cancelled` - the order history,
    useful for reporting. Scoped to the shop in the path; you cannot read other shops' orders. Results
    include customer names and totals, so treat them as personal data. Supports pagination
    (`skip`/`limit`), filtering and sorting via the common query parameters. `filter` matches order
    fields only (status, dates, totals, etc.) and does NOT match customer name or email - to find a
    customer's orders, list the shop's orders and match on `account_name` client-side.

    Args:
        shop_id (UUID):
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
        HTTPValidationError | list[OrderSchema]
    """

    return (
        await asyncio_detailed(
            shop_id=shop_id,
            client=client,
            skip=skip,
            limit=limit,
            filter_=filter_,
            sort=sort,
        )
    ).parsed
