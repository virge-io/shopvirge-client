from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.http_validation_error import HTTPValidationError
from ...models.revision_summary import RevisionSummary
from ...types import UNSET, Response, Unset


def _get_kwargs(
    shop_id: UUID,
    *,
    entity_type: None | str | Unset = UNSET,
    entity_id: None | Unset | UUID = UNSET,
    action: None | str | Unset = UNSET,
    source: None | str | Unset = UNSET,
    created_by: None | str | Unset = UNSET,
    skip: int | Unset = 0,
    limit: int | Unset = 50,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_entity_type: None | str | Unset
    if isinstance(entity_type, Unset):
        json_entity_type = UNSET
    else:
        json_entity_type = entity_type
    params["entity_type"] = json_entity_type

    json_entity_id: None | str | Unset
    if isinstance(entity_id, Unset):
        json_entity_id = UNSET
    elif isinstance(entity_id, UUID):
        json_entity_id = str(entity_id)
    else:
        json_entity_id = entity_id
    params["entity_id"] = json_entity_id

    json_action: None | str | Unset
    if isinstance(action, Unset):
        json_action = UNSET
    else:
        json_action = action
    params["action"] = json_action

    json_source: None | str | Unset
    if isinstance(source, Unset):
        json_source = UNSET
    else:
        json_source = source
    params["source"] = json_source

    json_created_by: None | str | Unset
    if isinstance(created_by, Unset):
        json_created_by = UNSET
    else:
        json_created_by = created_by
    params["created_by"] = json_created_by

    params["skip"] = skip

    params["limit"] = limit

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/shops/{shop_id}/revisions".format(
            shop_id=quote(str(shop_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> HTTPValidationError | list[RevisionSummary] | None:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in _response_200:
            response_200_item = RevisionSummary.from_dict(response_200_item_data)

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
) -> Response[HTTPValidationError | list[RevisionSummary]]:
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
    entity_type: None | str | Unset = UNSET,
    entity_id: None | Unset | UUID = UNSET,
    action: None | str | Unset = UNSET,
    source: None | str | Unset = UNSET,
    created_by: None | str | Unset = UNSET,
    skip: int | Unset = 0,
    limit: int | Unset = 50,
) -> Response[HTTPValidationError | list[RevisionSummary]]:
    """List all revisions in a shop

     Shop-wide change feed: every recorded revision of every product, category, tag and attribute, newest
    first. Supports filtering by `entity_type` (product | category | tag | attribute), `entity_id`,
    `action` (create | update | delete | restore | baseline), `source` (rest | mcp) and `created_by`,
    plus `skip`/`limit` pagination (the total is returned in the Content-Range header). Use
    `get_revision` to inspect a revision's full snapshot.

    Args:
        shop_id (UUID):
        entity_type (None | str | Unset): Filter: product | category | tag | attribute.
        entity_id (None | Unset | UUID): Filter on one specific entity.
        action (None | str | Unset): Filter: create | update | delete | restore | baseline.
        source (None | str | Unset): Filter: rest | mcp.
        created_by (None | str | Unset): Filter on actor, e.g. "api_key:<uuid>" or
            "cognito:<sub>".
        skip (int | Unset):  Default: 0.
        limit (int | Unset):  Default: 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[HTTPValidationError | list[RevisionSummary]]
    """

    kwargs = _get_kwargs(
        shop_id=shop_id,
        entity_type=entity_type,
        entity_id=entity_id,
        action=action,
        source=source,
        created_by=created_by,
        skip=skip,
        limit=limit,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    shop_id: UUID,
    *,
    client: AuthenticatedClient,
    entity_type: None | str | Unset = UNSET,
    entity_id: None | Unset | UUID = UNSET,
    action: None | str | Unset = UNSET,
    source: None | str | Unset = UNSET,
    created_by: None | str | Unset = UNSET,
    skip: int | Unset = 0,
    limit: int | Unset = 50,
) -> HTTPValidationError | list[RevisionSummary] | None:
    """List all revisions in a shop

     Shop-wide change feed: every recorded revision of every product, category, tag and attribute, newest
    first. Supports filtering by `entity_type` (product | category | tag | attribute), `entity_id`,
    `action` (create | update | delete | restore | baseline), `source` (rest | mcp) and `created_by`,
    plus `skip`/`limit` pagination (the total is returned in the Content-Range header). Use
    `get_revision` to inspect a revision's full snapshot.

    Args:
        shop_id (UUID):
        entity_type (None | str | Unset): Filter: product | category | tag | attribute.
        entity_id (None | Unset | UUID): Filter on one specific entity.
        action (None | str | Unset): Filter: create | update | delete | restore | baseline.
        source (None | str | Unset): Filter: rest | mcp.
        created_by (None | str | Unset): Filter on actor, e.g. "api_key:<uuid>" or
            "cognito:<sub>".
        skip (int | Unset):  Default: 0.
        limit (int | Unset):  Default: 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        HTTPValidationError | list[RevisionSummary]
    """

    return sync_detailed(
        shop_id=shop_id,
        client=client,
        entity_type=entity_type,
        entity_id=entity_id,
        action=action,
        source=source,
        created_by=created_by,
        skip=skip,
        limit=limit,
    ).parsed


async def asyncio_detailed(
    shop_id: UUID,
    *,
    client: AuthenticatedClient,
    entity_type: None | str | Unset = UNSET,
    entity_id: None | Unset | UUID = UNSET,
    action: None | str | Unset = UNSET,
    source: None | str | Unset = UNSET,
    created_by: None | str | Unset = UNSET,
    skip: int | Unset = 0,
    limit: int | Unset = 50,
) -> Response[HTTPValidationError | list[RevisionSummary]]:
    """List all revisions in a shop

     Shop-wide change feed: every recorded revision of every product, category, tag and attribute, newest
    first. Supports filtering by `entity_type` (product | category | tag | attribute), `entity_id`,
    `action` (create | update | delete | restore | baseline), `source` (rest | mcp) and `created_by`,
    plus `skip`/`limit` pagination (the total is returned in the Content-Range header). Use
    `get_revision` to inspect a revision's full snapshot.

    Args:
        shop_id (UUID):
        entity_type (None | str | Unset): Filter: product | category | tag | attribute.
        entity_id (None | Unset | UUID): Filter on one specific entity.
        action (None | str | Unset): Filter: create | update | delete | restore | baseline.
        source (None | str | Unset): Filter: rest | mcp.
        created_by (None | str | Unset): Filter on actor, e.g. "api_key:<uuid>" or
            "cognito:<sub>".
        skip (int | Unset):  Default: 0.
        limit (int | Unset):  Default: 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[HTTPValidationError | list[RevisionSummary]]
    """

    kwargs = _get_kwargs(
        shop_id=shop_id,
        entity_type=entity_type,
        entity_id=entity_id,
        action=action,
        source=source,
        created_by=created_by,
        skip=skip,
        limit=limit,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    shop_id: UUID,
    *,
    client: AuthenticatedClient,
    entity_type: None | str | Unset = UNSET,
    entity_id: None | Unset | UUID = UNSET,
    action: None | str | Unset = UNSET,
    source: None | str | Unset = UNSET,
    created_by: None | str | Unset = UNSET,
    skip: int | Unset = 0,
    limit: int | Unset = 50,
) -> HTTPValidationError | list[RevisionSummary] | None:
    """List all revisions in a shop

     Shop-wide change feed: every recorded revision of every product, category, tag and attribute, newest
    first. Supports filtering by `entity_type` (product | category | tag | attribute), `entity_id`,
    `action` (create | update | delete | restore | baseline), `source` (rest | mcp) and `created_by`,
    plus `skip`/`limit` pagination (the total is returned in the Content-Range header). Use
    `get_revision` to inspect a revision's full snapshot.

    Args:
        shop_id (UUID):
        entity_type (None | str | Unset): Filter: product | category | tag | attribute.
        entity_id (None | Unset | UUID): Filter on one specific entity.
        action (None | str | Unset): Filter: create | update | delete | restore | baseline.
        source (None | str | Unset): Filter: rest | mcp.
        created_by (None | str | Unset): Filter on actor, e.g. "api_key:<uuid>" or
            "cognito:<sub>".
        skip (int | Unset):  Default: 0.
        limit (int | Unset):  Default: 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        HTTPValidationError | list[RevisionSummary]
    """

    return (
        await asyncio_detailed(
            shop_id=shop_id,
            client=client,
            entity_type=entity_type,
            entity_id=entity_id,
            action=action,
            source=source,
            created_by=created_by,
            skip=skip,
            limit=limit,
        )
    ).parsed
