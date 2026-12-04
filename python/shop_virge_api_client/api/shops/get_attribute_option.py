from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.attribute_option_schema import AttributeOptionSchema
from ...models.http_validation_error import HTTPValidationError
from ...types import Response


def _get_kwargs(
    shop_id: UUID,
    option_id: UUID,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/shops/{shop_id}/attribute-options/{option_id}".format(
            shop_id=quote(str(shop_id), safe=""),
            option_id=quote(str(option_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> AttributeOptionSchema | HTTPValidationError | None:
    if response.status_code == 200:
        response_200 = AttributeOptionSchema.from_dict(response.json())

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
) -> Response[AttributeOptionSchema | HTTPValidationError]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    shop_id: UUID,
    option_id: UUID,
    *,
    client: AuthenticatedClient,
) -> Response[AttributeOptionSchema | HTTPValidationError]:
    """Get attribute option

     Retrieve the details of a specific attribute option by its unique ID, ensuring it belongs to the
    shop.

    Args:
        shop_id (UUID):
        option_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AttributeOptionSchema | HTTPValidationError]
    """

    kwargs = _get_kwargs(
        shop_id=shop_id,
        option_id=option_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    shop_id: UUID,
    option_id: UUID,
    *,
    client: AuthenticatedClient,
) -> AttributeOptionSchema | HTTPValidationError | None:
    """Get attribute option

     Retrieve the details of a specific attribute option by its unique ID, ensuring it belongs to the
    shop.

    Args:
        shop_id (UUID):
        option_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AttributeOptionSchema | HTTPValidationError
    """

    return sync_detailed(
        shop_id=shop_id,
        option_id=option_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    shop_id: UUID,
    option_id: UUID,
    *,
    client: AuthenticatedClient,
) -> Response[AttributeOptionSchema | HTTPValidationError]:
    """Get attribute option

     Retrieve the details of a specific attribute option by its unique ID, ensuring it belongs to the
    shop.

    Args:
        shop_id (UUID):
        option_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AttributeOptionSchema | HTTPValidationError]
    """

    kwargs = _get_kwargs(
        shop_id=shop_id,
        option_id=option_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    shop_id: UUID,
    option_id: UUID,
    *,
    client: AuthenticatedClient,
) -> AttributeOptionSchema | HTTPValidationError | None:
    """Get attribute option

     Retrieve the details of a specific attribute option by its unique ID, ensuring it belongs to the
    shop.

    Args:
        shop_id (UUID):
        option_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AttributeOptionSchema | HTTPValidationError
    """

    return (
        await asyncio_detailed(
            shop_id=shop_id,
            option_id=option_id,
            client=client,
        )
    ).parsed
