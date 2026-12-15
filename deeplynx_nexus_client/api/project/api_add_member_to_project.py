# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED.

from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...types import UNSET, Response, Unset


def _get_kwargs(
    organization_id: int,
    project_id: int,
    *,
    role_id: int | str | Unset = UNSET,
    user_id: int | str | Unset = UNSET,
    group_id: int | str | Unset = UNSET,
    is_project_admin: bool = False,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_role_id: int | str | Unset
    if isinstance(role_id, Unset):
        json_role_id = UNSET
    else:
        json_role_id = role_id
    params["roleId"] = json_role_id

    json_user_id: int | str | Unset
    if isinstance(user_id, Unset):
        json_user_id = UNSET
    else:
        json_user_id = user_id
    params["userId"] = json_user_id

    json_group_id: int | str | Unset
    if isinstance(group_id, Unset):
        json_group_id = UNSET
    else:
        json_group_id = group_id
    params["groupId"] = json_group_id

    params["isProjectAdmin"] = is_project_admin

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/organizations/{organization_id}/projects/{project_id}/members".format(
            organization_id=quote(str(organization_id), safe=""),
            project_id=quote(str(project_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Any | None:
    if response.status_code == 200:
        return None

    if response.status_code == 401:
        return None

    if response.status_code == 403:
        return None

    if response.status_code == 500:
        return None

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Any]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    organization_id: int,
    project_id: int,
    *,
    client: AuthenticatedClient | Client,
    role_id: int | str | Unset = UNSET,
    user_id: int | str | Unset = UNSET,
    group_id: int | str | Unset = UNSET,
    is_project_admin: bool = False,
) -> Response[Any]:
    """
    Args:
        organization_id (int):
        project_id (int):
        role_id (int | str | Unset):
        user_id (int | str | Unset):
        group_id (int | str | Unset):
        is_project_admin (bool):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any]
    """

    kwargs = _get_kwargs(
        organization_id=organization_id,
        project_id=project_id,
        role_id=role_id,
        user_id=user_id,
        group_id=group_id,
        is_project_admin=is_project_admin,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


async def asyncio_detailed(
    organization_id: int,
    project_id: int,
    *,
    client: AuthenticatedClient | Client,
    role_id: int | str | Unset = UNSET,
    user_id: int | str | Unset = UNSET,
    group_id: int | str | Unset = UNSET,
    is_project_admin: bool = False,
) -> Response[Any]:
    """
    Args:
        organization_id (int):
        project_id (int):
        role_id (int | str | Unset):
        user_id (int | str | Unset):
        group_id (int | str | Unset):
        is_project_admin (bool):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any]
    """

    kwargs = _get_kwargs(
        organization_id=organization_id,
        project_id=project_id,
        role_id=role_id,
        user_id=user_id,
        group_id=group_id,
        is_project_admin=is_project_admin,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)
