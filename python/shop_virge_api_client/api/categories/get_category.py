from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.category_schema import CategorySchema
from ...models.http_validation_error import HTTPValidationError
from ...types import Response


def _get_kwargs(
    shop_id: UUID,
    category_id: UUID,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/shops/{shop_id}/categories/{category_id}".format(
            shop_id=quote(str(shop_id), safe=""),
            category_id=quote(str(category_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> CategorySchema | HTTPValidationError | None:
    if response.status_code == 200:
        response_200 = CategorySchema.from_dict(response.json())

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
) -> Response[CategorySchema | HTTPValidationError]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    shop_id: UUID,
    category_id: UUID,
    *,
    client: AuthenticatedClient,
) -> Response[CategorySchema | HTTPValidationError]:
    """Get category

     Retrieve a single category by its UUID within a shop.

    Args:
        shop_id (UUID):
        category_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CategorySchema | HTTPValidationError]
    """

    kwargs = _get_kwargs(
        shop_id=shop_id,
        category_id=category_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    shop_id: UUID,
    category_id: UUID,
    *,
    client: AuthenticatedClient,
) -> CategorySchema | HTTPValidationError | None:
    """Get category

     Retrieve a single category by its UUID within a shop.

    Args:
        shop_id (UUID):
        category_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CategorySchema | HTTPValidationError
    """

    return sync_detailed(
        shop_id=shop_id,
        category_id=category_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    shop_id: UUID,
    category_id: UUID,
    *,
    client: AuthenticatedClient,
) -> Response[CategorySchema | HTTPValidationError]:
    """Get category

     Retrieve a single category by its UUID within a shop.

    Args:
        shop_id (UUID):
        category_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CategorySchema | HTTPValidationError]
    """

    kwargs = _get_kwargs(
        shop_id=shop_id,
        category_id=category_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    shop_id: UUID,
    category_id: UUID,
    *,
    client: AuthenticatedClient,
) -> CategorySchema | HTTPValidationError | None:
    """Get category

     Retrieve a single category by its UUID within a shop.

    Args:
        shop_id (UUID):
        category_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CategorySchema | HTTPValidationError
    """

    return (
        await asyncio_detailed(
            shop_id=shop_id,
            category_id=category_id,
            client=client,
        )
    ).parsed
