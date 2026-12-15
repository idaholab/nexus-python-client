# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED.

from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.paginated_response_of_record_collection_response_dto_v2 import (
    PaginatedResponseOfRecordCollectionResponseDtoV2,
)
from ...models.problem_details import ProblemDetails
from ...types import UNSET, Response, Unset


def _get_kwargs(
    organization_id: int,
    project_id: int,
    *,
    search: str | Unset = UNSET,
    sensitivity_label_ids: list[int | str] | Unset = UNSET,
    tag_ids: list[int | str] | Unset = UNSET,
    sort: str | Unset = UNSET,
    hide_archived: bool = True,
    page_number: int | str,
    page_size: int | str,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["search"] = search

    json_sensitivity_label_ids: list[int | str] | Unset = UNSET
    if not isinstance(sensitivity_label_ids, Unset):
        json_sensitivity_label_ids = []
        for sensitivity_label_ids_item_data in sensitivity_label_ids:
            sensitivity_label_ids_item: int | str
            sensitivity_label_ids_item = sensitivity_label_ids_item_data
            json_sensitivity_label_ids.append(sensitivity_label_ids_item)

    params["sensitivityLabelIds"] = json_sensitivity_label_ids

    json_tag_ids: list[int | str] | Unset = UNSET
    if not isinstance(tag_ids, Unset):
        json_tag_ids = []
        for tag_ids_item_data in tag_ids:
            tag_ids_item: int | str
            tag_ids_item = tag_ids_item_data
            json_tag_ids.append(tag_ids_item)

    params["tagIds"] = json_tag_ids

    params["sort"] = sort

    params["hideArchived"] = hide_archived

    json_page_number: int | str
    json_page_number = page_number
    params["PageNumber"] = json_page_number

    json_page_size: int | str
    json_page_size = page_size
    params["PageSize"] = json_page_size

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/organizations/{organization_id}/projects/{project_id}/record-collections".format(
            organization_id=quote(str(organization_id), safe=""),
            project_id=quote(str(project_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> PaginatedResponseOfRecordCollectionResponseDtoV2 | ProblemDetails | None:
    if response.status_code == 200:
        response_200 = PaginatedResponseOfRecordCollectionResponseDtoV2.from_dict(response.json())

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
) -> Response[PaginatedResponseOfRecordCollectionResponseDtoV2 | ProblemDetails]:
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
    search: str | Unset = UNSET,
    sensitivity_label_ids: list[int | str] | Unset = UNSET,
    tag_ids: list[int | str] | Unset = UNSET,
    sort: str | Unset = UNSET,
    hide_archived: bool = True,
    page_number: int | str,
    page_size: int | str,
) -> Response[PaginatedResponseOfRecordCollectionResponseDtoV2 | ProblemDetails]:
    """
    Args:
        organization_id (int):
        project_id (int):
        search (str | Unset):
        sensitivity_label_ids (list[int | str] | Unset):
        tag_ids (list[int | str] | Unset):
        sort (str | Unset):
        hide_archived (bool):  Default: True.
        page_number (int | str):
        page_size (int | str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PaginatedResponseOfRecordCollectionResponseDtoV2 | ProblemDetails]
    """

    kwargs = _get_kwargs(
        organization_id=organization_id,
        project_id=project_id,
        search=search,
        sensitivity_label_ids=sensitivity_label_ids,
        tag_ids=tag_ids,
        sort=sort,
        hide_archived=hide_archived,
        page_number=page_number,
        page_size=page_size,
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
    search: str | Unset = UNSET,
    sensitivity_label_ids: list[int | str] | Unset = UNSET,
    tag_ids: list[int | str] | Unset = UNSET,
    sort: str | Unset = UNSET,
    hide_archived: bool = True,
    page_number: int | str,
    page_size: int | str,
) -> PaginatedResponseOfRecordCollectionResponseDtoV2 | ProblemDetails | None:
    """
    Args:
        organization_id (int):
        project_id (int):
        search (str | Unset):
        sensitivity_label_ids (list[int | str] | Unset):
        tag_ids (list[int | str] | Unset):
        sort (str | Unset):
        hide_archived (bool):  Default: True.
        page_number (int | str):
        page_size (int | str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PaginatedResponseOfRecordCollectionResponseDtoV2 | ProblemDetails
    """

    return sync_detailed(
        organization_id=organization_id,
        project_id=project_id,
        client=client,
        search=search,
        sensitivity_label_ids=sensitivity_label_ids,
        tag_ids=tag_ids,
        sort=sort,
        hide_archived=hide_archived,
        page_number=page_number,
        page_size=page_size,
    ).parsed


async def asyncio_detailed(
    organization_id: int,
    project_id: int,
    *,
    client: AuthenticatedClient | Client,
    search: str | Unset = UNSET,
    sensitivity_label_ids: list[int | str] | Unset = UNSET,
    tag_ids: list[int | str] | Unset = UNSET,
    sort: str | Unset = UNSET,
    hide_archived: bool = True,
    page_number: int | str,
    page_size: int | str,
) -> Response[PaginatedResponseOfRecordCollectionResponseDtoV2 | ProblemDetails]:
    """
    Args:
        organization_id (int):
        project_id (int):
        search (str | Unset):
        sensitivity_label_ids (list[int | str] | Unset):
        tag_ids (list[int | str] | Unset):
        sort (str | Unset):
        hide_archived (bool):  Default: True.
        page_number (int | str):
        page_size (int | str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PaginatedResponseOfRecordCollectionResponseDtoV2 | ProblemDetails]
    """

    kwargs = _get_kwargs(
        organization_id=organization_id,
        project_id=project_id,
        search=search,
        sensitivity_label_ids=sensitivity_label_ids,
        tag_ids=tag_ids,
        sort=sort,
        hide_archived=hide_archived,
        page_number=page_number,
        page_size=page_size,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    organization_id: int,
    project_id: int,
    *,
    client: AuthenticatedClient | Client,
    search: str | Unset = UNSET,
    sensitivity_label_ids: list[int | str] | Unset = UNSET,
    tag_ids: list[int | str] | Unset = UNSET,
    sort: str | Unset = UNSET,
    hide_archived: bool = True,
    page_number: int | str,
    page_size: int | str,
) -> PaginatedResponseOfRecordCollectionResponseDtoV2 | ProblemDetails | None:
    """
    Args:
        organization_id (int):
        project_id (int):
        search (str | Unset):
        sensitivity_label_ids (list[int | str] | Unset):
        tag_ids (list[int | str] | Unset):
        sort (str | Unset):
        hide_archived (bool):  Default: True.
        page_number (int | str):
        page_size (int | str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PaginatedResponseOfRecordCollectionResponseDtoV2 | ProblemDetails
    """

    return (
        await asyncio_detailed(
            organization_id=organization_id,
            project_id=project_id,
            client=client,
            search=search,
            sensitivity_label_ids=sensitivity_label_ids,
            tag_ids=tag_ids,
            sort=sort,
            hide_archived=hide_archived,
            page_number=page_number,
            page_size=page_size,
        )
    ).parsed
