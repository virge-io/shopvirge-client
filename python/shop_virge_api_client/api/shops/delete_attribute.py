from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.http_validation_error import HTTPValidationError
from ...types import UNSET, Response, Unset


def _get_kwargs(
    shop_id: UUID,
    attribute_id: UUID,
    *,
    force: bool | Unset = False,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["force"] = force

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/shops/{shop_id}/attributes/{attribute_id}".format(
            shop_id=quote(str(shop_id), safe=""),
            attribute_id=quote(str(attribute_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | HTTPValidationError | None:
    if response.status_code == 204:
        response_204 = cast(Any, None)
        return response_204

    if response.status_code == 422:
        response_422 = HTTPValidationError.from_dict(response.json())

        return response_422

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | HTTPValidationError]:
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
    force: bool | Unset = False,
) -> Response[Any | HTTPValidationError]:
    """Delete attribute (moves to trash)

     Moves an attribute to the trash: it disappears from listings but existing product values keep their
    data, so restoring the attribute brings everything back. This action is reversible. Only
    `force=true` permanently purges the attribute (fails with 409 while products still use it); that is
    irreversible and requires user (Cognito) credentials — API keys get 403.

    Args:
        shop_id (UUID):
        attribute_id (UUID):
        force (bool | Unset): Permanently purge instead of moving to trash. Irreversible. Default:
            False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | HTTPValidationError]
    """

    kwargs = _get_kwargs(
        shop_id=shop_id,
        attribute_id=attribute_id,
        force=force,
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
    force: bool | Unset = False,
) -> Any | HTTPValidationError | None:
    """Delete attribute (moves to trash)

     Moves an attribute to the trash: it disappears from listings but existing product values keep their
    data, so restoring the attribute brings everything back. This action is reversible. Only
    `force=true` permanently purges the attribute (fails with 409 while products still use it); that is
    irreversible and requires user (Cognito) credentials — API keys get 403.

    Args:
        shop_id (UUID):
        attribute_id (UUID):
        force (bool | Unset): Permanently purge instead of moving to trash. Irreversible. Default:
            False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | HTTPValidationError
    """

    return sync_detailed(
        shop_id=shop_id,
        attribute_id=attribute_id,
        client=client,
        force=force,
    ).parsed


async def asyncio_detailed(
    shop_id: UUID,
    attribute_id: UUID,
    *,
    client: AuthenticatedClient,
    force: bool | Unset = False,
) -> Response[Any | HTTPValidationError]:
    """Delete attribute (moves to trash)

     Moves an attribute to the trash: it disappears from listings but existing product values keep their
    data, so restoring the attribute brings everything back. This action is reversible. Only
    `force=true` permanently purges the attribute (fails with 409 while products still use it); that is
    irreversible and requires user (Cognito) credentials — API keys get 403.

    Args:
        shop_id (UUID):
        attribute_id (UUID):
        force (bool | Unset): Permanently purge instead of moving to trash. Irreversible. Default:
            False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | HTTPValidationError]
    """

    kwargs = _get_kwargs(
        shop_id=shop_id,
        attribute_id=attribute_id,
        force=force,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    shop_id: UUID,
    attribute_id: UUID,
    *,
    client: AuthenticatedClient,
    force: bool | Unset = False,
) -> Any | HTTPValidationError | None:
    """Delete attribute (moves to trash)

     Moves an attribute to the trash: it disappears from listings but existing product values keep their
    data, so restoring the attribute brings everything back. This action is reversible. Only
    `force=true` permanently purges the attribute (fails with 409 while products still use it); that is
    irreversible and requires user (Cognito) credentials — API keys get 403.

    Args:
        shop_id (UUID):
        attribute_id (UUID):
        force (bool | Unset): Permanently purge instead of moving to trash. Irreversible. Default:
            False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | HTTPValidationError
    """

    return (
        await asyncio_detailed(
            shop_id=shop_id,
            attribute_id=attribute_id,
            client=client,
            force=force,
        )
    ).parsed
