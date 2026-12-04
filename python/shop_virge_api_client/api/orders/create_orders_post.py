from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.http_validation_error import HTTPValidationError
from ...models.order_create import OrderCreate
from ...models.order_created import OrderCreated
from ...types import Response


def _get_kwargs(
    *,
    body: OrderCreate,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/orders/",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> HTTPValidationError | OrderCreated | None:
    if response.status_code == 201:
        response_201 = OrderCreated.from_dict(response.json())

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
) -> Response[HTTPValidationError | OrderCreated]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: OrderCreate,
) -> Response[HTTPValidationError | OrderCreated]:
    """Create order

     Submit a new customer order. The caller's IP is validated against the shop's allowlist. Unit prices,
    shipping, and totals are derived server-side from the product catalogue. If stock tracking is
    enabled the product availability is verified before the order is created. A Stripe customer is auto-
    created for new account names when the shop has Stripe configured.

    Args:
        body (OrderCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[HTTPValidationError | OrderCreated]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    body: OrderCreate,
) -> HTTPValidationError | OrderCreated | None:
    """Create order

     Submit a new customer order. The caller's IP is validated against the shop's allowlist. Unit prices,
    shipping, and totals are derived server-side from the product catalogue. If stock tracking is
    enabled the product availability is verified before the order is created. A Stripe customer is auto-
    created for new account names when the shop has Stripe configured.

    Args:
        body (OrderCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        HTTPValidationError | OrderCreated
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: OrderCreate,
) -> Response[HTTPValidationError | OrderCreated]:
    """Create order

     Submit a new customer order. The caller's IP is validated against the shop's allowlist. Unit prices,
    shipping, and totals are derived server-side from the product catalogue. If stock tracking is
    enabled the product availability is verified before the order is created. A Stripe customer is auto-
    created for new account names when the shop has Stripe configured.

    Args:
        body (OrderCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[HTTPValidationError | OrderCreated]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: OrderCreate,
) -> HTTPValidationError | OrderCreated | None:
    """Create order

     Submit a new customer order. The caller's IP is validated against the shop's allowlist. Unit prices,
    shipping, and totals are derived server-side from the product catalogue. If stock tracking is
    enabled the product availability is verified before the order is created. A Stripe customer is auto-
    created for new account names when the shop has Stripe configured.

    Args:
        body (OrderCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        HTTPValidationError | OrderCreated
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
