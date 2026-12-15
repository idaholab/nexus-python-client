# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED.

from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.plot_data_dto import PlotDataDto
from ...models.problem_details import ProblemDetails
from ...types import UNSET, Response, Unset


def _get_kwargs(
    organization_id: int,
    project_id: int,
    record_id: int,
    *,
    query: str | Unset = UNSET,
    limit: int | str | Unset = UNSET,
    row_stride: int | str | Unset = UNSET,
    start_row: int | str | Unset = UNSET,
    stop_row: int | str | Unset = UNSET,
    columns: list[str] | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["Query"] = query

    json_limit: int | str | Unset
    if isinstance(limit, Unset):
        json_limit = UNSET
    else:
        json_limit = limit
    params["Limit"] = json_limit

    json_row_stride: int | str | Unset
    if isinstance(row_stride, Unset):
        json_row_stride = UNSET
    else:
        json_row_stride = row_stride
    params["RowStride"] = json_row_stride

    json_start_row: int | str | Unset
    if isinstance(start_row, Unset):
        json_start_row = UNSET
    else:
        json_start_row = start_row
    params["StartRow"] = json_start_row

    json_stop_row: int | str | Unset
    if isinstance(stop_row, Unset):
        json_stop_row = UNSET
    else:
        json_stop_row = stop_row
    params["StopRow"] = json_stop_row

    json_columns: list[str] | Unset = UNSET
    if not isinstance(columns, Unset):
        json_columns = columns

    params["Columns"] = json_columns

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/organizations/{organization_id}/projects/{project_id}/records/{record_id}/olap/plot".format(
            organization_id=quote(str(organization_id), safe=""),
            project_id=quote(str(project_id), safe=""),
            record_id=quote(str(record_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> PlotDataDto | ProblemDetails | None:
    if response.status_code == 200:
        response_200 = PlotDataDto.from_dict(response.json())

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
) -> Response[PlotDataDto | ProblemDetails]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    organization_id: int,
    project_id: int,
    record_id: int,
    *,
    client: AuthenticatedClient | Client,
    query: str | Unset = UNSET,
    limit: int | str | Unset = UNSET,
    row_stride: int | str | Unset = UNSET,
    start_row: int | str | Unset = UNSET,
    stop_row: int | str | Unset = UNSET,
    columns: list[str] | Unset = UNSET,
) -> Response[PlotDataDto | ProblemDetails]:
    """
    Args:
        organization_id (int):
        project_id (int):
        record_id (int):
        query (str | Unset):
        limit (int | str | Unset):
        row_stride (int | str | Unset):
        start_row (int | str | Unset):
        stop_row (int | str | Unset):
        columns (list[str] | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PlotDataDto | ProblemDetails]
    """

    kwargs = _get_kwargs(
        organization_id=organization_id,
        project_id=project_id,
        record_id=record_id,
        query=query,
        limit=limit,
        row_stride=row_stride,
        start_row=start_row,
        stop_row=stop_row,
        columns=columns,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    organization_id: int,
    project_id: int,
    record_id: int,
    *,
    client: AuthenticatedClient | Client,
    query: str | Unset = UNSET,
    limit: int | str | Unset = UNSET,
    row_stride: int | str | Unset = UNSET,
    start_row: int | str | Unset = UNSET,
    stop_row: int | str | Unset = UNSET,
    columns: list[str] | Unset = UNSET,
) -> PlotDataDto | ProblemDetails | None:
    """
    Args:
        organization_id (int):
        project_id (int):
        record_id (int):
        query (str | Unset):
        limit (int | str | Unset):
        row_stride (int | str | Unset):
        start_row (int | str | Unset):
        stop_row (int | str | Unset):
        columns (list[str] | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PlotDataDto | ProblemDetails
    """

    return sync_detailed(
        organization_id=organization_id,
        project_id=project_id,
        record_id=record_id,
        client=client,
        query=query,
        limit=limit,
        row_stride=row_stride,
        start_row=start_row,
        stop_row=stop_row,
        columns=columns,
    ).parsed


async def asyncio_detailed(
    organization_id: int,
    project_id: int,
    record_id: int,
    *,
    client: AuthenticatedClient | Client,
    query: str | Unset = UNSET,
    limit: int | str | Unset = UNSET,
    row_stride: int | str | Unset = UNSET,
    start_row: int | str | Unset = UNSET,
    stop_row: int | str | Unset = UNSET,
    columns: list[str] | Unset = UNSET,
) -> Response[PlotDataDto | ProblemDetails]:
    """
    Args:
        organization_id (int):
        project_id (int):
        record_id (int):
        query (str | Unset):
        limit (int | str | Unset):
        row_stride (int | str | Unset):
        start_row (int | str | Unset):
        stop_row (int | str | Unset):
        columns (list[str] | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PlotDataDto | ProblemDetails]
    """

    kwargs = _get_kwargs(
        organization_id=organization_id,
        project_id=project_id,
        record_id=record_id,
        query=query,
        limit=limit,
        row_stride=row_stride,
        start_row=start_row,
        stop_row=stop_row,
        columns=columns,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    organization_id: int,
    project_id: int,
    record_id: int,
    *,
    client: AuthenticatedClient | Client,
    query: str | Unset = UNSET,
    limit: int | str | Unset = UNSET,
    row_stride: int | str | Unset = UNSET,
    start_row: int | str | Unset = UNSET,
    stop_row: int | str | Unset = UNSET,
    columns: list[str] | Unset = UNSET,
) -> PlotDataDto | ProblemDetails | None:
    """
    Args:
        organization_id (int):
        project_id (int):
        record_id (int):
        query (str | Unset):
        limit (int | str | Unset):
        row_stride (int | str | Unset):
        start_row (int | str | Unset):
        stop_row (int | str | Unset):
        columns (list[str] | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PlotDataDto | ProblemDetails
    """

    return (
        await asyncio_detailed(
            organization_id=organization_id,
            project_id=project_id,
            record_id=record_id,
            client=client,
            query=query,
            limit=limit,
            row_stride=row_stride,
            start_row=start_row,
            stop_row=stop_row,
            columns=columns,
        )
    ).parsed
