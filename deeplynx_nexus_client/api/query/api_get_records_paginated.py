# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED.

from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.paginated_response_of_query_record_view_response_dto import PaginatedResponseOfQueryRecordViewResponseDto
from ...types import UNSET, Response, Unset


def _get_kwargs(
    organization_id: int,
    *,
    project_ids: list[int | str] | Unset = UNSET,
    sort_by: int,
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

    params["sortBy"] = sort_by

    json_page_number: int | str
    json_page_number = page_number
    params["PageNumber"] = json_page_number

    json_page_size: int | str
    json_page_size = page_size
    params["PageSize"] = json_page_size

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/organizations/{organization_id}/query/records/paginated".format(
            organization_id=quote(str(organization_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | PaginatedResponseOfQueryRecordViewResponseDto | None:
    if response.status_code == 200:
        response_200 = PaginatedResponseOfQueryRecordViewResponseDto.from_dict(response.json())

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
) -> Response[Any | PaginatedResponseOfQueryRecordViewResponseDto]:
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
    sort_by: int,
    page_number: int | str,
    page_size: int | str,
) -> Response[Any | PaginatedResponseOfQueryRecordViewResponseDto]:
    """
    Args:
        organization_id (int):
        project_ids (list[int | str] | Unset):
        sort_by (int):
        page_number (int | str):
        page_size (int | str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | PaginatedResponseOfQueryRecordViewResponseDto]
    """

    kwargs = _get_kwargs(
        organization_id=organization_id,
        project_ids=project_ids,
        sort_by=sort_by,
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
    sort_by: int,
    page_number: int | str,
    page_size: int | str,
) -> Any | PaginatedResponseOfQueryRecordViewResponseDto | None:
    """
    Args:
        organization_id (int):
        project_ids (list[int | str] | Unset):
        sort_by (int):
        page_number (int | str):
        page_size (int | str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | PaginatedResponseOfQueryRecordViewResponseDto
    """

    return sync_detailed(
        organization_id=organization_id,
        client=client,
        project_ids=project_ids,
        sort_by=sort_by,
        page_number=page_number,
        page_size=page_size,
    ).parsed


async def asyncio_detailed(
    organization_id: int,
    *,
    client: AuthenticatedClient | Client,
    project_ids: list[int | str] | Unset = UNSET,
    sort_by: int,
    page_number: int | str,
    page_size: int | str,
) -> Response[Any | PaginatedResponseOfQueryRecordViewResponseDto]:
    """
    Args:
        organization_id (int):
        project_ids (list[int | str] | Unset):
        sort_by (int):
        page_number (int | str):
        page_size (int | str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | PaginatedResponseOfQueryRecordViewResponseDto]
    """

    kwargs = _get_kwargs(
        organization_id=organization_id,
        project_ids=project_ids,
        sort_by=sort_by,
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
    sort_by: int,
    page_number: int | str,
    page_size: int | str,
) -> Any | PaginatedResponseOfQueryRecordViewResponseDto | None:
    """
    Args:
        organization_id (int):
        project_ids (list[int | str] | Unset):
        sort_by (int):
        page_number (int | str):
        page_size (int | str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | PaginatedResponseOfQueryRecordViewResponseDto
    """

    return (
        await asyncio_detailed(
            organization_id=organization_id,
            client=client,
            project_ids=project_ids,
            sort_by=sort_by,
            page_number=page_number,
            page_size=page_size,
        )
    ).parsed
