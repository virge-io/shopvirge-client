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
    product_id: UUID,
    *,
    move_up: bool,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["move_up"] = move_up

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/shops/{shop_id}/products/{product_id}/swap".format(
            shop_id=quote(str(shop_id), safe=""),
            product_id=quote(str(product_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | HTTPValidationError | None:
    if response.status_code == 201:
        response_201 = response.json()
        return response_201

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
    product_id: UUID,
    *,
    client: AuthenticatedClient,
    move_up: bool,
) -> Response[Any | HTTPValidationError]:
    """Reorder product

     Move a product up (`move_up=true`) or down (`move_up=false`) in the display order within its
    category. Swaps `order_number` with the adjacent product.

    Args:
        shop_id (UUID):
        product_id (UUID):
        move_up (bool):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | HTTPValidationError]
    """

    kwargs = _get_kwargs(
        shop_id=shop_id,
        product_id=product_id,
        move_up=move_up,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    shop_id: UUID,
    product_id: UUID,
    *,
    client: AuthenticatedClient,
    move_up: bool,
) -> Any | HTTPValidationError | None:
    """Reorder product

     Move a product up (`move_up=true`) or down (`move_up=false`) in the display order within its
    category. Swaps `order_number` with the adjacent product.

    Args:
        shop_id (UUID):
        product_id (UUID):
        move_up (bool):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | HTTPValidationError
    """

    return sync_detailed(
        shop_id=shop_id,
        product_id=product_id,
        client=client,
        move_up=move_up,
    ).parsed


async def asyncio_detailed(
    shop_id: UUID,
    product_id: UUID,
    *,
    client: AuthenticatedClient,
    move_up: bool,
) -> Response[Any | HTTPValidationError]:
    """Reorder product

     Move a product up (`move_up=true`) or down (`move_up=false`) in the display order within its
    category. Swaps `order_number` with the adjacent product.

    Args:
        shop_id (UUID):
        product_id (UUID):
        move_up (bool):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | HTTPValidationError]
    """

    kwargs = _get_kwargs(
        shop_id=shop_id,
        product_id=product_id,
        move_up=move_up,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    shop_id: UUID,
    product_id: UUID,
    *,
    client: AuthenticatedClient,
    move_up: bool,
) -> Any | HTTPValidationError | None:
    """Reorder product

     Move a product up (`move_up=true`) or down (`move_up=false`) in the display order within its
    category. Swaps `order_number` with the adjacent product.

    Args:
        shop_id (UUID):
        product_id (UUID):
        move_up (bool):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | HTTPValidationError
    """

    return (
        await asyncio_detailed(
            shop_id=shop_id,
            product_id=product_id,
            client=client,
            move_up=move_up,
        )
    ).parsed
