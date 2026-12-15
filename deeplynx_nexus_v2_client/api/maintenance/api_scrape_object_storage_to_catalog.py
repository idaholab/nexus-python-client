# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED.

from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.problem_details import ProblemDetails
from ...types import UNSET, Response, Unset


def _get_kwargs(
    object_storage_id: int,
    *,
    after_cursor: str | Unset = UNSET,
    batch_size: int | str = 500,
    max_batches: int | str = 5,
    sensitivity_label_ids: list[int | str] | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["afterCursor"] = after_cursor

    json_batch_size: int | str
    json_batch_size = batch_size
    params["batchSize"] = json_batch_size

    json_max_batches: int | str
    json_max_batches = max_batches
    params["maxBatches"] = json_max_batches

    json_sensitivity_label_ids: list[int | str] | Unset = UNSET
    if not isinstance(sensitivity_label_ids, Unset):
        json_sensitivity_label_ids = []
        for sensitivity_label_ids_item_data in sensitivity_label_ids:
            sensitivity_label_ids_item: int | str
            sensitivity_label_ids_item = sensitivity_label_ids_item_data
            json_sensitivity_label_ids.append(sensitivity_label_ids_item)

    params["sensitivityLabelIds"] = json_sensitivity_label_ids

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/maintenance/object-storages/{object_storage_id}/scrape".format(
            object_storage_id=quote(str(object_storage_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Any | ProblemDetails | None:
    if response.status_code == 200:
        response_200 = cast(Any, None)
        return response_200

    if response.status_code == 401:
        response_401 = ProblemDetails.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = ProblemDetails.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = ProblemDetails.from_dict(response.json())

        return response_404

    if response.status_code == 409:
        response_409 = ProblemDetails.from_dict(response.json())

        return response_409

    if response.status_code == 500:
        response_500 = ProblemDetails.from_dict(response.json())

        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | ProblemDetails]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    object_storage_id: int,
    *,
    client: AuthenticatedClient | Client,
    after_cursor: str | Unset = UNSET,
    batch_size: int | str = 500,
    max_batches: int | str = 5,
    sensitivity_label_ids: list[int | str] | Unset = UNSET,
) -> Response[Any | ProblemDetails]:
    """
    Args:
        object_storage_id (int):
        after_cursor (str | Unset):
        batch_size (int | str):  Default: 500.
        max_batches (int | str):  Default: 5.
        sensitivity_label_ids (list[int | str] | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | ProblemDetails]
    """

    kwargs = _get_kwargs(
        object_storage_id=object_storage_id,
        after_cursor=after_cursor,
        batch_size=batch_size,
        max_batches=max_batches,
        sensitivity_label_ids=sensitivity_label_ids,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    object_storage_id: int,
    *,
    client: AuthenticatedClient | Client,
    after_cursor: str | Unset = UNSET,
    batch_size: int | str = 500,
    max_batches: int | str = 5,
    sensitivity_label_ids: list[int | str] | Unset = UNSET,
) -> Any | ProblemDetails | None:
    """
    Args:
        object_storage_id (int):
        after_cursor (str | Unset):
        batch_size (int | str):  Default: 500.
        max_batches (int | str):  Default: 5.
        sensitivity_label_ids (list[int | str] | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | ProblemDetails
    """

    return sync_detailed(
        object_storage_id=object_storage_id,
        client=client,
        after_cursor=after_cursor,
        batch_size=batch_size,
        max_batches=max_batches,
        sensitivity_label_ids=sensitivity_label_ids,
    ).parsed


async def asyncio_detailed(
    object_storage_id: int,
    *,
    client: AuthenticatedClient | Client,
    after_cursor: str | Unset = UNSET,
    batch_size: int | str = 500,
    max_batches: int | str = 5,
    sensitivity_label_ids: list[int | str] | Unset = UNSET,
) -> Response[Any | ProblemDetails]:
    """
    Args:
        object_storage_id (int):
        after_cursor (str | Unset):
        batch_size (int | str):  Default: 500.
        max_batches (int | str):  Default: 5.
        sensitivity_label_ids (list[int | str] | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | ProblemDetails]
    """

    kwargs = _get_kwargs(
        object_storage_id=object_storage_id,
        after_cursor=after_cursor,
        batch_size=batch_size,
        max_batches=max_batches,
        sensitivity_label_ids=sensitivity_label_ids,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    object_storage_id: int,
    *,
    client: AuthenticatedClient | Client,
    after_cursor: str | Unset = UNSET,
    batch_size: int | str = 500,
    max_batches: int | str = 5,
    sensitivity_label_ids: list[int | str] | Unset = UNSET,
) -> Any | ProblemDetails | None:
    """
    Args:
        object_storage_id (int):
        after_cursor (str | Unset):
        batch_size (int | str):  Default: 500.
        max_batches (int | str):  Default: 5.
        sensitivity_label_ids (list[int | str] | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | ProblemDetails
    """

    return (
        await asyncio_detailed(
            object_storage_id=object_storage_id,
            client=client,
            after_cursor=after_cursor,
            batch_size=batch_size,
            max_batches=max_batches,
            sensitivity_label_ids=sensitivity_label_ids,
        )
    ).parsed
