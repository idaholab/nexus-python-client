# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED.

from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.user_response_dto import UserResponseDto
from ...types import UNSET, Response, Unset


def _get_kwargs(
    user_id: int,
    *,
    is_admin: bool | Unset = True,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["isAdmin"] = is_admin

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/users/{user_id}/admin".format(
            user_id=quote(str(user_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Any | UserResponseDto | None:
    if response.status_code == 200:
        response_200 = UserResponseDto.from_dict(response.json())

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
) -> Response[Any | UserResponseDto]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    user_id: int,
    *,
    client: AuthenticatedClient | Client,
    is_admin: bool | Unset = True,
) -> Response[Any | UserResponseDto]:
    """
    Args:
        user_id (int):
        is_admin (bool | Unset):  Default: True.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | UserResponseDto]
    """

    kwargs = _get_kwargs(
        user_id=user_id,
        is_admin=is_admin,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    user_id: int,
    *,
    client: AuthenticatedClient | Client,
    is_admin: bool | Unset = True,
) -> Any | UserResponseDto | None:
    """
    Args:
        user_id (int):
        is_admin (bool | Unset):  Default: True.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | UserResponseDto
    """

    return sync_detailed(
        user_id=user_id,
        client=client,
        is_admin=is_admin,
    ).parsed


async def asyncio_detailed(
    user_id: int,
    *,
    client: AuthenticatedClient | Client,
    is_admin: bool | Unset = True,
) -> Response[Any | UserResponseDto]:
    """
    Args:
        user_id (int):
        is_admin (bool | Unset):  Default: True.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | UserResponseDto]
    """

    kwargs = _get_kwargs(
        user_id=user_id,
        is_admin=is_admin,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    user_id: int,
    *,
    client: AuthenticatedClient | Client,
    is_admin: bool | Unset = True,
) -> Any | UserResponseDto | None:
    """
    Args:
        user_id (int):
        is_admin (bool | Unset):  Default: True.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | UserResponseDto
    """

    return (
        await asyncio_detailed(
            user_id=user_id,
            client=client,
            is_admin=is_admin,
        )
    ).parsed
