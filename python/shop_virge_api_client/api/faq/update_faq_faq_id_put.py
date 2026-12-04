from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.faq_update import FaqUpdate
from ...models.faq_updated import FaqUpdated
from ...models.http_validation_error import HTTPValidationError
from ...types import Response


def _get_kwargs(
    faq_id: UUID,
    *,
    body: FaqUpdate,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/faq/{faq_id}".format(
            faq_id=quote(str(faq_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> FaqUpdated | HTTPValidationError | None:
    if response.status_code == 201:
        response_201 = FaqUpdated.from_dict(response.json())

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
) -> Response[FaqUpdated | HTTPValidationError]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    faq_id: UUID,
    *,
    client: AuthenticatedClient,
    body: FaqUpdate,
) -> Response[FaqUpdated | HTTPValidationError]:
    """Update FAQ entry

     Update an existing FAQ entry's question, answer, or category. Returns 409 if another entry already
    uses the same question.

    Args:
        faq_id (UUID):
        body (FaqUpdate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[FaqUpdated | HTTPValidationError]
    """

    kwargs = _get_kwargs(
        faq_id=faq_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    faq_id: UUID,
    *,
    client: AuthenticatedClient,
    body: FaqUpdate,
) -> FaqUpdated | HTTPValidationError | None:
    """Update FAQ entry

     Update an existing FAQ entry's question, answer, or category. Returns 409 if another entry already
    uses the same question.

    Args:
        faq_id (UUID):
        body (FaqUpdate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        FaqUpdated | HTTPValidationError
    """

    return sync_detailed(
        faq_id=faq_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    faq_id: UUID,
    *,
    client: AuthenticatedClient,
    body: FaqUpdate,
) -> Response[FaqUpdated | HTTPValidationError]:
    """Update FAQ entry

     Update an existing FAQ entry's question, answer, or category. Returns 409 if another entry already
    uses the same question.

    Args:
        faq_id (UUID):
        body (FaqUpdate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[FaqUpdated | HTTPValidationError]
    """

    kwargs = _get_kwargs(
        faq_id=faq_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    faq_id: UUID,
    *,
    client: AuthenticatedClient,
    body: FaqUpdate,
) -> FaqUpdated | HTTPValidationError | None:
    """Update FAQ entry

     Update an existing FAQ entry's question, answer, or category. Returns 409 if another entry already
    uses the same question.

    Args:
        faq_id (UUID):
        body (FaqUpdate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        FaqUpdated | HTTPValidationError
    """

    return (
        await asyncio_detailed(
            faq_id=faq_id,
            client=client,
            body=body,
        )
    ).parsed
