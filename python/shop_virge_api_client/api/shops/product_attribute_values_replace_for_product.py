from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.http_validation_error import HTTPValidationError
from ...models.product_attribute_option_selection_replace import (
    ProductAttributeOptionSelectionReplace,
)
from ...types import Response


def _get_kwargs(
    shop_id: UUID,
    product_id: UUID,
    *,
    body: ProductAttributeOptionSelectionReplace,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/shops/{shop_id}/product-attribute-values/{product_id}".format(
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
    product_id: UUID,
    *,
    client: AuthenticatedClient,
    body: ProductAttributeOptionSelectionReplace,
) -> Response[Any | HTTPValidationError]:
    """Replace product attribute values for product

     New version of selected options endpoint addressed by product_id in the path.

    This endpoint now accepts option_ids that may belong to different attributes.
    Requirements/validations:
      - product_id (path) must belong to the shop
      - option_ids must be a non-empty list
      - all option_ids must exist
      - every inferred attribute (from the options) must belong to the shop
      - for each inferred attribute, set selected options for (product_id, attribute) to exactly
        the provided option_ids that belong to that attribute

    Args:
        shop_id (UUID):
        product_id (UUID):
        body (ProductAttributeOptionSelectionReplace): Payload for creating or replacing selected
            attribute options for a product.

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
    body: ProductAttributeOptionSelectionReplace,
) -> Any | HTTPValidationError | None:
    """Replace product attribute values for product

     New version of selected options endpoint addressed by product_id in the path.

    This endpoint now accepts option_ids that may belong to different attributes.
    Requirements/validations:
      - product_id (path) must belong to the shop
      - option_ids must be a non-empty list
      - all option_ids must exist
      - every inferred attribute (from the options) must belong to the shop
      - for each inferred attribute, set selected options for (product_id, attribute) to exactly
        the provided option_ids that belong to that attribute

    Args:
        shop_id (UUID):
        product_id (UUID):
        body (ProductAttributeOptionSelectionReplace): Payload for creating or replacing selected
            attribute options for a product.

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
    body: ProductAttributeOptionSelectionReplace,
) -> Response[Any | HTTPValidationError]:
    """Replace product attribute values for product

     New version of selected options endpoint addressed by product_id in the path.

    This endpoint now accepts option_ids that may belong to different attributes.
    Requirements/validations:
      - product_id (path) must belong to the shop
      - option_ids must be a non-empty list
      - all option_ids must exist
      - every inferred attribute (from the options) must belong to the shop
      - for each inferred attribute, set selected options for (product_id, attribute) to exactly
        the provided option_ids that belong to that attribute

    Args:
        shop_id (UUID):
        product_id (UUID):
        body (ProductAttributeOptionSelectionReplace): Payload for creating or replacing selected
            attribute options for a product.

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
    body: ProductAttributeOptionSelectionReplace,
) -> Any | HTTPValidationError | None:
    """Replace product attribute values for product

     New version of selected options endpoint addressed by product_id in the path.

    This endpoint now accepts option_ids that may belong to different attributes.
    Requirements/validations:
      - product_id (path) must belong to the shop
      - option_ids must be a non-empty list
      - all option_ids must exist
      - every inferred attribute (from the options) must belong to the shop
      - for each inferred attribute, set selected options for (product_id, attribute) to exactly
        the provided option_ids that belong to that attribute

    Args:
        shop_id (UUID):
        product_id (UUID):
        body (ProductAttributeOptionSelectionReplace): Payload for creating or replacing selected
            attribute options for a product.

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
