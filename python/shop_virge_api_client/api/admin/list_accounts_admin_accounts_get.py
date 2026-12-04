from http import HTTPStatus
from typing import Any, cast
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.admin_account_schema import AdminAccountSchema
from ...models.http_validation_error import HTTPValidationError
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    shop_id: None | Unset | UUID = UNSET,
    missing_stripe: bool | None | Unset = UNSET,
    skip: int | Unset = 0,
    limit: int | Unset = 100,
    filter_: list[str] | Unset = UNSET,
    sort: list[str] | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_shop_id: None | str | Unset
    if isinstance(shop_id, Unset):
        json_shop_id = UNSET
    elif isinstance(shop_id, UUID):
        json_shop_id = str(shop_id)
    else:
        json_shop_id = shop_id
    params["shop_id"] = json_shop_id

    json_missing_stripe: bool | None | Unset
    if isinstance(missing_stripe, Unset):
        json_missing_stripe = UNSET
    else:
        json_missing_stripe = missing_stripe
    params["missing_stripe"] = json_missing_stripe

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
        "url": "/admin/accounts",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | HTTPValidationError | list[AdminAccountSchema] | None:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in _response_200:
            response_200_item = AdminAccountSchema.from_dict(response_200_item_data)

            response_200.append(response_200_item)

        return response_200

    if response.status_code == 403:
        response_403 = cast(Any, None)
        return response_403

    if response.status_code == 422:
        response_422 = HTTPValidationError.from_dict(response.json())

        return response_422

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | HTTPValidationError | list[AdminAccountSchema]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    shop_id: None | Unset | UUID = UNSET,
    missing_stripe: bool | None | Unset = UNSET,
    skip: int | Unset = 0,
    limit: int | Unset = 100,
    filter_: list[str] | Unset = UNSET,
    sort: list[str] | Unset = UNSET,
) -> Response[Any | HTTPValidationError | list[AdminAccountSchema]]:
    """List accounts (admin)

     List all customer accounts across every shop. Optionally filter by `shop_id` or by Stripe linkage
    status (`missing_stripe=true` returns accounts without a Stripe customer ID). Requires membership of
    the Cognito Admins group.

    Args:
        shop_id (None | Unset | UUID): Restrict to a single shop
        missing_stripe (bool | None | Unset): If true, only accounts without a stripe_customer_id;
            if false, only those with one.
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
        Response[Any | HTTPValidationError | list[AdminAccountSchema]]
    """

    kwargs = _get_kwargs(
        shop_id=shop_id,
        missing_stripe=missing_stripe,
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
    *,
    client: AuthenticatedClient,
    shop_id: None | Unset | UUID = UNSET,
    missing_stripe: bool | None | Unset = UNSET,
    skip: int | Unset = 0,
    limit: int | Unset = 100,
    filter_: list[str] | Unset = UNSET,
    sort: list[str] | Unset = UNSET,
) -> Any | HTTPValidationError | list[AdminAccountSchema] | None:
    """List accounts (admin)

     List all customer accounts across every shop. Optionally filter by `shop_id` or by Stripe linkage
    status (`missing_stripe=true` returns accounts without a Stripe customer ID). Requires membership of
    the Cognito Admins group.

    Args:
        shop_id (None | Unset | UUID): Restrict to a single shop
        missing_stripe (bool | None | Unset): If true, only accounts without a stripe_customer_id;
            if false, only those with one.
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
        Any | HTTPValidationError | list[AdminAccountSchema]
    """

    return sync_detailed(
        client=client,
        shop_id=shop_id,
        missing_stripe=missing_stripe,
        skip=skip,
        limit=limit,
        filter_=filter_,
        sort=sort,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    shop_id: None | Unset | UUID = UNSET,
    missing_stripe: bool | None | Unset = UNSET,
    skip: int | Unset = 0,
    limit: int | Unset = 100,
    filter_: list[str] | Unset = UNSET,
    sort: list[str] | Unset = UNSET,
) -> Response[Any | HTTPValidationError | list[AdminAccountSchema]]:
    """List accounts (admin)

     List all customer accounts across every shop. Optionally filter by `shop_id` or by Stripe linkage
    status (`missing_stripe=true` returns accounts without a Stripe customer ID). Requires membership of
    the Cognito Admins group.

    Args:
        shop_id (None | Unset | UUID): Restrict to a single shop
        missing_stripe (bool | None | Unset): If true, only accounts without a stripe_customer_id;
            if false, only those with one.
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
        Response[Any | HTTPValidationError | list[AdminAccountSchema]]
    """

    kwargs = _get_kwargs(
        shop_id=shop_id,
        missing_stripe=missing_stripe,
        skip=skip,
        limit=limit,
        filter_=filter_,
        sort=sort,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    shop_id: None | Unset | UUID = UNSET,
    missing_stripe: bool | None | Unset = UNSET,
    skip: int | Unset = 0,
    limit: int | Unset = 100,
    filter_: list[str] | Unset = UNSET,
    sort: list[str] | Unset = UNSET,
) -> Any | HTTPValidationError | list[AdminAccountSchema] | None:
    """List accounts (admin)

     List all customer accounts across every shop. Optionally filter by `shop_id` or by Stripe linkage
    status (`missing_stripe=true` returns accounts without a Stripe customer ID). Requires membership of
    the Cognito Admins group.

    Args:
        shop_id (None | Unset | UUID): Restrict to a single shop
        missing_stripe (bool | None | Unset): If true, only accounts without a stripe_customer_id;
            if false, only those with one.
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
        Any | HTTPValidationError | list[AdminAccountSchema]
    """

    return (
        await asyncio_detailed(
            client=client,
            shop_id=shop_id,
            missing_stripe=missing_stripe,
            skip=skip,
            limit=limit,
            filter_=filter_,
            sort=sort,
        )
    ).parsed
