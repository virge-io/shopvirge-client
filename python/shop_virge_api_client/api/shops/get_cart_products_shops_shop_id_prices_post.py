from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.cart import Cart
from ...models.http_validation_error import HTTPValidationError
from ...models.lang import Lang
from ...models.product_response import ProductResponse
from ...types import UNSET, Response


def _get_kwargs(
    shop_id: UUID,
    *,
    body: Cart,
    lang: Lang,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    params: dict[str, Any] = {}

    json_lang = lang.value
    params["lang"] = json_lang

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/shops/{shop_id}/prices/".format(
            shop_id=quote(str(shop_id), safe=""),
        ),
        "params": params,
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> HTTPValidationError | list[ProductResponse] | None:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in _response_200:
            response_200_item = ProductResponse.from_dict(response_200_item_data)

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
) -> Response[HTTPValidationError | list[ProductResponse]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    shop_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: Cart,
    lang: Lang,
) -> Response[HTTPValidationError | list[ProductResponse]]:
    """Get cart products

     Retrieve product details for a list of product IDs (a cart). Falls back to the `main` language for
    any product missing a translation in the requested language.

    Args:
        shop_id (UUID):
        lang (Lang): Language options.
        body (Cart):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[HTTPValidationError | list[ProductResponse]]
    """

    kwargs = _get_kwargs(
        shop_id=shop_id,
        body=body,
        lang=lang,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    shop_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: Cart,
    lang: Lang,
) -> HTTPValidationError | list[ProductResponse] | None:
    """Get cart products

     Retrieve product details for a list of product IDs (a cart). Falls back to the `main` language for
    any product missing a translation in the requested language.

    Args:
        shop_id (UUID):
        lang (Lang): Language options.
        body (Cart):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        HTTPValidationError | list[ProductResponse]
    """

    return sync_detailed(
        shop_id=shop_id,
        client=client,
        body=body,
        lang=lang,
    ).parsed


async def asyncio_detailed(
    shop_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: Cart,
    lang: Lang,
) -> Response[HTTPValidationError | list[ProductResponse]]:
    """Get cart products

     Retrieve product details for a list of product IDs (a cart). Falls back to the `main` language for
    any product missing a translation in the requested language.

    Args:
        shop_id (UUID):
        lang (Lang): Language options.
        body (Cart):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[HTTPValidationError | list[ProductResponse]]
    """

    kwargs = _get_kwargs(
        shop_id=shop_id,
        body=body,
        lang=lang,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    shop_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: Cart,
    lang: Lang,
) -> HTTPValidationError | list[ProductResponse] | None:
    """Get cart products

     Retrieve product details for a list of product IDs (a cart). Falls back to the `main` language for
    any product missing a translation in the requested language.

    Args:
        shop_id (UUID):
        lang (Lang): Language options.
        body (Cart):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        HTTPValidationError | list[ProductResponse]
    """

    return (
        await asyncio_detailed(
            shop_id=shop_id,
            client=client,
            body=body,
            lang=lang,
        )
    ).parsed
