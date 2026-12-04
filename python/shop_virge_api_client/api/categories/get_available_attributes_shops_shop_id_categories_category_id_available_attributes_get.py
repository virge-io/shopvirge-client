from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.available_attribute_schema import AvailableAttributeSchema
from ...models.http_validation_error import HTTPValidationError
from ...types import UNSET, Response, Unset


def _get_kwargs(
    shop_id: UUID,
    category_id: UUID,
    *,
    option_id: list[UUID] | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_option_id: list[str] | Unset = UNSET
    if not isinstance(option_id, Unset):
        json_option_id = []
        for option_id_item_data in option_id:
            option_id_item = str(option_id_item_data)
            json_option_id.append(option_id_item)

    params["option_id"] = json_option_id

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/shops/{shop_id}/categories/{category_id}/available-attributes".format(
            shop_id=quote(str(shop_id), safe=""),
            category_id=quote(str(category_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> HTTPValidationError | list[AvailableAttributeSchema] | None:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in _response_200:
            response_200_item = AvailableAttributeSchema.from_dict(
                response_200_item_data
            )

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
) -> Response[HTTPValidationError | list[AvailableAttributeSchema]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    shop_id: UUID,
    category_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    option_id: list[UUID] | Unset = UNSET,
) -> Response[HTTPValidationError | list[AvailableAttributeSchema]]:
    """Get available filter attributes for a category

     Returns attributes actually used by products in this category, with option counts. Pass option_id[]
    to narrow counts to the already-selected filters (AND logic).

    Args:
        shop_id (UUID):
        category_id (UUID):
        option_id (list[UUID] | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[HTTPValidationError | list[AvailableAttributeSchema]]
    """

    kwargs = _get_kwargs(
        shop_id=shop_id,
        category_id=category_id,
        option_id=option_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    shop_id: UUID,
    category_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    option_id: list[UUID] | Unset = UNSET,
) -> HTTPValidationError | list[AvailableAttributeSchema] | None:
    """Get available filter attributes for a category

     Returns attributes actually used by products in this category, with option counts. Pass option_id[]
    to narrow counts to the already-selected filters (AND logic).

    Args:
        shop_id (UUID):
        category_id (UUID):
        option_id (list[UUID] | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        HTTPValidationError | list[AvailableAttributeSchema]
    """

    return sync_detailed(
        shop_id=shop_id,
        category_id=category_id,
        client=client,
        option_id=option_id,
    ).parsed


async def asyncio_detailed(
    shop_id: UUID,
    category_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    option_id: list[UUID] | Unset = UNSET,
) -> Response[HTTPValidationError | list[AvailableAttributeSchema]]:
    """Get available filter attributes for a category

     Returns attributes actually used by products in this category, with option counts. Pass option_id[]
    to narrow counts to the already-selected filters (AND logic).

    Args:
        shop_id (UUID):
        category_id (UUID):
        option_id (list[UUID] | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[HTTPValidationError | list[AvailableAttributeSchema]]
    """

    kwargs = _get_kwargs(
        shop_id=shop_id,
        category_id=category_id,
        option_id=option_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    shop_id: UUID,
    category_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    option_id: list[UUID] | Unset = UNSET,
) -> HTTPValidationError | list[AvailableAttributeSchema] | None:
    """Get available filter attributes for a category

     Returns attributes actually used by products in this category, with option counts. Pass option_id[]
    to narrow counts to the already-selected filters (AND logic).

    Args:
        shop_id (UUID):
        category_id (UUID):
        option_id (list[UUID] | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        HTTPValidationError | list[AvailableAttributeSchema]
    """

    return (
        await asyncio_detailed(
            shop_id=shop_id,
            category_id=category_id,
            client=client,
            option_id=option_id,
        )
    ).parsed
