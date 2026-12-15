# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED.

from http import HTTPStatus
from typing import Any, cast

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.saved_search_response_dto import SavedSearchResponseDto
from ...types import UNSET, Response


def _get_kwargs(
    *,
    saved_search_id: int | str,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_saved_search_id: int | str
    json_saved_search_id = saved_search_id
    params["savedSearchId"] = json_saved_search_id

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/saved-searches",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | SavedSearchResponseDto | None:
    if response.status_code == 200:
        response_200 = SavedSearchResponseDto.from_dict(response.json())

        return response_200

    if response.status_code == 401:
        response_401 = cast(Any, None)
        return response_401

    if response.status_code == 403:
        response_403 = cast(Any, None)
        return response_403

    if response.status_code == 500:
        response_500 = cast(Any, None)
        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | SavedSearchResponseDto]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    saved_search_id: int | str,
) -> Response[Any | SavedSearchResponseDto]:
    """
    Args:
        saved_search_id (int | str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | SavedSearchResponseDto]
    """

    kwargs = _get_kwargs(
        saved_search_id=saved_search_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    saved_search_id: int | str,
) -> Any | SavedSearchResponseDto | None:
    """
    Args:
        saved_search_id (int | str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | SavedSearchResponseDto
    """

    return sync_detailed(
        client=client,
        saved_search_id=saved_search_id,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    saved_search_id: int | str,
) -> Response[Any | SavedSearchResponseDto]:
    """
    Args:
        saved_search_id (int | str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | SavedSearchResponseDto]
    """

    kwargs = _get_kwargs(
        saved_search_id=saved_search_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    saved_search_id: int | str,
) -> Any | SavedSearchResponseDto | None:
    """
    Args:
        saved_search_id (int | str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | SavedSearchResponseDto
    """

    return (
        await asyncio_detailed(
            client=client,
            saved_search_id=saved_search_id,
        )
    ).parsed
