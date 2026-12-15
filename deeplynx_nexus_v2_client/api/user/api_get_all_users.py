# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED.

from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.paginated_response_of_user_response_dto import PaginatedResponseOfUserResponseDto
from ...models.problem_details import ProblemDetails
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    project_id: int | str | Unset = UNSET,
    organization_id: int | str | Unset = UNSET,
    include_archived: bool = False,
    include_service_accounts: bool = False,
    include_test_accounts: bool = False,
    active_only: bool = False,
    recent_login_only: bool = False,
    page_number: int | str,
    page_size: int | str,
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

    params["includeArchived"] = include_archived

    params["includeServiceAccounts"] = include_service_accounts

    params["includeTestAccounts"] = include_test_accounts

    params["activeOnly"] = active_only

    params["recentLoginOnly"] = recent_login_only

    json_page_number: int | str
    json_page_number = page_number
    params["PageNumber"] = json_page_number

    json_page_size: int | str
    json_page_size = page_size
    params["PageSize"] = json_page_size

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/users",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> PaginatedResponseOfUserResponseDto | ProblemDetails | None:
    if response.status_code == 200:
        response_200 = PaginatedResponseOfUserResponseDto.from_dict(response.json())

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
) -> Response[PaginatedResponseOfUserResponseDto | ProblemDetails]:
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
    include_archived: bool = False,
    include_service_accounts: bool = False,
    include_test_accounts: bool = False,
    active_only: bool = False,
    recent_login_only: bool = False,
    page_number: int | str,
    page_size: int | str,
) -> Response[PaginatedResponseOfUserResponseDto | ProblemDetails]:
    """
    Args:
        project_id (int | str | Unset):
        organization_id (int | str | Unset):
        include_archived (bool):  Default: False.
        include_service_accounts (bool):  Default: False.
        include_test_accounts (bool):  Default: False.
        active_only (bool):  Default: False.
        recent_login_only (bool):  Default: False.
        page_number (int | str):
        page_size (int | str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PaginatedResponseOfUserResponseDto | ProblemDetails]
    """

    kwargs = _get_kwargs(
        project_id=project_id,
        organization_id=organization_id,
        include_archived=include_archived,
        include_service_accounts=include_service_accounts,
        include_test_accounts=include_test_accounts,
        active_only=active_only,
        recent_login_only=recent_login_only,
        page_number=page_number,
        page_size=page_size,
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
    include_archived: bool = False,
    include_service_accounts: bool = False,
    include_test_accounts: bool = False,
    active_only: bool = False,
    recent_login_only: bool = False,
    page_number: int | str,
    page_size: int | str,
) -> PaginatedResponseOfUserResponseDto | ProblemDetails | None:
    """
    Args:
        project_id (int | str | Unset):
        organization_id (int | str | Unset):
        include_archived (bool):  Default: False.
        include_service_accounts (bool):  Default: False.
        include_test_accounts (bool):  Default: False.
        active_only (bool):  Default: False.
        recent_login_only (bool):  Default: False.
        page_number (int | str):
        page_size (int | str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PaginatedResponseOfUserResponseDto | ProblemDetails
    """

    return sync_detailed(
        client=client,
        project_id=project_id,
        organization_id=organization_id,
        include_archived=include_archived,
        include_service_accounts=include_service_accounts,
        include_test_accounts=include_test_accounts,
        active_only=active_only,
        recent_login_only=recent_login_only,
        page_number=page_number,
        page_size=page_size,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    project_id: int | str | Unset = UNSET,
    organization_id: int | str | Unset = UNSET,
    include_archived: bool = False,
    include_service_accounts: bool = False,
    include_test_accounts: bool = False,
    active_only: bool = False,
    recent_login_only: bool = False,
    page_number: int | str,
    page_size: int | str,
) -> Response[PaginatedResponseOfUserResponseDto | ProblemDetails]:
    """
    Args:
        project_id (int | str | Unset):
        organization_id (int | str | Unset):
        include_archived (bool):  Default: False.
        include_service_accounts (bool):  Default: False.
        include_test_accounts (bool):  Default: False.
        active_only (bool):  Default: False.
        recent_login_only (bool):  Default: False.
        page_number (int | str):
        page_size (int | str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PaginatedResponseOfUserResponseDto | ProblemDetails]
    """

    kwargs = _get_kwargs(
        project_id=project_id,
        organization_id=organization_id,
        include_archived=include_archived,
        include_service_accounts=include_service_accounts,
        include_test_accounts=include_test_accounts,
        active_only=active_only,
        recent_login_only=recent_login_only,
        page_number=page_number,
        page_size=page_size,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    project_id: int | str | Unset = UNSET,
    organization_id: int | str | Unset = UNSET,
    include_archived: bool = False,
    include_service_accounts: bool = False,
    include_test_accounts: bool = False,
    active_only: bool = False,
    recent_login_only: bool = False,
    page_number: int | str,
    page_size: int | str,
) -> PaginatedResponseOfUserResponseDto | ProblemDetails | None:
    """
    Args:
        project_id (int | str | Unset):
        organization_id (int | str | Unset):
        include_archived (bool):  Default: False.
        include_service_accounts (bool):  Default: False.
        include_test_accounts (bool):  Default: False.
        active_only (bool):  Default: False.
        recent_login_only (bool):  Default: False.
        page_number (int | str):
        page_size (int | str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PaginatedResponseOfUserResponseDto | ProblemDetails
    """

    return (
        await asyncio_detailed(
            client=client,
            project_id=project_id,
            organization_id=organization_id,
            include_archived=include_archived,
            include_service_accounts=include_service_accounts,
            include_test_accounts=include_test_accounts,
            active_only=active_only,
            recent_login_only=recent_login_only,
            page_number=page_number,
            page_size=page_size,
        )
    ).parsed
