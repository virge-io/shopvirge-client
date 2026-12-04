from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.http_validation_error import HTTPValidationError
from ...models.new_form_forms_form_key_post_body_item import (
    NewFormFormsFormKeyPostBodyItem,
)
from ...models.new_form_forms_form_key_post_response_new_form_forms_form_key_post import (
    NewFormFormsFormKeyPostResponseNewFormFormsFormKeyPost,
)
from ...types import UNSET, Response, Unset


def _get_kwargs(
    form_key: str,
    *,
    body: list[NewFormFormsFormKeyPostBodyItem],
    shop_id: None | Unset | UUID = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    params: dict[str, Any] = {}

    json_shop_id: None | str | Unset
    if isinstance(shop_id, Unset):
        json_shop_id = UNSET
    elif isinstance(shop_id, UUID):
        json_shop_id = str(shop_id)
    else:
        json_shop_id = shop_id
    params["shop_id"] = json_shop_id

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/forms/{form_key}".format(
            form_key=quote(str(form_key), safe=""),
        ),
        "params": params,
    }

    _kwargs["json"] = []
    for body_item_data in body:
        body_item = body_item_data.to_dict()
        _kwargs["json"].append(body_item)

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> (
    HTTPValidationError | NewFormFormsFormKeyPostResponseNewFormFormsFormKeyPost | None
):
    if response.status_code == 201:
        response_201 = NewFormFormsFormKeyPostResponseNewFormFormsFormKeyPost.from_dict(
            response.json()
        )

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
) -> Response[
    HTTPValidationError | NewFormFormsFormKeyPostResponseNewFormFormsFormKeyPost
]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    form_key: str,
    *,
    client: AuthenticatedClient,
    body: list[NewFormFormsFormKeyPostBodyItem],
    shop_id: None | Unset | UUID = UNSET,
) -> Response[
    HTTPValidationError | NewFormFormsFormKeyPostResponseNewFormFormsFormKeyPost
]:
    """New Form

    Args:
        form_key (str):
        shop_id (None | Unset | UUID):
        body (list[NewFormFormsFormKeyPostBodyItem]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[HTTPValidationError | NewFormFormsFormKeyPostResponseNewFormFormsFormKeyPost]
    """

    kwargs = _get_kwargs(
        form_key=form_key,
        body=body,
        shop_id=shop_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    form_key: str,
    *,
    client: AuthenticatedClient,
    body: list[NewFormFormsFormKeyPostBodyItem],
    shop_id: None | Unset | UUID = UNSET,
) -> (
    HTTPValidationError | NewFormFormsFormKeyPostResponseNewFormFormsFormKeyPost | None
):
    """New Form

    Args:
        form_key (str):
        shop_id (None | Unset | UUID):
        body (list[NewFormFormsFormKeyPostBodyItem]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        HTTPValidationError | NewFormFormsFormKeyPostResponseNewFormFormsFormKeyPost
    """

    return sync_detailed(
        form_key=form_key,
        client=client,
        body=body,
        shop_id=shop_id,
    ).parsed


async def asyncio_detailed(
    form_key: str,
    *,
    client: AuthenticatedClient,
    body: list[NewFormFormsFormKeyPostBodyItem],
    shop_id: None | Unset | UUID = UNSET,
) -> Response[
    HTTPValidationError | NewFormFormsFormKeyPostResponseNewFormFormsFormKeyPost
]:
    """New Form

    Args:
        form_key (str):
        shop_id (None | Unset | UUID):
        body (list[NewFormFormsFormKeyPostBodyItem]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[HTTPValidationError | NewFormFormsFormKeyPostResponseNewFormFormsFormKeyPost]
    """

    kwargs = _get_kwargs(
        form_key=form_key,
        body=body,
        shop_id=shop_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    form_key: str,
    *,
    client: AuthenticatedClient,
    body: list[NewFormFormsFormKeyPostBodyItem],
    shop_id: None | Unset | UUID = UNSET,
) -> (
    HTTPValidationError | NewFormFormsFormKeyPostResponseNewFormFormsFormKeyPost | None
):
    """New Form

    Args:
        form_key (str):
        shop_id (None | Unset | UUID):
        body (list[NewFormFormsFormKeyPostBodyItem]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        HTTPValidationError | NewFormFormsFormKeyPostResponseNewFormFormsFormKeyPost
    """

    return (
        await asyncio_detailed(
            form_key=form_key,
            client=client,
            body=body,
            shop_id=shop_id,
        )
    ).parsed
