from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.http_validation_error import HTTPValidationError
from ...models.restore_report import RestoreReport
from ...types import Response


def _get_kwargs(
    shop_id: UUID,
    attribute_id: UUID,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/shops/{shop_id}/attributes/{attribute_id}/restore".format(
            shop_id=quote(str(shop_id), safe=""),
            attribute_id=quote(str(attribute_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> HTTPValidationError | RestoreReport | None:
    if response.status_code == 200:
        response_200 = RestoreReport.from_dict(response.json())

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
) -> Response[HTTPValidationError | RestoreReport]:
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
) -> Response[HTTPValidationError | RestoreReport]:
    """Restore attribute from trash

     Brings a trashed (deleted) attribute back, including its options and all product values that used
    it. Options that were trashed individually before stay in the trash — restore an attribute revision
    to bring those back too.

    Args:
        shop_id (UUID):
        attribute_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[HTTPValidationError | RestoreReport]
    """

    kwargs = _get_kwargs(
        shop_id=shop_id,
        attribute_id=attribute_id,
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
) -> HTTPValidationError | RestoreReport | None:
    """Restore attribute from trash

     Brings a trashed (deleted) attribute back, including its options and all product values that used
    it. Options that were trashed individually before stay in the trash — restore an attribute revision
    to bring those back too.

    Args:
        shop_id (UUID):
        attribute_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        HTTPValidationError | RestoreReport
    """

    return sync_detailed(
        shop_id=shop_id,
        attribute_id=attribute_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    shop_id: UUID,
    attribute_id: UUID,
    *,
    client: AuthenticatedClient,
) -> Response[HTTPValidationError | RestoreReport]:
    """Restore attribute from trash

     Brings a trashed (deleted) attribute back, including its options and all product values that used
    it. Options that were trashed individually before stay in the trash — restore an attribute revision
    to bring those back too.

    Args:
        shop_id (UUID):
        attribute_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[HTTPValidationError | RestoreReport]
    """

    kwargs = _get_kwargs(
        shop_id=shop_id,
        attribute_id=attribute_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    shop_id: UUID,
    attribute_id: UUID,
    *,
    client: AuthenticatedClient,
) -> HTTPValidationError | RestoreReport | None:
    """Restore attribute from trash

     Brings a trashed (deleted) attribute back, including its options and all product values that used
    it. Options that were trashed individually before stay in the trash — restore an attribute revision
    to bring those back too.

    Args:
        shop_id (UUID):
        attribute_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        HTTPValidationError | RestoreReport
    """

    return (
        await asyncio_detailed(
            shop_id=shop_id,
            attribute_id=attribute_id,
            client=client,
        )
    ).parsed
