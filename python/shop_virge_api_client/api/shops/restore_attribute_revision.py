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
    attribute_id: UUID,
    revision_no: int,
    *,
    force: bool | Unset = False,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["force"] = force

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/shops/{shop_id}/attributes/{attribute_id}/revisions/{revision_no}/restore".format(
            shop_id=quote(str(shop_id), safe=""),
            attribute_id=quote(str(attribute_id), safe=""),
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
    attribute_id: UUID,
    revision_no: int,
    *,
    client: AuthenticatedClient,
    force: bool | Unset = False,
) -> Response[HTTPValidationError | RestoreReport]:
    """Restore attribute to a revision

     Rolls the attribute back to the state captured in the given revision: name, unit, translations and
    its option set. Trashed options in the snapshot are restored, purged ones are recreated under their
    original id, and live options that are not in the snapshot are moved to the trash (their product
    values survive). Use `list_shop_revisions` with `entity_type=attribute` to find revisions. If the
    attribute was permanently purged, `force=true` (user credentials required) recreates it. The restore
    is recorded as a new revision. Read the returned report for what was resurrected, recreated or
    trashed.

    Args:
        shop_id (UUID):
        attribute_id (UUID):
        revision_no (int):
        force (bool | Unset): Recreate the attribute from the snapshot even if it was permanently
            purged (user credentials required). Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[HTTPValidationError | RestoreReport]
    """

    kwargs = _get_kwargs(
        shop_id=shop_id,
        attribute_id=attribute_id,
        revision_no=revision_no,
        force=force,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    shop_id: UUID,
    attribute_id: UUID,
    revision_no: int,
    *,
    client: AuthenticatedClient,
    force: bool | Unset = False,
) -> HTTPValidationError | RestoreReport | None:
    """Restore attribute to a revision

     Rolls the attribute back to the state captured in the given revision: name, unit, translations and
    its option set. Trashed options in the snapshot are restored, purged ones are recreated under their
    original id, and live options that are not in the snapshot are moved to the trash (their product
    values survive). Use `list_shop_revisions` with `entity_type=attribute` to find revisions. If the
    attribute was permanently purged, `force=true` (user credentials required) recreates it. The restore
    is recorded as a new revision. Read the returned report for what was resurrected, recreated or
    trashed.

    Args:
        shop_id (UUID):
        attribute_id (UUID):
        revision_no (int):
        force (bool | Unset): Recreate the attribute from the snapshot even if it was permanently
            purged (user credentials required). Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        HTTPValidationError | RestoreReport
    """

    return sync_detailed(
        shop_id=shop_id,
        attribute_id=attribute_id,
        revision_no=revision_no,
        client=client,
        force=force,
    ).parsed


async def asyncio_detailed(
    shop_id: UUID,
    attribute_id: UUID,
    revision_no: int,
    *,
    client: AuthenticatedClient,
    force: bool | Unset = False,
) -> Response[HTTPValidationError | RestoreReport]:
    """Restore attribute to a revision

     Rolls the attribute back to the state captured in the given revision: name, unit, translations and
    its option set. Trashed options in the snapshot are restored, purged ones are recreated under their
    original id, and live options that are not in the snapshot are moved to the trash (their product
    values survive). Use `list_shop_revisions` with `entity_type=attribute` to find revisions. If the
    attribute was permanently purged, `force=true` (user credentials required) recreates it. The restore
    is recorded as a new revision. Read the returned report for what was resurrected, recreated or
    trashed.

    Args:
        shop_id (UUID):
        attribute_id (UUID):
        revision_no (int):
        force (bool | Unset): Recreate the attribute from the snapshot even if it was permanently
            purged (user credentials required). Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[HTTPValidationError | RestoreReport]
    """

    kwargs = _get_kwargs(
        shop_id=shop_id,
        attribute_id=attribute_id,
        revision_no=revision_no,
        force=force,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    shop_id: UUID,
    attribute_id: UUID,
    revision_no: int,
    *,
    client: AuthenticatedClient,
    force: bool | Unset = False,
) -> HTTPValidationError | RestoreReport | None:
    """Restore attribute to a revision

     Rolls the attribute back to the state captured in the given revision: name, unit, translations and
    its option set. Trashed options in the snapshot are restored, purged ones are recreated under their
    original id, and live options that are not in the snapshot are moved to the trash (their product
    values survive). Use `list_shop_revisions` with `entity_type=attribute` to find revisions. If the
    attribute was permanently purged, `force=true` (user credentials required) recreates it. The restore
    is recorded as a new revision. Read the returned report for what was resurrected, recreated or
    trashed.

    Args:
        shop_id (UUID):
        attribute_id (UUID):
        revision_no (int):
        force (bool | Unset): Recreate the attribute from the snapshot even if it was permanently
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
            attribute_id=attribute_id,
            revision_no=revision_no,
            client=client,
            force=force,
        )
    ).parsed
