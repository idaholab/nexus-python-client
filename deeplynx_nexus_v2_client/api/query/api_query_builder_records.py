# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED.

from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.custom_query_request_dto import CustomQueryRequestDto
from ...models.problem_details import ProblemDetails
from ...models.query_record_view_response_dto import QueryRecordViewResponseDto
from ...types import UNSET, Response, Unset


def _get_kwargs(
    organization_id: int,
    *,
    body: list[CustomQueryRequestDto],
    text_search: str | Unset = UNSET,
    project_ids: list[int | str] | Unset = UNSET,
    page_number: int | str,
    page_size: int | str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    params: dict[str, Any] = {}

    params["textSearch"] = text_search

    json_project_ids: list[int | str] | Unset = UNSET
    if not isinstance(project_ids, Unset):
        json_project_ids = []
        for project_ids_item_data in project_ids:
            project_ids_item: int | str
            project_ids_item = project_ids_item_data
            json_project_ids.append(project_ids_item)

    params["projectIds"] = json_project_ids

    json_page_number: int | str
    json_page_number = page_number
    params["PageNumber"] = json_page_number

    json_page_size: int | str
    json_page_size = page_size
    params["PageSize"] = json_page_size

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/organizations/{organization_id}/query/records/advanced".format(
            organization_id=quote(str(organization_id), safe=""),
        ),
        "params": params,
    }

    _kwargs["json"] = []
    for body_item_data in body:
        body_item = body_item_data.to_dict()
        _kwargs["json"].append(body_item)

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ProblemDetails | list[QueryRecordViewResponseDto] | None:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        if isinstance(_response_200, dict):
            _response_200 = _response_200.get("items") or []
        for response_200_item_data in _response_200:
            response_200_item = QueryRecordViewResponseDto.from_dict(response_200_item_data)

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
) -> Response[ProblemDetails | list[QueryRecordViewResponseDto]]:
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
    body: list[CustomQueryRequestDto],
    text_search: str | Unset = UNSET,
    project_ids: list[int | str] | Unset = UNSET,
    page_number: int | str,
    page_size: int | str,
) -> Response[ProblemDetails | list[QueryRecordViewResponseDto]]:
    """
    Args:
        organization_id (int):
        text_search (str | Unset):
        project_ids (list[int | str] | Unset):
        page_number (int | str):
        page_size (int | str):
        body (list[CustomQueryRequestDto]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ProblemDetails | list[QueryRecordViewResponseDto]]
    """

    kwargs = _get_kwargs(
        organization_id=organization_id,
        body=body,
        text_search=text_search,
        project_ids=project_ids,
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
    body: list[CustomQueryRequestDto],
    text_search: str | Unset = UNSET,
    project_ids: list[int | str] | Unset = UNSET,
    page_number: int | str,
    page_size: int | str,
) -> ProblemDetails | list[QueryRecordViewResponseDto] | None:
    """
    Args:
        organization_id (int):
        text_search (str | Unset):
        project_ids (list[int | str] | Unset):
        page_number (int | str):
        page_size (int | str):
        body (list[CustomQueryRequestDto]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ProblemDetails | list[QueryRecordViewResponseDto]
    """

    return sync_detailed(
        organization_id=organization_id,
        client=client,
        body=body,
        text_search=text_search,
        project_ids=project_ids,
        page_number=page_number,
        page_size=page_size,
    ).parsed


async def asyncio_detailed(
    organization_id: int,
    *,
    client: AuthenticatedClient | Client,
    body: list[CustomQueryRequestDto],
    text_search: str | Unset = UNSET,
    project_ids: list[int | str] | Unset = UNSET,
    page_number: int | str,
    page_size: int | str,
) -> Response[ProblemDetails | list[QueryRecordViewResponseDto]]:
    """
    Args:
        organization_id (int):
        text_search (str | Unset):
        project_ids (list[int | str] | Unset):
        page_number (int | str):
        page_size (int | str):
        body (list[CustomQueryRequestDto]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ProblemDetails | list[QueryRecordViewResponseDto]]
    """

    kwargs = _get_kwargs(
        organization_id=organization_id,
        body=body,
        text_search=text_search,
        project_ids=project_ids,
        page_number=page_number,
        page_size=page_size,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    organization_id: int,
    *,
    client: AuthenticatedClient | Client,
    body: list[CustomQueryRequestDto],
    text_search: str | Unset = UNSET,
    project_ids: list[int | str] | Unset = UNSET,
    page_number: int | str,
    page_size: int | str,
) -> ProblemDetails | list[QueryRecordViewResponseDto] | None:
    """
    Args:
        organization_id (int):
        text_search (str | Unset):
        project_ids (list[int | str] | Unset):
        page_number (int | str):
        page_size (int | str):
        body (list[CustomQueryRequestDto]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ProblemDetails | list[QueryRecordViewResponseDto]
    """

    return (
        await asyncio_detailed(
            organization_id=organization_id,
            client=client,
            body=body,
            text_search=text_search,
            project_ids=project_ids,
            page_number=page_number,
            page_size=page_size,
        )
    ).parsed
