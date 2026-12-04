from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.http_validation_error import HTTPValidationError
from ...models.product_to_tag_schema import ProductToTagSchema
from ...types import Response


def _get_kwargs(
    shop_id: UUID,
    id: UUID,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/shops/{shop_id}/products-to-tags/{id}".format(
            shop_id=quote(str(shop_id), safe=""),
            id=quote(str(id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> HTTPValidationError | ProductToTagSchema | None:
    if response.status_code == 200:
        response_200 = ProductToTagSchema.from_dict(response.json())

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
) -> Response[HTTPValidationError | ProductToTagSchema]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    shop_id: UUID,
    id: UUID,
    *,
    client: AuthenticatedClient,
) -> Response[HTTPValidationError | ProductToTagSchema]:
    """Get product-tag association

     Retrieve a single product-to-tag association by its UUID.

    Args:
        shop_id (UUID):
        id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[HTTPValidationError | ProductToTagSchema]
    """

    kwargs = _get_kwargs(
        shop_id=shop_id,
        id=id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    shop_id: UUID,
    id: UUID,
    *,
    client: AuthenticatedClient,
) -> HTTPValidationError | ProductToTagSchema | None:
    """Get product-tag association

     Retrieve a single product-to-tag association by its UUID.

    Args:
        shop_id (UUID):
        id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        HTTPValidationError | ProductToTagSchema
    """

    return sync_detailed(
        shop_id=shop_id,
        id=id,
        client=client,
    ).parsed


async def asyncio_detailed(
    shop_id: UUID,
    id: UUID,
    *,
    client: AuthenticatedClient,
) -> Response[HTTPValidationError | ProductToTagSchema]:
    """Get product-tag association

     Retrieve a single product-to-tag association by its UUID.

    Args:
        shop_id (UUID):
        id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[HTTPValidationError | ProductToTagSchema]
    """

    kwargs = _get_kwargs(
        shop_id=shop_id,
        id=id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    shop_id: UUID,
    id: UUID,
    *,
    client: AuthenticatedClient,
) -> HTTPValidationError | ProductToTagSchema | None:
    """Get product-tag association

     Retrieve a single product-to-tag association by its UUID.

    Args:
        shop_id (UUID):
        id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        HTTPValidationError | ProductToTagSchema
    """

    return (
        await asyncio_detailed(
            shop_id=shop_id,
            id=id,
            client=client,
        )
    ).parsed
