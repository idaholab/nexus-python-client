# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED.

from http import HTTPStatus
from typing import Any, cast

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.custom_query_request_dto import CustomQueryRequestDto
from ...models.problem_details import ProblemDetails
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: list[CustomQueryRequestDto],
    text_search: str | Unset = UNSET,
    alias: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    params: dict[str, Any] = {}

    params["textSearch"] = text_search

    params["alias"] = alias

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/saved-searches",
        "params": params,
    }

    _kwargs["json"] = []
    for body_item_data in body:
        body_item = body_item_data.to_dict()
        _kwargs["json"].append(body_item)

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> ProblemDetails | bool | None:
    if response.status_code == 200:
        response_200 = cast(bool, response.json())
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
) -> Response[ProblemDetails | bool]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: list[CustomQueryRequestDto],
    text_search: str | Unset = UNSET,
    alias: str | Unset = UNSET,
) -> Response[ProblemDetails | bool]:
    """
    Args:
        text_search (str | Unset):
        alias (str | Unset):
        body (list[CustomQueryRequestDto]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ProblemDetails | bool]
    """

    kwargs = _get_kwargs(
        body=body,
        text_search=text_search,
        alias=alias,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    body: list[CustomQueryRequestDto],
    text_search: str | Unset = UNSET,
    alias: str | Unset = UNSET,
) -> ProblemDetails | bool | None:
    """
    Args:
        text_search (str | Unset):
        alias (str | Unset):
        body (list[CustomQueryRequestDto]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ProblemDetails | bool
    """

    return sync_detailed(
        client=client,
        body=body,
        text_search=text_search,
        alias=alias,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: list[CustomQueryRequestDto],
    text_search: str | Unset = UNSET,
    alias: str | Unset = UNSET,
) -> Response[ProblemDetails | bool]:
    """
    Args:
        text_search (str | Unset):
        alias (str | Unset):
        body (list[CustomQueryRequestDto]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ProblemDetails | bool]
    """

    kwargs = _get_kwargs(
        body=body,
        text_search=text_search,
        alias=alias,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: list[CustomQueryRequestDto],
    text_search: str | Unset = UNSET,
    alias: str | Unset = UNSET,
) -> ProblemDetails | bool | None:
    """
    Args:
        text_search (str | Unset):
        alias (str | Unset):
        body (list[CustomQueryRequestDto]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ProblemDetails | bool
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            text_search=text_search,
            alias=alias,
        )
    ).parsed
