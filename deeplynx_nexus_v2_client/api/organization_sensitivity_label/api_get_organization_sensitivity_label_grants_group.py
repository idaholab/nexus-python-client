# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED.

from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.problem_details import ProblemDetails
from ...models.sensitivity_label_permission_response_dto import SensitivityLabelPermissionResponseDto
from ...types import Response


def _get_kwargs(
    organization_id: int,
    label_id: int,
    group_id: int,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/organizations/{organization_id}/labels/{label_id}/permissions/group/{group_id}".format(
            organization_id=quote(str(organization_id), safe=""),
            label_id=quote(str(label_id), safe=""),
            group_id=quote(str(group_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ProblemDetails | list[SensitivityLabelPermissionResponseDto] | None:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in _response_200:
            response_200_item = SensitivityLabelPermissionResponseDto.from_dict(response_200_item_data)

            response_200.append(response_200_item)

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
) -> Response[ProblemDetails | list[SensitivityLabelPermissionResponseDto]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    organization_id: int,
    label_id: int,
    group_id: int,
    *,
    client: AuthenticatedClient | Client,
) -> Response[ProblemDetails | list[SensitivityLabelPermissionResponseDto]]:
    """
    Args:
        organization_id (int):
        label_id (int):
        group_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ProblemDetails | list[SensitivityLabelPermissionResponseDto]]
    """

    kwargs = _get_kwargs(
        organization_id=organization_id,
        label_id=label_id,
        group_id=group_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    organization_id: int,
    label_id: int,
    group_id: int,
    *,
    client: AuthenticatedClient | Client,
) -> ProblemDetails | list[SensitivityLabelPermissionResponseDto] | None:
    """
    Args:
        organization_id (int):
        label_id (int):
        group_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ProblemDetails | list[SensitivityLabelPermissionResponseDto]
    """

    return sync_detailed(
        organization_id=organization_id,
        label_id=label_id,
        group_id=group_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    organization_id: int,
    label_id: int,
    group_id: int,
    *,
    client: AuthenticatedClient | Client,
) -> Response[ProblemDetails | list[SensitivityLabelPermissionResponseDto]]:
    """
    Args:
        organization_id (int):
        label_id (int):
        group_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ProblemDetails | list[SensitivityLabelPermissionResponseDto]]
    """

    kwargs = _get_kwargs(
        organization_id=organization_id,
        label_id=label_id,
        group_id=group_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    organization_id: int,
    label_id: int,
    group_id: int,
    *,
    client: AuthenticatedClient | Client,
) -> ProblemDetails | list[SensitivityLabelPermissionResponseDto] | None:
    """
    Args:
        organization_id (int):
        label_id (int):
        group_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ProblemDetails | list[SensitivityLabelPermissionResponseDto]
    """

    return (
        await asyncio_detailed(
            organization_id=organization_id,
            label_id=label_id,
            group_id=group_id,
            client=client,
        )
    ).parsed
