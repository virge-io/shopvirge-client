from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.http_validation_error import HTTPValidationError
from ...types import UNSET, Response


def _get_kwargs(
    shop_id: UUID,
    *,
    tag_id: UUID,
    product_id: UUID,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_tag_id = str(tag_id)
    params["tag_id"] = json_tag_id

    json_product_id = str(product_id)
    params["product_id"] = json_product_id

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/shops/{shop_id}/products-to-tags/get_relation_id".format(
            shop_id=quote(str(shop_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | HTTPValidationError | None:
    if response.status_code == 200:
        response_200 = response.json()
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
) -> Response[Any | HTTPValidationError]:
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
    tag_id: UUID,
    product_id: UUID,
) -> Response[Any | HTTPValidationError]:
    """Get product-tag relation ID

     Find the UUID of the association record between a specific product and tag. Returns 400 if the
    relation does not exist.

    Args:
        shop_id (UUID):
        tag_id (UUID):
        product_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | HTTPValidationError]
    """

    kwargs = _get_kwargs(
        shop_id=shop_id,
        tag_id=tag_id,
        product_id=product_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    shop_id: UUID,
    *,
    client: AuthenticatedClient,
    tag_id: UUID,
    product_id: UUID,
) -> Any | HTTPValidationError | None:
    """Get product-tag relation ID

     Find the UUID of the association record between a specific product and tag. Returns 400 if the
    relation does not exist.

    Args:
        shop_id (UUID):
        tag_id (UUID):
        product_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | HTTPValidationError
    """

    return sync_detailed(
        shop_id=shop_id,
        client=client,
        tag_id=tag_id,
        product_id=product_id,
    ).parsed


async def asyncio_detailed(
    shop_id: UUID,
    *,
    client: AuthenticatedClient,
    tag_id: UUID,
    product_id: UUID,
) -> Response[Any | HTTPValidationError]:
    """Get product-tag relation ID

     Find the UUID of the association record between a specific product and tag. Returns 400 if the
    relation does not exist.

    Args:
        shop_id (UUID):
        tag_id (UUID):
        product_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | HTTPValidationError]
    """

    kwargs = _get_kwargs(
        shop_id=shop_id,
        tag_id=tag_id,
        product_id=product_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    shop_id: UUID,
    *,
    client: AuthenticatedClient,
    tag_id: UUID,
    product_id: UUID,
) -> Any | HTTPValidationError | None:
    """Get product-tag relation ID

     Find the UUID of the association record between a specific product and tag. Returns 400 if the
    relation does not exist.

    Args:
        shop_id (UUID):
        tag_id (UUID):
        product_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | HTTPValidationError
    """

    return (
        await asyncio_detailed(
            shop_id=shop_id,
            client=client,
            tag_id=tag_id,
            product_id=product_id,
        )
    ).parsed
