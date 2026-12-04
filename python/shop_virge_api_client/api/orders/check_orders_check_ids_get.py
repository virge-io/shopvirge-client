from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.http_validation_error import HTTPValidationError
from ...models.order_created import OrderCreated
from ...types import Response


def _get_kwargs(
    ids: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/orders/check/{ids}".format(
            ids=quote(str(ids), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> HTTPValidationError | list[OrderCreated] | None:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in _response_200:
            response_200_item = OrderCreated.from_dict(response_200_item_data)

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
) -> Response[HTTPValidationError | list[OrderCreated]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    ids: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[HTTPValidationError | list[OrderCreated]]:
    """Check order statuses

     Retrieve the status and totals of up to 10 orders by passing a comma-separated list of UUIDs. All
    orders must belong to the same shop. Used by the checkout confirmation page.

    Args:
        ids (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[HTTPValidationError | list[OrderCreated]]
    """

    kwargs = _get_kwargs(
        ids=ids,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    ids: str,
    *,
    client: AuthenticatedClient | Client,
) -> HTTPValidationError | list[OrderCreated] | None:
    """Check order statuses

     Retrieve the status and totals of up to 10 orders by passing a comma-separated list of UUIDs. All
    orders must belong to the same shop. Used by the checkout confirmation page.

    Args:
        ids (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        HTTPValidationError | list[OrderCreated]
    """

    return sync_detailed(
        ids=ids,
        client=client,
    ).parsed


async def asyncio_detailed(
    ids: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[HTTPValidationError | list[OrderCreated]]:
    """Check order statuses

     Retrieve the status and totals of up to 10 orders by passing a comma-separated list of UUIDs. All
    orders must belong to the same shop. Used by the checkout confirmation page.

    Args:
        ids (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[HTTPValidationError | list[OrderCreated]]
    """

    kwargs = _get_kwargs(
        ids=ids,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    ids: str,
    *,
    client: AuthenticatedClient | Client,
) -> HTTPValidationError | list[OrderCreated] | None:
    """Check order statuses

     Retrieve the status and totals of up to 10 orders by passing a comma-separated list of UUIDs. All
    orders must belong to the same shop. Used by the checkout confirmation page.

    Args:
        ids (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        HTTPValidationError | list[OrderCreated]
    """

    return (
        await asyncio_detailed(
            ids=ids,
            client=client,
        )
    ).parsed
