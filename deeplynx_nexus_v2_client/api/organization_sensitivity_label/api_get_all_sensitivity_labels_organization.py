# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED.

from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.problem_details import ProblemDetails
from ...models.sensitivity_label_response_dto import SensitivityLabelResponseDto
from ...types import UNSET, Response, Unset


def _get_kwargs(
    organization_id: int,
    *,
    project_ids: list[int | str] | Unset = UNSET,
    hide_archived: bool = True,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_project_ids: list[int | str] | Unset = UNSET
    if not isinstance(project_ids, Unset):
        json_project_ids = []
        for project_ids_item_data in project_ids:
            project_ids_item: int | str
            project_ids_item = project_ids_item_data
            json_project_ids.append(project_ids_item)

    params["projectIds"] = json_project_ids

    params["hideArchived"] = hide_archived

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/organizations/{organization_id}/labels".format(
            organization_id=quote(str(organization_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ProblemDetails | list[SensitivityLabelResponseDto] | None:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in _response_200:
            response_200_item = SensitivityLabelResponseDto.from_dict(response_200_item_data)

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
) -> Response[ProblemDetails | list[SensitivityLabelResponseDto]]:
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
    project_ids: list[int | str] | Unset = UNSET,
    hide_archived: bool = True,
) -> Response[ProblemDetails | list[SensitivityLabelResponseDto]]:
    """
    Args:
        organization_id (int):
        project_ids (list[int | str] | Unset):
        hide_archived (bool):  Default: True.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ProblemDetails | list[SensitivityLabelResponseDto]]
    """

    kwargs = _get_kwargs(
        organization_id=organization_id,
        project_ids=project_ids,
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
    project_ids: list[int | str] | Unset = UNSET,
    hide_archived: bool = True,
) -> ProblemDetails | list[SensitivityLabelResponseDto] | None:
    """
    Args:
        organization_id (int):
        project_ids (list[int | str] | Unset):
        hide_archived (bool):  Default: True.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ProblemDetails | list[SensitivityLabelResponseDto]
    """

    return sync_detailed(
        organization_id=organization_id,
        client=client,
        project_ids=project_ids,
        hide_archived=hide_archived,
    ).parsed


async def asyncio_detailed(
    organization_id: int,
    *,
    client: AuthenticatedClient | Client,
    project_ids: list[int | str] | Unset = UNSET,
    hide_archived: bool = True,
) -> Response[ProblemDetails | list[SensitivityLabelResponseDto]]:
    """
    Args:
        organization_id (int):
        project_ids (list[int | str] | Unset):
        hide_archived (bool):  Default: True.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ProblemDetails | list[SensitivityLabelResponseDto]]
    """

    kwargs = _get_kwargs(
        organization_id=organization_id,
        project_ids=project_ids,
        hide_archived=hide_archived,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    organization_id: int,
    *,
    client: AuthenticatedClient | Client,
    project_ids: list[int | str] | Unset = UNSET,
    hide_archived: bool = True,
) -> ProblemDetails | list[SensitivityLabelResponseDto] | None:
    """
    Args:
        organization_id (int):
        project_ids (list[int | str] | Unset):
        hide_archived (bool):  Default: True.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ProblemDetails | list[SensitivityLabelResponseDto]
    """

    return (
        await asyncio_detailed(
            organization_id=organization_id,
            client=client,
            project_ids=project_ids,
            hide_archived=hide_archived,
        )
    ).parsed
