from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.attribute_schema import AttributeSchema
from ...models.attribute_update import AttributeUpdate
from ...models.http_validation_error import HTTPValidationError
from ...types import Response


def _get_kwargs(
    shop_id: UUID,
    attribute_id: UUID,
    *,
    body: AttributeUpdate,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/shops/{shop_id}/attributes/{attribute_id}".format(
            shop_id=quote(str(shop_id), safe=""),
            attribute_id=quote(str(attribute_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> AttributeSchema | HTTPValidationError | None:
    if response.status_code == 200:
        response_200 = AttributeSchema.from_dict(response.json())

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
) -> Response[AttributeSchema | HTTPValidationError]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    shop_id: UUID,
    attribute_id: UUID,
    *,
    client: AuthenticatedClient,
    body: AttributeUpdate,
) -> Response[AttributeSchema | HTTPValidationError]:
    """Update attribute

     Update the details of an existing attribute, such as its name or unit.

    Args:
        shop_id (UUID):
        attribute_id (UUID):
        body (AttributeUpdate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AttributeSchema | HTTPValidationError]
    """

    kwargs = _get_kwargs(
        shop_id=shop_id,
        attribute_id=attribute_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    shop_id: UUID,
    attribute_id: UUID,
    *,
    client: AuthenticatedClient,
    body: AttributeUpdate,
) -> AttributeSchema | HTTPValidationError | None:
    """Update attribute

     Update the details of an existing attribute, such as its name or unit.

    Args:
        shop_id (UUID):
        attribute_id (UUID):
        body (AttributeUpdate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AttributeSchema | HTTPValidationError
    """

    return sync_detailed(
        shop_id=shop_id,
        attribute_id=attribute_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    shop_id: UUID,
    attribute_id: UUID,
    *,
    client: AuthenticatedClient,
    body: AttributeUpdate,
) -> Response[AttributeSchema | HTTPValidationError]:
    """Update attribute

     Update the details of an existing attribute, such as its name or unit.

    Args:
        shop_id (UUID):
        attribute_id (UUID):
        body (AttributeUpdate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AttributeSchema | HTTPValidationError]
    """

    kwargs = _get_kwargs(
        shop_id=shop_id,
        attribute_id=attribute_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    shop_id: UUID,
    attribute_id: UUID,
    *,
    client: AuthenticatedClient,
    body: AttributeUpdate,
) -> AttributeSchema | HTTPValidationError | None:
    """Update attribute

     Update the details of an existing attribute, such as its name or unit.

    Args:
        shop_id (UUID):
        attribute_id (UUID):
        body (AttributeUpdate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AttributeSchema | HTTPValidationError
    """

    return (
        await asyncio_detailed(
            shop_id=shop_id,
            attribute_id=attribute_id,
            client=client,
            body=body,
        )
    ).parsed
