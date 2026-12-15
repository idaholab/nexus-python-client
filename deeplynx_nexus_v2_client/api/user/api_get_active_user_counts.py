# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED.

from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.problem_details import ProblemDetails
from ...models.user_activity_counts_dto import UserActivityCountsDto
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    project_id: int | str | Unset = UNSET,
    organization_id: int | str | Unset = UNSET,
    include_service_accounts: bool = False,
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

    params["includeServiceAccounts"] = include_service_accounts

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/users/active-counts",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ProblemDetails | UserActivityCountsDto | None:
    if response.status_code == 200:
        response_200 = UserActivityCountsDto.from_dict(response.json())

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
) -> Response[ProblemDetails | UserActivityCountsDto]:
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
    include_service_accounts: bool = False,
) -> Response[ProblemDetails | UserActivityCountsDto]:
    """
    Args:
        project_id (int | str | Unset):
        organization_id (int | str | Unset):
        include_service_accounts (bool):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ProblemDetails | UserActivityCountsDto]
    """

    kwargs = _get_kwargs(
        project_id=project_id,
        organization_id=organization_id,
        include_service_accounts=include_service_accounts,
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
    include_service_accounts: bool = False,
) -> ProblemDetails | UserActivityCountsDto | None:
    """
    Args:
        project_id (int | str | Unset):
        organization_id (int | str | Unset):
        include_service_accounts (bool):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ProblemDetails | UserActivityCountsDto
    """

    return sync_detailed(
        client=client,
        project_id=project_id,
        organization_id=organization_id,
        include_service_accounts=include_service_accounts,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    project_id: int | str | Unset = UNSET,
    organization_id: int | str | Unset = UNSET,
    include_service_accounts: bool = False,
) -> Response[ProblemDetails | UserActivityCountsDto]:
    """
    Args:
        project_id (int | str | Unset):
        organization_id (int | str | Unset):
        include_service_accounts (bool):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ProblemDetails | UserActivityCountsDto]
    """

    kwargs = _get_kwargs(
        project_id=project_id,
        organization_id=organization_id,
        include_service_accounts=include_service_accounts,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    project_id: int | str | Unset = UNSET,
    organization_id: int | str | Unset = UNSET,
    include_service_accounts: bool = False,
) -> ProblemDetails | UserActivityCountsDto | None:
    """
    Args:
        project_id (int | str | Unset):
        organization_id (int | str | Unset):
        include_service_accounts (bool):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ProblemDetails | UserActivityCountsDto
    """

    return (
        await asyncio_detailed(
            client=client,
            project_id=project_id,
            organization_id=organization_id,
            include_service_accounts=include_service_accounts,
        )
    ).parsed
