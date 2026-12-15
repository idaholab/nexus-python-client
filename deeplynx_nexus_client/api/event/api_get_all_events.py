# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED.

from http import HTTPStatus
from typing import Any, cast

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.paginated_response_of_event_response_dto import PaginatedResponseOfEventResponseDto
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    project_id: int | str | Unset = UNSET,
    organization_id: int | str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_project_id: int | str | Unset
    if isinstance(project_id, Unset):
        json_project_id = UNSET
    else:
        json_project_id = project_id
    params["projectId"] = json_project_id

    json_organization_id: int | str | Unset
    if isinstance(organization_id, Unset):
        json_organization_id = UNSET
    else:
        json_organization_id = organization_id
    params["organizationId"] = json_organization_id

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/events/GetAllEvents",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | PaginatedResponseOfEventResponseDto | None:
    if response.status_code == 200:
        response_200 = PaginatedResponseOfEventResponseDto.from_dict(response.json())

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
) -> Response[Any | PaginatedResponseOfEventResponseDto]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    project_id: int | str | Unset = UNSET,
    organization_id: int | str | Unset = UNSET,
) -> Response[Any | PaginatedResponseOfEventResponseDto]:
    """
    Args:
        project_id (int | str | Unset):
        organization_id (int | str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | PaginatedResponseOfEventResponseDto]
    """

    kwargs = _get_kwargs(
        project_id=project_id,
        organization_id=organization_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    project_id: int | str | Unset = UNSET,
    organization_id: int | str | Unset = UNSET,
) -> Any | PaginatedResponseOfEventResponseDto | None:
    """
    Args:
        project_id (int | str | Unset):
        organization_id (int | str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | PaginatedResponseOfEventResponseDto
    """

    return sync_detailed(
        client=client,
        project_id=project_id,
        organization_id=organization_id,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    project_id: int | str | Unset = UNSET,
    organization_id: int | str | Unset = UNSET,
) -> Response[Any | PaginatedResponseOfEventResponseDto]:
    """
    Args:
        project_id (int | str | Unset):
        organization_id (int | str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | PaginatedResponseOfEventResponseDto]
    """

    kwargs = _get_kwargs(
        project_id=project_id,
        organization_id=organization_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    project_id: int | str | Unset = UNSET,
    organization_id: int | str | Unset = UNSET,
) -> Any | PaginatedResponseOfEventResponseDto | None:
    """
    Args:
        project_id (int | str | Unset):
        organization_id (int | str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | PaginatedResponseOfEventResponseDto
    """

    return (
        await asyncio_detailed(
            client=client,
            project_id=project_id,
            organization_id=organization_id,
        )
    ).parsed
