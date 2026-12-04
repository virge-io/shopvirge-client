from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.create_payment_intent_shops_shop_id_stripe_post_response_create_payment_intent_shops_shop_id_stripe_post import (
    CreatePaymentIntentShopsShopIdStripePostResponseCreatePaymentIntentShopsShopIdStripePost,
)
from ...models.http_validation_error import HTTPValidationError
from ...types import UNSET, Response


def _get_kwargs(
    shop_id: UUID,
    *,
    order_id: UUID,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_order_id = str(order_id)
    params["order_id"] = json_order_id

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/shops/{shop_id}/stripe/".format(
            shop_id=quote(str(shop_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> (
    CreatePaymentIntentShopsShopIdStripePostResponseCreatePaymentIntentShopsShopIdStripePost
    | HTTPValidationError
    | None
):
    if response.status_code == 201:
        response_201 = CreatePaymentIntentShopsShopIdStripePostResponseCreatePaymentIntentShopsShopIdStripePost.from_dict(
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
    CreatePaymentIntentShopsShopIdStripePostResponseCreatePaymentIntentShopsShopIdStripePost
    | HTTPValidationError
]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    shop_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    order_id: UUID,
) -> Response[
    CreatePaymentIntentShopsShopIdStripePostResponseCreatePaymentIntentShopsShopIdStripePost
    | HTTPValidationError
]:
    """Create payment intent

     Create a Stripe PaymentIntent for a one-time purchase. Uses the shop's own `stripe_secret_key` and
    the total saved on the order. Returns a `clientSecret` to complete the payment on the frontend.

    Args:
        shop_id (UUID):
        order_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreatePaymentIntentShopsShopIdStripePostResponseCreatePaymentIntentShopsShopIdStripePost | HTTPValidationError]
    """

    kwargs = _get_kwargs(
        shop_id=shop_id,
        order_id=order_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    shop_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    order_id: UUID,
) -> (
    CreatePaymentIntentShopsShopIdStripePostResponseCreatePaymentIntentShopsShopIdStripePost
    | HTTPValidationError
    | None
):
    """Create payment intent

     Create a Stripe PaymentIntent for a one-time purchase. Uses the shop's own `stripe_secret_key` and
    the total saved on the order. Returns a `clientSecret` to complete the payment on the frontend.

    Args:
        shop_id (UUID):
        order_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreatePaymentIntentShopsShopIdStripePostResponseCreatePaymentIntentShopsShopIdStripePost | HTTPValidationError
    """

    return sync_detailed(
        shop_id=shop_id,
        client=client,
        order_id=order_id,
    ).parsed


async def asyncio_detailed(
    shop_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    order_id: UUID,
) -> Response[
    CreatePaymentIntentShopsShopIdStripePostResponseCreatePaymentIntentShopsShopIdStripePost
    | HTTPValidationError
]:
    """Create payment intent

     Create a Stripe PaymentIntent for a one-time purchase. Uses the shop's own `stripe_secret_key` and
    the total saved on the order. Returns a `clientSecret` to complete the payment on the frontend.

    Args:
        shop_id (UUID):
        order_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreatePaymentIntentShopsShopIdStripePostResponseCreatePaymentIntentShopsShopIdStripePost | HTTPValidationError]
    """

    kwargs = _get_kwargs(
        shop_id=shop_id,
        order_id=order_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    shop_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    order_id: UUID,
) -> (
    CreatePaymentIntentShopsShopIdStripePostResponseCreatePaymentIntentShopsShopIdStripePost
    | HTTPValidationError
    | None
):
    """Create payment intent

     Create a Stripe PaymentIntent for a one-time purchase. Uses the shop's own `stripe_secret_key` and
    the total saved on the order. Returns a `clientSecret` to complete the payment on the frontend.

    Args:
        shop_id (UUID):
        order_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreatePaymentIntentShopsShopIdStripePostResponseCreatePaymentIntentShopsShopIdStripePost | HTTPValidationError
    """

    return (
        await asyncio_detailed(
            shop_id=shop_id,
            client=client,
            order_id=order_id,
        )
    ).parsed
