from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.http_validation_error import HTTPValidationError
from ...models.revision_detail import RevisionDetail
from ...types import Response


def _get_kwargs(
    shop_id: UUID,
    product_id: UUID,
    revision_no: int,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/shops/{shop_id}/products/{product_id}/revisions/{revision_no}".format(
            shop_id=quote(str(shop_id), safe=""),
            product_id=quote(str(product_id), safe=""),
            revision_no=quote(str(revision_no), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> HTTPValidationError | RevisionDetail | None:
    if response.status_code == 200:
        response_200 = RevisionDetail.from_dict(response.json())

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
) -> Response[HTTPValidationError | RevisionDetail]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    shop_id: UUID,
    product_id: UUID,
    revision_no: int,
    *,
    client: AuthenticatedClient,
) -> Response[HTTPValidationError | RevisionDetail]:
    """Get product revision

     Returns one product revision including the full snapshot data (all fields, tags, attribute values
    and image references at that point in time).

    Args:
        shop_id (UUID):
        product_id (UUID):
        revision_no (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[HTTPValidationError | RevisionDetail]
    """

    kwargs = _get_kwargs(
        shop_id=shop_id,
        product_id=product_id,
        revision_no=revision_no,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    shop_id: UUID,
    product_id: UUID,
    revision_no: int,
    *,
    client: AuthenticatedClient,
) -> HTTPValidationError | RevisionDetail | None:
    """Get product revision

     Returns one product revision including the full snapshot data (all fields, tags, attribute values
    and image references at that point in time).

    Args:
        shop_id (UUID):
        product_id (UUID):
        revision_no (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        HTTPValidationError | RevisionDetail
    """

    return sync_detailed(
        shop_id=shop_id,
        product_id=product_id,
        revision_no=revision_no,
        client=client,
    ).parsed


async def asyncio_detailed(
    shop_id: UUID,
    product_id: UUID,
    revision_no: int,
    *,
    client: AuthenticatedClient,
) -> Response[HTTPValidationError | RevisionDetail]:
    """Get product revision

     Returns one product revision including the full snapshot data (all fields, tags, attribute values
    and image references at that point in time).

    Args:
        shop_id (UUID):
        product_id (UUID):
        revision_no (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[HTTPValidationError | RevisionDetail]
    """

    kwargs = _get_kwargs(
        shop_id=shop_id,
        product_id=product_id,
        revision_no=revision_no,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    shop_id: UUID,
    product_id: UUID,
    revision_no: int,
    *,
    client: AuthenticatedClient,
) -> HTTPValidationError | RevisionDetail | None:
    """Get product revision

     Returns one product revision including the full snapshot data (all fields, tags, attribute values
    and image references at that point in time).

    Args:
        shop_id (UUID):
        product_id (UUID):
        revision_no (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        HTTPValidationError | RevisionDetail
    """

    return (
        await asyncio_detailed(
            shop_id=shop_id,
            product_id=product_id,
            revision_no=revision_no,
            client=client,
        )
    ).parsed
