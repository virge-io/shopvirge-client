from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.attribute_option_create import AttributeOptionCreate
from ...models.attribute_option_schema import AttributeOptionSchema
from ...models.http_validation_error import HTTPValidationError
from ...types import Response


def _get_kwargs(
    shop_id: UUID,
    *,
    body: AttributeOptionCreate,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/shops/{shop_id}/attribute-options/".format(
            shop_id=quote(str(shop_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> AttributeOptionSchema | HTTPValidationError | None:
    if response.status_code == 201:
        response_201 = AttributeOptionSchema.from_dict(response.json())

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
) -> Response[AttributeOptionSchema | HTTPValidationError]:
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
    body: AttributeOptionCreate,
) -> Response[AttributeOptionSchema | HTTPValidationError]:
    """Create attribute option

     Create a new option for a specific attribute within a shop. The attribute_id must be provided in the
    request body.

    Args:
        shop_id (UUID):
        body (AttributeOptionCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AttributeOptionSchema | HTTPValidationError]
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
    body: AttributeOptionCreate,
) -> AttributeOptionSchema | HTTPValidationError | None:
    """Create attribute option

     Create a new option for a specific attribute within a shop. The attribute_id must be provided in the
    request body.

    Args:
        shop_id (UUID):
        body (AttributeOptionCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AttributeOptionSchema | HTTPValidationError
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
    body: AttributeOptionCreate,
) -> Response[AttributeOptionSchema | HTTPValidationError]:
    """Create attribute option

     Create a new option for a specific attribute within a shop. The attribute_id must be provided in the
    request body.

    Args:
        shop_id (UUID):
        body (AttributeOptionCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AttributeOptionSchema | HTTPValidationError]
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
    body: AttributeOptionCreate,
) -> AttributeOptionSchema | HTTPValidationError | None:
    """Create attribute option

     Create a new option for a specific attribute within a shop. The attribute_id must be provided in the
    request body.

    Args:
        shop_id (UUID):
        body (AttributeOptionCreate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AttributeOptionSchema | HTTPValidationError
    """

    return (
        await asyncio_detailed(
            shop_id=shop_id,
            client=client,
            body=body,
        )
    ).parsed
