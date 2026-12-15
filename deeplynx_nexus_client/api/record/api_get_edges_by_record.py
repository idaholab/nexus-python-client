# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED.

from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.related_records_response_dto import RelatedRecordsResponseDto
from ...types import UNSET, Response


def _get_kwargs(
    organization_id: int,
    project_id: int,
    record_id: int,
    *,
    is_origin: bool,
    page: int | str,
    page_size: int | str = 20,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["isOrigin"] = is_origin

    json_page: int | str
    json_page = page
    params["page"] = json_page

    json_page_size: int | str
    json_page_size = page_size
    params["pageSize"] = json_page_size

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/organizations/{organization_id}/projects/{project_id}/records/{record_id}/edges".format(
            organization_id=quote(str(organization_id), safe=""),
            project_id=quote(str(project_id), safe=""),
            record_id=quote(str(record_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | list[RelatedRecordsResponseDto] | None:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in _response_200:
            response_200_item = RelatedRecordsResponseDto.from_dict(response_200_item_data)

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
) -> Response[Any | list[RelatedRecordsResponseDto]]:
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
    is_origin: bool,
    page: int | str,
    page_size: int | str = 20,
) -> Response[Any | list[RelatedRecordsResponseDto]]:
    """
    Args:
        organization_id (int):
        project_id (int):
        record_id (int):
        is_origin (bool):
        page (int | str):
        page_size (int | str):  Default: 20.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | list[RelatedRecordsResponseDto]]
    """

    kwargs = _get_kwargs(
        organization_id=organization_id,
        project_id=project_id,
        record_id=record_id,
        is_origin=is_origin,
        page=page,
        page_size=page_size,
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
    is_origin: bool,
    page: int | str,
    page_size: int | str = 20,
) -> Any | list[RelatedRecordsResponseDto] | None:
    """
    Args:
        organization_id (int):
        project_id (int):
        record_id (int):
        is_origin (bool):
        page (int | str):
        page_size (int | str):  Default: 20.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | list[RelatedRecordsResponseDto]
    """

    return sync_detailed(
        organization_id=organization_id,
        project_id=project_id,
        record_id=record_id,
        client=client,
        is_origin=is_origin,
        page=page,
        page_size=page_size,
    ).parsed


async def asyncio_detailed(
    organization_id: int,
    project_id: int,
    record_id: int,
    *,
    client: AuthenticatedClient | Client,
    is_origin: bool,
    page: int | str,
    page_size: int | str = 20,
) -> Response[Any | list[RelatedRecordsResponseDto]]:
    """
    Args:
        organization_id (int):
        project_id (int):
        record_id (int):
        is_origin (bool):
        page (int | str):
        page_size (int | str):  Default: 20.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | list[RelatedRecordsResponseDto]]
    """

    kwargs = _get_kwargs(
        organization_id=organization_id,
        project_id=project_id,
        record_id=record_id,
        is_origin=is_origin,
        page=page,
        page_size=page_size,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    organization_id: int,
    project_id: int,
    record_id: int,
    *,
    client: AuthenticatedClient | Client,
    is_origin: bool,
    page: int | str,
    page_size: int | str = 20,
) -> Any | list[RelatedRecordsResponseDto] | None:
    """
    Args:
        organization_id (int):
        project_id (int):
        record_id (int):
        is_origin (bool):
        page (int | str):
        page_size (int | str):  Default: 20.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | list[RelatedRecordsResponseDto]
    """

    return (
        await asyncio_detailed(
            organization_id=organization_id,
            project_id=project_id,
            record_id=record_id,
            client=client,
            is_origin=is_origin,
            page=page,
            page_size=page_size,
        )
    ).parsed
