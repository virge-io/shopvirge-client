from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.my_shops_response import MyShopsResponse
from ...types import Response


def _get_kwargs() -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/shops/my-shops",
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> MyShopsResponse | None:
    if response.status_code == 200:
        response_200 = MyShopsResponse.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[MyShopsResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
) -> Response[MyShopsResponse]:
    """List shops and capabilities for the current user

     Returns the shops this user can manage, derived from their Cognito groups, plus capability flags the
    agent should use to tailor its welcome message and behaviour. Admins (group 'Admins') see all shops
    and have full write access. Tenant users see only the shop(s) whose ID matches one of their Cognito
    group names; their write access is also scoped to those shops. Each shop carries `languages`: which
    real language its `main`, `alt1` and `alt2` translation slots hold (`language_name`) and whether the
    alt storefront is `enabled`. Always call this first — before saying anything to the user.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[MyShopsResponse]
    """

    kwargs = _get_kwargs()

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
) -> MyShopsResponse | None:
    """List shops and capabilities for the current user

     Returns the shops this user can manage, derived from their Cognito groups, plus capability flags the
    agent should use to tailor its welcome message and behaviour. Admins (group 'Admins') see all shops
    and have full write access. Tenant users see only the shop(s) whose ID matches one of their Cognito
    group names; their write access is also scoped to those shops. Each shop carries `languages`: which
    real language its `main`, `alt1` and `alt2` translation slots hold (`language_name`) and whether the
    alt storefront is `enabled`. Always call this first — before saying anything to the user.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        MyShopsResponse
    """

    return sync_detailed(
        client=client,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
) -> Response[MyShopsResponse]:
    """List shops and capabilities for the current user

     Returns the shops this user can manage, derived from their Cognito groups, plus capability flags the
    agent should use to tailor its welcome message and behaviour. Admins (group 'Admins') see all shops
    and have full write access. Tenant users see only the shop(s) whose ID matches one of their Cognito
    group names; their write access is also scoped to those shops. Each shop carries `languages`: which
    real language its `main`, `alt1` and `alt2` translation slots hold (`language_name`) and whether the
    alt storefront is `enabled`. Always call this first — before saying anything to the user.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[MyShopsResponse]
    """

    kwargs = _get_kwargs()

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
) -> MyShopsResponse | None:
    """List shops and capabilities for the current user

     Returns the shops this user can manage, derived from their Cognito groups, plus capability flags the
    agent should use to tailor its welcome message and behaviour. Admins (group 'Admins') see all shops
    and have full write access. Tenant users see only the shop(s) whose ID matches one of their Cognito
    group names; their write access is also scoped to those shops. Each shop carries `languages`: which
    real language its `main`, `alt1` and `alt2` translation slots hold (`language_name`) and whether the
    alt storefront is `enabled`. Always call this first — before saying anything to the user.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        MyShopsResponse
    """

    return (
        await asyncio_detailed(
            client=client,
        )
    ).parsed
