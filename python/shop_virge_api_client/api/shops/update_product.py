from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.http_validation_error import HTTPValidationError
from ...models.product_update import ProductUpdate
from ...types import Response


def _get_kwargs(
    shop_id: UUID,
    product_id: UUID,
    *,
    body: ProductUpdate,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/shops/{shop_id}/products/{product_id}".format(
            shop_id=quote(str(shop_id), safe=""),
            product_id=quote(str(product_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | HTTPValidationError | None:
    if response.status_code == 201:
        response_201 = response.json()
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
) -> Response[Any | HTTPValidationError]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    shop_id: UUID,
    product_id: UUID,
    *,
    client: AuthenticatedClient,
    body: ProductUpdate,
) -> Response[Any | HTTPValidationError]:
    """Update product

     Partially update a product. Send ONLY the fields you want to change; omitted fields are left
    untouched. Names and descriptions live in the nested `translation` object and can also be sent
    partially. `image_1`-`image_6` are S3 object keys: to add or replace a picture call
    `create_product_image_upload`, upload the file to the returned URL, then set the returned `key`
    here; send null or an empty string to clear a slot.

    Args:
        shop_id (UUID):
        product_id (UUID):
        body (ProductUpdate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | HTTPValidationError]
    """

    kwargs = _get_kwargs(
        shop_id=shop_id,
        product_id=product_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    shop_id: UUID,
    product_id: UUID,
    *,
    client: AuthenticatedClient,
    body: ProductUpdate,
) -> Any | HTTPValidationError | None:
    """Update product

     Partially update a product. Send ONLY the fields you want to change; omitted fields are left
    untouched. Names and descriptions live in the nested `translation` object and can also be sent
    partially. `image_1`-`image_6` are S3 object keys: to add or replace a picture call
    `create_product_image_upload`, upload the file to the returned URL, then set the returned `key`
    here; send null or an empty string to clear a slot.

    Args:
        shop_id (UUID):
        product_id (UUID):
        body (ProductUpdate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | HTTPValidationError
    """

    return sync_detailed(
        shop_id=shop_id,
        product_id=product_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    shop_id: UUID,
    product_id: UUID,
    *,
    client: AuthenticatedClient,
    body: ProductUpdate,
) -> Response[Any | HTTPValidationError]:
    """Update product

     Partially update a product. Send ONLY the fields you want to change; omitted fields are left
    untouched. Names and descriptions live in the nested `translation` object and can also be sent
    partially. `image_1`-`image_6` are S3 object keys: to add or replace a picture call
    `create_product_image_upload`, upload the file to the returned URL, then set the returned `key`
    here; send null or an empty string to clear a slot.

    Args:
        shop_id (UUID):
        product_id (UUID):
        body (ProductUpdate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | HTTPValidationError]
    """

    kwargs = _get_kwargs(
        shop_id=shop_id,
        product_id=product_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    shop_id: UUID,
    product_id: UUID,
    *,
    client: AuthenticatedClient,
    body: ProductUpdate,
) -> Any | HTTPValidationError | None:
    """Update product

     Partially update a product. Send ONLY the fields you want to change; omitted fields are left
    untouched. Names and descriptions live in the nested `translation` object and can also be sent
    partially. `image_1`-`image_6` are S3 object keys: to add or replace a picture call
    `create_product_image_upload`, upload the file to the returned URL, then set the returned `key`
    here; send null or an empty string to clear a slot.

    Args:
        shop_id (UUID):
        product_id (UUID):
        body (ProductUpdate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | HTTPValidationError
    """

    return (
        await asyncio_detailed(
            shop_id=shop_id,
            product_id=product_id,
            client=client,
            body=body,
        )
    ).parsed
