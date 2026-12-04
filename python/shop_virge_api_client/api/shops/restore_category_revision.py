from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.http_validation_error import HTTPValidationError
from ...models.restore_report import RestoreReport
from ...types import UNSET, Response, Unset


def _get_kwargs(
    shop_id: UUID,
    category_id: UUID,
    revision_no: int,
    *,
    force: bool | Unset = False,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["force"] = force

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/shops/{shop_id}/categories/{category_id}/revisions/{revision_no}/restore".format(
            shop_id=quote(str(shop_id), safe=""),
            category_id=quote(str(category_id), safe=""),
            revision_no=quote(str(revision_no), safe=""),
        ),
        "params": params,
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
    category_id: UUID,
    revision_no: int,
    *,
    client: AuthenticatedClient,
    force: bool | Unset = False,
) -> Response[HTTPValidationError | RestoreReport]:
    """Restore category to a revision

     Rolls the category back to the state captured in the given revision: fields, translations and image
    references. Products are not touched — use `restore_category` for a trashed category with its
    product batch, or per-product revision restores to reattach detached products. If the category was
    permanently purged, `force=true` (user credentials required) recreates it under its original id. The
    restore is recorded as a new revision.

    Args:
        shop_id (UUID):
        category_id (UUID):
        revision_no (int):
        force (bool | Unset): Recreate the category from the snapshot even if it was permanently
            purged (user credentials required). Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[HTTPValidationError | RestoreReport]
    """

    kwargs = _get_kwargs(
        shop_id=shop_id,
        category_id=category_id,
        revision_no=revision_no,
        force=force,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    shop_id: UUID,
    category_id: UUID,
    revision_no: int,
    *,
    client: AuthenticatedClient,
    force: bool | Unset = False,
) -> HTTPValidationError | RestoreReport | None:
    """Restore category to a revision

     Rolls the category back to the state captured in the given revision: fields, translations and image
    references. Products are not touched — use `restore_category` for a trashed category with its
    product batch, or per-product revision restores to reattach detached products. If the category was
    permanently purged, `force=true` (user credentials required) recreates it under its original id. The
    restore is recorded as a new revision.

    Args:
        shop_id (UUID):
        category_id (UUID):
        revision_no (int):
        force (bool | Unset): Recreate the category from the snapshot even if it was permanently
            purged (user credentials required). Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        HTTPValidationError | RestoreReport
    """

    return sync_detailed(
        shop_id=shop_id,
        category_id=category_id,
        revision_no=revision_no,
        client=client,
        force=force,
    ).parsed


async def asyncio_detailed(
    shop_id: UUID,
    category_id: UUID,
    revision_no: int,
    *,
    client: AuthenticatedClient,
    force: bool | Unset = False,
) -> Response[HTTPValidationError | RestoreReport]:
    """Restore category to a revision

     Rolls the category back to the state captured in the given revision: fields, translations and image
    references. Products are not touched — use `restore_category` for a trashed category with its
    product batch, or per-product revision restores to reattach detached products. If the category was
    permanently purged, `force=true` (user credentials required) recreates it under its original id. The
    restore is recorded as a new revision.

    Args:
        shop_id (UUID):
        category_id (UUID):
        revision_no (int):
        force (bool | Unset): Recreate the category from the snapshot even if it was permanently
            purged (user credentials required). Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[HTTPValidationError | RestoreReport]
    """

    kwargs = _get_kwargs(
        shop_id=shop_id,
        category_id=category_id,
        revision_no=revision_no,
        force=force,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    shop_id: UUID,
    category_id: UUID,
    revision_no: int,
    *,
    client: AuthenticatedClient,
    force: bool | Unset = False,
) -> HTTPValidationError | RestoreReport | None:
    """Restore category to a revision

     Rolls the category back to the state captured in the given revision: fields, translations and image
    references. Products are not touched — use `restore_category` for a trashed category with its
    product batch, or per-product revision restores to reattach detached products. If the category was
    permanently purged, `force=true` (user credentials required) recreates it under its original id. The
    restore is recorded as a new revision.

    Args:
        shop_id (UUID):
        category_id (UUID):
        revision_no (int):
        force (bool | Unset): Recreate the category from the snapshot even if it was permanently
            purged (user credentials required). Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        HTTPValidationError | RestoreReport
    """

    return (
        await asyncio_detailed(
            shop_id=shop_id,
            category_id=category_id,
            revision_no=revision_no,
            client=client,
            force=force,
        )
    ).parsed
