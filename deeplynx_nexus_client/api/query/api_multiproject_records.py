# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED.

from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.query_record_view_response_dto import QueryRecordViewResponseDto
from ...types import UNSET, Response, Unset


def _get_kwargs(
    organization_id: int,
    *,
    projects: list[int | str] | Unset = UNSET,
    hide_archived: bool = True,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_projects: list[int | str] | Unset = UNSET
    if not isinstance(projects, Unset):
        json_projects = []
        for projects_item_data in projects:
            projects_item: int | str
            projects_item = projects_item_data
            json_projects.append(projects_item)

    params["projects"] = json_projects

    params["hideArchived"] = hide_archived

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/organizations/{organization_id}/query/multiproject".format(
            organization_id=quote(str(organization_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | list[QueryRecordViewResponseDto] | None:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in _response_200:
            response_200_item = QueryRecordViewResponseDto.from_dict(response_200_item_data)

            response_200.append(response_200_item)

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
) -> Response[Any | list[QueryRecordViewResponseDto]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    organization_id: int,
    *,
    client: AuthenticatedClient | Client,
    projects: list[int | str] | Unset = UNSET,
    hide_archived: bool = True,
) -> Response[Any | list[QueryRecordViewResponseDto]]:
    """
    Args:
        organization_id (int):
        projects (list[int | str] | Unset):
        hide_archived (bool):  Default: True.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | list[QueryRecordViewResponseDto]]
    """

    kwargs = _get_kwargs(
        organization_id=organization_id,
        projects=projects,
        hide_archived=hide_archived,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    organization_id: int,
    *,
    client: AuthenticatedClient | Client,
    projects: list[int | str] | Unset = UNSET,
    hide_archived: bool = True,
) -> Any | list[QueryRecordViewResponseDto] | None:
    """
    Args:
        organization_id (int):
        projects (list[int | str] | Unset):
        hide_archived (bool):  Default: True.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | list[QueryRecordViewResponseDto]
    """

    return sync_detailed(
        organization_id=organization_id,
        client=client,
        projects=projects,
        hide_archived=hide_archived,
    ).parsed


async def asyncio_detailed(
    organization_id: int,
    *,
    client: AuthenticatedClient | Client,
    projects: list[int | str] | Unset = UNSET,
    hide_archived: bool = True,
) -> Response[Any | list[QueryRecordViewResponseDto]]:
    """
    Args:
        organization_id (int):
        projects (list[int | str] | Unset):
        hide_archived (bool):  Default: True.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | list[QueryRecordViewResponseDto]]
    """

    kwargs = _get_kwargs(
        organization_id=organization_id,
        projects=projects,
        hide_archived=hide_archived,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    organization_id: int,
    *,
    client: AuthenticatedClient | Client,
    projects: list[int | str] | Unset = UNSET,
    hide_archived: bool = True,
) -> Any | list[QueryRecordViewResponseDto] | None:
    """
    Args:
        organization_id (int):
        projects (list[int | str] | Unset):
        hide_archived (bool):  Default: True.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | list[QueryRecordViewResponseDto]
    """

    return (
        await asyncio_detailed(
            organization_id=organization_id,
            client=client,
            projects=projects,
            hide_archived=hide_archived,
        )
    ).parsed
