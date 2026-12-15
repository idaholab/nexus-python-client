# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED.

import datetime
from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.event_response_dto import EventResponseDto
from ...models.problem_details import ProblemDetails
from ...types import UNSET, Response, Unset


def _get_kwargs(
    organization_id: int,
    *,
    project_ids: list[int | str] | Unset = UNSET,
    last_updated_by: int | str | Unset = UNSET,
    project_name: str | Unset = UNSET,
    operation: str | Unset = UNSET,
    entity_type: str | Unset = UNSET,
    entity_name: str | Unset = UNSET,
    data_source_name: str | Unset = UNSET,
    start_date: datetime.datetime | Unset = UNSET,
    end_date: datetime.datetime | Unset = UNSET,
    page_number: int | str,
    page_size: int | str,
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

    json_last_updated_by: int | str | Unset
    if isinstance(last_updated_by, Unset):
        json_last_updated_by = UNSET
    else:
        json_last_updated_by = last_updated_by
    params["LastUpdatedBy"] = json_last_updated_by

    params["ProjectName"] = project_name

    params["Operation"] = operation

    params["EntityType"] = entity_type

    params["EntityName"] = entity_name

    params["DataSourceName"] = data_source_name

    json_start_date: str | Unset = UNSET
    if not isinstance(start_date, Unset):
        json_start_date = start_date.isoformat()
    params["StartDate"] = json_start_date

    json_end_date: str | Unset = UNSET
    if not isinstance(end_date, Unset):
        json_end_date = end_date.isoformat()
    params["EndDate"] = json_end_date

    json_page_number: int | str
    json_page_number = page_number
    params["PageNumber"] = json_page_number

    json_page_size: int | str
    json_page_size = page_size
    params["PageSize"] = json_page_size

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/events/QueryAuthorizedEvents/{organization_id}".format(
            organization_id=quote(str(organization_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ProblemDetails | list[EventResponseDto] | None:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in _response_200:
            response_200_item = EventResponseDto.from_dict(response_200_item_data)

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
) -> Response[ProblemDetails | list[EventResponseDto]]:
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
    last_updated_by: int | str | Unset = UNSET,
    project_name: str | Unset = UNSET,
    operation: str | Unset = UNSET,
    entity_type: str | Unset = UNSET,
    entity_name: str | Unset = UNSET,
    data_source_name: str | Unset = UNSET,
    start_date: datetime.datetime | Unset = UNSET,
    end_date: datetime.datetime | Unset = UNSET,
    page_number: int | str,
    page_size: int | str,
) -> Response[ProblemDetails | list[EventResponseDto]]:
    """
    Args:
        organization_id (int):
        project_ids (list[int | str] | Unset):
        last_updated_by (int | str | Unset):
        project_name (str | Unset):
        operation (str | Unset):
        entity_type (str | Unset):
        entity_name (str | Unset):
        data_source_name (str | Unset):
        start_date (datetime.datetime | Unset):
        end_date (datetime.datetime | Unset):
        page_number (int | str):
        page_size (int | str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ProblemDetails | list[EventResponseDto]]
    """

    kwargs = _get_kwargs(
        organization_id=organization_id,
        project_ids=project_ids,
        last_updated_by=last_updated_by,
        project_name=project_name,
        operation=operation,
        entity_type=entity_type,
        entity_name=entity_name,
        data_source_name=data_source_name,
        start_date=start_date,
        end_date=end_date,
        page_number=page_number,
        page_size=page_size,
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
    last_updated_by: int | str | Unset = UNSET,
    project_name: str | Unset = UNSET,
    operation: str | Unset = UNSET,
    entity_type: str | Unset = UNSET,
    entity_name: str | Unset = UNSET,
    data_source_name: str | Unset = UNSET,
    start_date: datetime.datetime | Unset = UNSET,
    end_date: datetime.datetime | Unset = UNSET,
    page_number: int | str,
    page_size: int | str,
) -> ProblemDetails | list[EventResponseDto] | None:
    """
    Args:
        organization_id (int):
        project_ids (list[int | str] | Unset):
        last_updated_by (int | str | Unset):
        project_name (str | Unset):
        operation (str | Unset):
        entity_type (str | Unset):
        entity_name (str | Unset):
        data_source_name (str | Unset):
        start_date (datetime.datetime | Unset):
        end_date (datetime.datetime | Unset):
        page_number (int | str):
        page_size (int | str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ProblemDetails | list[EventResponseDto]
    """

    return sync_detailed(
        organization_id=organization_id,
        client=client,
        project_ids=project_ids,
        last_updated_by=last_updated_by,
        project_name=project_name,
        operation=operation,
        entity_type=entity_type,
        entity_name=entity_name,
        data_source_name=data_source_name,
        start_date=start_date,
        end_date=end_date,
        page_number=page_number,
        page_size=page_size,
    ).parsed


async def asyncio_detailed(
    organization_id: int,
    *,
    client: AuthenticatedClient | Client,
    project_ids: list[int | str] | Unset = UNSET,
    last_updated_by: int | str | Unset = UNSET,
    project_name: str | Unset = UNSET,
    operation: str | Unset = UNSET,
    entity_type: str | Unset = UNSET,
    entity_name: str | Unset = UNSET,
    data_source_name: str | Unset = UNSET,
    start_date: datetime.datetime | Unset = UNSET,
    end_date: datetime.datetime | Unset = UNSET,
    page_number: int | str,
    page_size: int | str,
) -> Response[ProblemDetails | list[EventResponseDto]]:
    """
    Args:
        organization_id (int):
        project_ids (list[int | str] | Unset):
        last_updated_by (int | str | Unset):
        project_name (str | Unset):
        operation (str | Unset):
        entity_type (str | Unset):
        entity_name (str | Unset):
        data_source_name (str | Unset):
        start_date (datetime.datetime | Unset):
        end_date (datetime.datetime | Unset):
        page_number (int | str):
        page_size (int | str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ProblemDetails | list[EventResponseDto]]
    """

    kwargs = _get_kwargs(
        organization_id=organization_id,
        project_ids=project_ids,
        last_updated_by=last_updated_by,
        project_name=project_name,
        operation=operation,
        entity_type=entity_type,
        entity_name=entity_name,
        data_source_name=data_source_name,
        start_date=start_date,
        end_date=end_date,
        page_number=page_number,
        page_size=page_size,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    organization_id: int,
    *,
    client: AuthenticatedClient | Client,
    project_ids: list[int | str] | Unset = UNSET,
    last_updated_by: int | str | Unset = UNSET,
    project_name: str | Unset = UNSET,
    operation: str | Unset = UNSET,
    entity_type: str | Unset = UNSET,
    entity_name: str | Unset = UNSET,
    data_source_name: str | Unset = UNSET,
    start_date: datetime.datetime | Unset = UNSET,
    end_date: datetime.datetime | Unset = UNSET,
    page_number: int | str,
    page_size: int | str,
) -> ProblemDetails | list[EventResponseDto] | None:
    """
    Args:
        organization_id (int):
        project_ids (list[int | str] | Unset):
        last_updated_by (int | str | Unset):
        project_name (str | Unset):
        operation (str | Unset):
        entity_type (str | Unset):
        entity_name (str | Unset):
        data_source_name (str | Unset):
        start_date (datetime.datetime | Unset):
        end_date (datetime.datetime | Unset):
        page_number (int | str):
        page_size (int | str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ProblemDetails | list[EventResponseDto]
    """

    return (
        await asyncio_detailed(
            organization_id=organization_id,
            client=client,
            project_ids=project_ids,
            last_updated_by=last_updated_by,
            project_name=project_name,
            operation=operation,
            entity_type=entity_type,
            entity_name=entity_name,
            data_source_name=data_source_name,
            start_date=start_date,
            end_date=end_date,
            page_number=page_number,
            page_size=page_size,
        )
    ).parsed
