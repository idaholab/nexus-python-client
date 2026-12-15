# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED.

from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.problem_details import ProblemDetails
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
) -> ProblemDetails | SavedSearchResponseDto | None:
    if response.status_code == 200:
        response_200 = SavedSearchResponseDto.from_dict(response.json())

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
) -> Response[ProblemDetails | SavedSearchResponseDto]:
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
) -> Response[ProblemDetails | SavedSearchResponseDto]:
    """
    Args:
        saved_search_id (int | str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ProblemDetails | SavedSearchResponseDto]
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
) -> ProblemDetails | SavedSearchResponseDto | None:
    """
    Args:
        saved_search_id (int | str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ProblemDetails | SavedSearchResponseDto
    """

    return sync_detailed(
        client=client,
        saved_search_id=saved_search_id,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    saved_search_id: int | str,
) -> Response[ProblemDetails | SavedSearchResponseDto]:
    """
    Args:
        saved_search_id (int | str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ProblemDetails | SavedSearchResponseDto]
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
) -> ProblemDetails | SavedSearchResponseDto | None:
    """
    Args:
        saved_search_id (int | str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ProblemDetails | SavedSearchResponseDto
    """

    return (
        await asyncio_detailed(
            client=client,
            saved_search_id=saved_search_id,
        )
    ).parsed
