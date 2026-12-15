# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED.

import datetime
from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.historical_record_response_dto import HistoricalRecordResponseDto
from ...models.problem_details import ProblemDetails
from ...types import UNSET, Response, Unset


def _get_kwargs(
    organization_id: int,
    project_id: int,
    *,
    page_number: int | str,
    page_size: int | str,
    data_source_id: int | str | Unset = UNSET,
    point_in_time: datetime.datetime | Unset = UNSET,
    hide_archived: bool = True,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_page_number: int | str
    json_page_number = page_number
    params["PageNumber"] = json_page_number

    json_page_size: int | str
    json_page_size = page_size
    params["PageSize"] = json_page_size

    json_data_source_id: int | str | Unset
    if isinstance(data_source_id, Unset):
        json_data_source_id = UNSET
    else:
        json_data_source_id = data_source_id
    params["dataSourceId"] = json_data_source_id

    json_point_in_time: str | Unset = UNSET
    if not isinstance(point_in_time, Unset):
        json_point_in_time = point_in_time.isoformat()
    params["pointInTime"] = json_point_in_time

    params["hideArchived"] = hide_archived

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/organizations/{organization_id}/projects/{project_id}/records/historical".format(
            organization_id=quote(str(organization_id), safe=""),
            project_id=quote(str(project_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ProblemDetails | list[HistoricalRecordResponseDto] | None:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        if isinstance(_response_200, dict):
            _response_200 = _response_200.get("items") or []
        for response_200_item_data in _response_200:
            response_200_item = HistoricalRecordResponseDto.from_dict(response_200_item_data)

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
) -> Response[ProblemDetails | list[HistoricalRecordResponseDto]]:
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
    page_number: int | str,
    page_size: int | str,
    data_source_id: int | str | Unset = UNSET,
    point_in_time: datetime.datetime | Unset = UNSET,
    hide_archived: bool = True,
) -> Response[ProblemDetails | list[HistoricalRecordResponseDto]]:
    """
    Args:
        organization_id (int):
        project_id (int):
        page_number (int | str):
        page_size (int | str):
        data_source_id (int | str | Unset):
        point_in_time (datetime.datetime | Unset):
        hide_archived (bool):  Default: True.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ProblemDetails | list[HistoricalRecordResponseDto]]
    """

    kwargs = _get_kwargs(
        organization_id=organization_id,
        project_id=project_id,
        page_number=page_number,
        page_size=page_size,
        data_source_id=data_source_id,
        point_in_time=point_in_time,
        hide_archived=hide_archived,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    organization_id: int,
    project_id: int,
    *,
    client: AuthenticatedClient | Client,
    page_number: int | str,
    page_size: int | str,
    data_source_id: int | str | Unset = UNSET,
    point_in_time: datetime.datetime | Unset = UNSET,
    hide_archived: bool = True,
) -> ProblemDetails | list[HistoricalRecordResponseDto] | None:
    """
    Args:
        organization_id (int):
        project_id (int):
        page_number (int | str):
        page_size (int | str):
        data_source_id (int | str | Unset):
        point_in_time (datetime.datetime | Unset):
        hide_archived (bool):  Default: True.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ProblemDetails | list[HistoricalRecordResponseDto]
    """

    return sync_detailed(
        organization_id=organization_id,
        project_id=project_id,
        client=client,
        page_number=page_number,
        page_size=page_size,
        data_source_id=data_source_id,
        point_in_time=point_in_time,
        hide_archived=hide_archived,
    ).parsed


async def asyncio_detailed(
    organization_id: int,
    project_id: int,
    *,
    client: AuthenticatedClient | Client,
    page_number: int | str,
    page_size: int | str,
    data_source_id: int | str | Unset = UNSET,
    point_in_time: datetime.datetime | Unset = UNSET,
    hide_archived: bool = True,
) -> Response[ProblemDetails | list[HistoricalRecordResponseDto]]:
    """
    Args:
        organization_id (int):
        project_id (int):
        page_number (int | str):
        page_size (int | str):
        data_source_id (int | str | Unset):
        point_in_time (datetime.datetime | Unset):
        hide_archived (bool):  Default: True.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ProblemDetails | list[HistoricalRecordResponseDto]]
    """

    kwargs = _get_kwargs(
        organization_id=organization_id,
        project_id=project_id,
        page_number=page_number,
        page_size=page_size,
        data_source_id=data_source_id,
        point_in_time=point_in_time,
        hide_archived=hide_archived,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    organization_id: int,
    project_id: int,
    *,
    client: AuthenticatedClient | Client,
    page_number: int | str,
    page_size: int | str,
    data_source_id: int | str | Unset = UNSET,
    point_in_time: datetime.datetime | Unset = UNSET,
    hide_archived: bool = True,
) -> ProblemDetails | list[HistoricalRecordResponseDto] | None:
    """
    Args:
        organization_id (int):
        project_id (int):
        page_number (int | str):
        page_size (int | str):
        data_source_id (int | str | Unset):
        point_in_time (datetime.datetime | Unset):
        hide_archived (bool):  Default: True.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ProblemDetails | list[HistoricalRecordResponseDto]
    """

    return (
        await asyncio_detailed(
            organization_id=organization_id,
            project_id=project_id,
            client=client,
            page_number=page_number,
            page_size=page_size,
            data_source_id=data_source_id,
            point_in_time=point_in_time,
            hide_archived=hide_archived,
        )
    ).parsed
