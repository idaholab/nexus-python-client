# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED.

from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.oauth_application_response_dto import OauthApplicationResponseDto
from ...types import UNSET, Response


def _get_kwargs(
    application_id: int,
    *,
    hide_archived: bool = True,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["hideArchived"] = hide_archived

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/oauth/applications/{application_id}".format(
            application_id=quote(str(application_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | OauthApplicationResponseDto | None:
    if response.status_code == 200:
        response_200 = OauthApplicationResponseDto.from_dict(response.json())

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
) -> Response[Any | OauthApplicationResponseDto]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    application_id: int,
    *,
    client: AuthenticatedClient | Client,
    hide_archived: bool = True,
) -> Response[Any | OauthApplicationResponseDto]:
    """
    Args:
        application_id (int):
        hide_archived (bool):  Default: True.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | OauthApplicationResponseDto]
    """

    kwargs = _get_kwargs(
        application_id=application_id,
        hide_archived=hide_archived,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    application_id: int,
    *,
    client: AuthenticatedClient | Client,
    hide_archived: bool = True,
) -> Any | OauthApplicationResponseDto | None:
    """
    Args:
        application_id (int):
        hide_archived (bool):  Default: True.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | OauthApplicationResponseDto
    """

    return sync_detailed(
        application_id=application_id,
        client=client,
        hide_archived=hide_archived,
    ).parsed


async def asyncio_detailed(
    application_id: int,
    *,
    client: AuthenticatedClient | Client,
    hide_archived: bool = True,
) -> Response[Any | OauthApplicationResponseDto]:
    """
    Args:
        application_id (int):
        hide_archived (bool):  Default: True.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | OauthApplicationResponseDto]
    """

    kwargs = _get_kwargs(
        application_id=application_id,
        hide_archived=hide_archived,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    application_id: int,
    *,
    client: AuthenticatedClient | Client,
    hide_archived: bool = True,
) -> Any | OauthApplicationResponseDto | None:
    """
    Args:
        application_id (int):
        hide_archived (bool):  Default: True.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | OauthApplicationResponseDto
    """

    return (
        await asyncio_detailed(
            application_id=application_id,
            client=client,
            hide_archived=hide_archived,
        )
    ).parsed
