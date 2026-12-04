from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.http_validation_error import HTTPValidationError
from ...models.order_status_update import OrderStatusUpdate
from ...models.order_updated import OrderUpdated
from ...types import Response


def _get_kwargs(
    order_id: UUID,
    *,
    body: OrderStatusUpdate,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/orders/{order_id}".format(
            order_id=quote(str(order_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> HTTPValidationError | OrderUpdated | None:
    if response.status_code == 201:
        response_201 = OrderUpdated.from_dict(response.json())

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
) -> Response[HTTPValidationError | OrderUpdated]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    order_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: OrderStatusUpdate,
) -> Response[HTTPValidationError | OrderUpdated]:
    """Update order status

     Partially update an order — typically to mark it `complete` or `cancelled`. Setting status to
    `complete` triggers stock deduction (if enabled), a Discord webhook notification, and an order
    confirmation email. Idempotent: setting the same status twice is a no-op.

    Args:
        order_id (UUID):
        body (OrderStatusUpdate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[HTTPValidationError | OrderUpdated]
    """

    kwargs = _get_kwargs(
        order_id=order_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    order_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: OrderStatusUpdate,
) -> HTTPValidationError | OrderUpdated | None:
    """Update order status

     Partially update an order — typically to mark it `complete` or `cancelled`. Setting status to
    `complete` triggers stock deduction (if enabled), a Discord webhook notification, and an order
    confirmation email. Idempotent: setting the same status twice is a no-op.

    Args:
        order_id (UUID):
        body (OrderStatusUpdate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        HTTPValidationError | OrderUpdated
    """

    return sync_detailed(
        order_id=order_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    order_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: OrderStatusUpdate,
) -> Response[HTTPValidationError | OrderUpdated]:
    """Update order status

     Partially update an order — typically to mark it `complete` or `cancelled`. Setting status to
    `complete` triggers stock deduction (if enabled), a Discord webhook notification, and an order
    confirmation email. Idempotent: setting the same status twice is a no-op.

    Args:
        order_id (UUID):
        body (OrderStatusUpdate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[HTTPValidationError | OrderUpdated]
    """

    kwargs = _get_kwargs(
        order_id=order_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    order_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: OrderStatusUpdate,
) -> HTTPValidationError | OrderUpdated | None:
    """Update order status

     Partially update an order — typically to mark it `complete` or `cancelled`. Setting status to
    `complete` triggers stock deduction (if enabled), a Discord webhook notification, and an order
    confirmation email. Idempotent: setting the same status twice is a no-op.

    Args:
        order_id (UUID):
        body (OrderStatusUpdate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        HTTPValidationError | OrderUpdated
    """

    return (
        await asyncio_detailed(
            order_id=order_id,
            client=client,
            body=body,
        )
    ).parsed
