from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.http_validation_error import HTTPValidationError
from ...models.shop_config_update_input import ShopConfigUpdateInput
from ...models.shop_config_update_output import ShopConfigUpdateOutput
from ...types import Response


def _get_kwargs(
    shop_id: UUID,
    *,
    body: ShopConfigUpdateInput,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/shops/config/{shop_id}".format(
            shop_id=quote(str(shop_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> HTTPValidationError | ShopConfigUpdateOutput | None:
    if response.status_code == 201:
        response_201 = ShopConfigUpdateOutput.from_dict(response.json())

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
) -> Response[HTTPValidationError | ShopConfigUpdateOutput]:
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
    body: ShopConfigUpdateInput,
) -> Response[HTTPValidationError | ShopConfigUpdateOutput]:
    """Update shop configuration

     Update the shop's configuration. Partial updates are supported — only provided fields are changed.

    Args:
        shop_id (UUID):
        body (ShopConfigUpdateInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[HTTPValidationError | ShopConfigUpdateOutput]
    """

    kwargs = _get_kwargs(
        shop_id=shop_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    shop_id: UUID,
    *,
    client: AuthenticatedClient,
    body: ShopConfigUpdateInput,
) -> HTTPValidationError | ShopConfigUpdateOutput | None:
    """Update shop configuration

     Update the shop's configuration. Partial updates are supported — only provided fields are changed.

    Args:
        shop_id (UUID):
        body (ShopConfigUpdateInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        HTTPValidationError | ShopConfigUpdateOutput
    """

    return sync_detailed(
        shop_id=shop_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    shop_id: UUID,
    *,
    client: AuthenticatedClient,
    body: ShopConfigUpdateInput,
) -> Response[HTTPValidationError | ShopConfigUpdateOutput]:
    """Update shop configuration

     Update the shop's configuration. Partial updates are supported — only provided fields are changed.

    Args:
        shop_id (UUID):
        body (ShopConfigUpdateInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[HTTPValidationError | ShopConfigUpdateOutput]
    """

    kwargs = _get_kwargs(
        shop_id=shop_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    shop_id: UUID,
    *,
    client: AuthenticatedClient,
    body: ShopConfigUpdateInput,
) -> HTTPValidationError | ShopConfigUpdateOutput | None:
    """Update shop configuration

     Update the shop's configuration. Partial updates are supported — only provided fields are changed.

    Args:
        shop_id (UUID):
        body (ShopConfigUpdateInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        HTTPValidationError | ShopConfigUpdateOutput
    """

    return (
        await asyncio_detailed(
            shop_id=shop_id,
            client=client,
            body=body,
        )
    ).parsed
