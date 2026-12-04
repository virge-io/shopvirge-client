from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.http_validation_error import HTTPValidationError
from ...models.shop_about import ShopAbout
from ...types import Response


def _get_kwargs(
    shop_id: UUID,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/shops/{shop_id}/about".format(
            shop_id=quote(str(shop_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> HTTPValidationError | ShopAbout | None:
    if response.status_code == 200:
        response_200 = ShopAbout.from_dict(response.json())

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
) -> Response[HTTPValidationError | ShopAbout]:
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
) -> Response[HTTPValidationError | ShopAbout]:
    """Get what a shop is about

     Returns the shop's own About text (markdown) for each translation slot (`main`, `alt1`, `alt2`),
    with the slot's `language_name`. Use it to learn what the shop sells and how it presents itself, so
    your answers and any copy you write fit that shop. A slot without a text has `about` null.

    Args:
        shop_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[HTTPValidationError | ShopAbout]
    """

    kwargs = _get_kwargs(
        shop_id=shop_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    shop_id: UUID,
    *,
    client: AuthenticatedClient,
) -> HTTPValidationError | ShopAbout | None:
    """Get what a shop is about

     Returns the shop's own About text (markdown) for each translation slot (`main`, `alt1`, `alt2`),
    with the slot's `language_name`. Use it to learn what the shop sells and how it presents itself, so
    your answers and any copy you write fit that shop. A slot without a text has `about` null.

    Args:
        shop_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        HTTPValidationError | ShopAbout
    """

    return sync_detailed(
        shop_id=shop_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    shop_id: UUID,
    *,
    client: AuthenticatedClient,
) -> Response[HTTPValidationError | ShopAbout]:
    """Get what a shop is about

     Returns the shop's own About text (markdown) for each translation slot (`main`, `alt1`, `alt2`),
    with the slot's `language_name`. Use it to learn what the shop sells and how it presents itself, so
    your answers and any copy you write fit that shop. A slot without a text has `about` null.

    Args:
        shop_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[HTTPValidationError | ShopAbout]
    """

    kwargs = _get_kwargs(
        shop_id=shop_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    shop_id: UUID,
    *,
    client: AuthenticatedClient,
) -> HTTPValidationError | ShopAbout | None:
    """Get what a shop is about

     Returns the shop's own About text (markdown) for each translation slot (`main`, `alt1`, `alt2`),
    with the slot's `language_name`. Use it to learn what the shop sells and how it presents itself, so
    your answers and any copy you write fit that shop. A slot without a text has `about` null.

    Args:
        shop_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        HTTPValidationError | ShopAbout
    """

    return (
        await asyncio_detailed(
            shop_id=shop_id,
            client=client,
        )
    ).parsed
