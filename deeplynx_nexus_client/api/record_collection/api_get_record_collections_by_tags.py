# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED.

from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.record_collection_response_dto import RecordCollectionResponseDto
from ...types import UNSET, Response, Unset


def _get_kwargs(
    organization_id: int,
    project_id: int,
    *,
    tag_ids: list[int | str] | Unset = UNSET,
    hide_archived: bool = True,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_tag_ids: list[int | str] | Unset = UNSET
    if not isinstance(tag_ids, Unset):
        json_tag_ids = []
        for tag_ids_item_data in tag_ids:
            tag_ids_item: int | str
            tag_ids_item = tag_ids_item_data
            json_tag_ids.append(tag_ids_item)

    params["tagIds"] = json_tag_ids

    params["hideArchived"] = hide_archived

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/organizations/{organization_id}/projects/{project_id}/record-collections/by-tags".format(
            organization_id=quote(str(organization_id), safe=""),
            project_id=quote(str(project_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | list[RecordCollectionResponseDto] | None:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in _response_200:
            response_200_item = RecordCollectionResponseDto.from_dict(response_200_item_data)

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
) -> Response[Any | list[RecordCollectionResponseDto]]:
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
    tag_ids: list[int | str] | Unset = UNSET,
    hide_archived: bool = True,
) -> Response[Any | list[RecordCollectionResponseDto]]:
    """
    Args:
        organization_id (int):
        project_id (int):
        tag_ids (list[int | str] | Unset):
        hide_archived (bool):  Default: True.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | list[RecordCollectionResponseDto]]
    """

    kwargs = _get_kwargs(
        organization_id=organization_id,
        project_id=project_id,
        tag_ids=tag_ids,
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
    tag_ids: list[int | str] | Unset = UNSET,
    hide_archived: bool = True,
) -> Any | list[RecordCollectionResponseDto] | None:
    """
    Args:
        organization_id (int):
        project_id (int):
        tag_ids (list[int | str] | Unset):
        hide_archived (bool):  Default: True.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | list[RecordCollectionResponseDto]
    """

    return sync_detailed(
        organization_id=organization_id,
        project_id=project_id,
        client=client,
        tag_ids=tag_ids,
        hide_archived=hide_archived,
    ).parsed


async def asyncio_detailed(
    organization_id: int,
    project_id: int,
    *,
    client: AuthenticatedClient | Client,
    tag_ids: list[int | str] | Unset = UNSET,
    hide_archived: bool = True,
) -> Response[Any | list[RecordCollectionResponseDto]]:
    """
    Args:
        organization_id (int):
        project_id (int):
        tag_ids (list[int | str] | Unset):
        hide_archived (bool):  Default: True.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | list[RecordCollectionResponseDto]]
    """

    kwargs = _get_kwargs(
        organization_id=organization_id,
        project_id=project_id,
        tag_ids=tag_ids,
        hide_archived=hide_archived,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    organization_id: int,
    project_id: int,
    *,
    client: AuthenticatedClient | Client,
    tag_ids: list[int | str] | Unset = UNSET,
    hide_archived: bool = True,
) -> Any | list[RecordCollectionResponseDto] | None:
    """
    Args:
        organization_id (int):
        project_id (int):
        tag_ids (list[int | str] | Unset):
        hide_archived (bool):  Default: True.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | list[RecordCollectionResponseDto]
    """

    return (
        await asyncio_detailed(
            organization_id=organization_id,
            project_id=project_id,
            client=client,
            tag_ids=tag_ids,
            hide_archived=hide_archived,
        )
    ).parsed
