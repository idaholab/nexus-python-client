# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED.

from http import HTTPStatus
from typing import Any, cast

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.user_response_dto import UserResponseDto
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    project_id: int | str | Unset = UNSET,
    organization_id: int | str | Unset = UNSET,
    include_archived: bool = False,
    include_service_accounts: bool = False,
    include_test_accounts: bool = False,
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

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/users",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | list[UserResponseDto] | None:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in _response_200:
            response_200_item = UserResponseDto.from_dict(response_200_item_data)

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
) -> Response[Any | list[UserResponseDto]]:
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
) -> Response[Any | list[UserResponseDto]]:
    """
    Args:
        project_id (int | str | Unset):
        organization_id (int | str | Unset):
        include_archived (bool):  Default: False.
        include_service_accounts (bool):  Default: False.
        include_test_accounts (bool):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | list[UserResponseDto]]
    """

    kwargs = _get_kwargs(
        project_id=project_id,
        organization_id=organization_id,
        include_archived=include_archived,
        include_service_accounts=include_service_accounts,
        include_test_accounts=include_test_accounts,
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
) -> Any | list[UserResponseDto] | None:
    """
    Args:
        project_id (int | str | Unset):
        organization_id (int | str | Unset):
        include_archived (bool):  Default: False.
        include_service_accounts (bool):  Default: False.
        include_test_accounts (bool):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | list[UserResponseDto]
    """

    return sync_detailed(
        client=client,
        project_id=project_id,
        organization_id=organization_id,
        include_archived=include_archived,
        include_service_accounts=include_service_accounts,
        include_test_accounts=include_test_accounts,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    project_id: int | str | Unset = UNSET,
    organization_id: int | str | Unset = UNSET,
    include_archived: bool = False,
    include_service_accounts: bool = False,
    include_test_accounts: bool = False,
) -> Response[Any | list[UserResponseDto]]:
    """
    Args:
        project_id (int | str | Unset):
        organization_id (int | str | Unset):
        include_archived (bool):  Default: False.
        include_service_accounts (bool):  Default: False.
        include_test_accounts (bool):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | list[UserResponseDto]]
    """

    kwargs = _get_kwargs(
        project_id=project_id,
        organization_id=organization_id,
        include_archived=include_archived,
        include_service_accounts=include_service_accounts,
        include_test_accounts=include_test_accounts,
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
) -> Any | list[UserResponseDto] | None:
    """
    Args:
        project_id (int | str | Unset):
        organization_id (int | str | Unset):
        include_archived (bool):  Default: False.
        include_service_accounts (bool):  Default: False.
        include_test_accounts (bool):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | list[UserResponseDto]
    """

    return (
        await asyncio_detailed(
            client=client,
            project_id=project_id,
            organization_id=organization_id,
            include_archived=include_archived,
            include_service_accounts=include_service_accounts,
            include_test_accounts=include_test_accounts,
        )
    ).parsed
