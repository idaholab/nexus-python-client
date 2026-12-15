# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED.

from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...types import UNSET, Response, Unset


def _get_kwargs(
    organization_id: int,
    project_id: int,
    upload_id: str,
    *,
    user_id: int | str,
    data_source_id: int | str | Unset = UNSET,
    object_storage_id: int | str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_user_id: int | str
    json_user_id = user_id
    params["userId"] = json_user_id

    json_data_source_id: int | str | Unset
    if isinstance(data_source_id, Unset):
        json_data_source_id = UNSET
    else:
        json_data_source_id = data_source_id
    params["dataSourceId"] = json_data_source_id

    json_object_storage_id: int | str | Unset
    if isinstance(object_storage_id, Unset):
        json_object_storage_id = UNSET
    else:
        json_object_storage_id = object_storage_id
    params["objectStorageId"] = json_object_storage_id

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/organizations/{organization_id}/projects/{project_id}/files/res-upload/{upload_id}".format(
            organization_id=quote(str(organization_id), safe=""),
            project_id=quote(str(project_id), safe=""),
            upload_id=quote(str(upload_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Any | None:
    if response.status_code == 200:
        return None

    if response.status_code == 401:
        return None

    if response.status_code == 403:
        return None

    if response.status_code == 500:
        return None

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Any]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    organization_id: int,
    project_id: int,
    upload_id: str,
    *,
    client: AuthenticatedClient | Client,
    user_id: int | str,
    data_source_id: int | str | Unset = UNSET,
    object_storage_id: int | str | Unset = UNSET,
) -> Response[Any]:
    """
    Args:
        organization_id (int):
        project_id (int):
        upload_id (str):
        user_id (int | str):
        data_source_id (int | str | Unset):
        object_storage_id (int | str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any]
    """

    kwargs = _get_kwargs(
        organization_id=organization_id,
        project_id=project_id,
        upload_id=upload_id,
        user_id=user_id,
        data_source_id=data_source_id,
        object_storage_id=object_storage_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


async def asyncio_detailed(
    organization_id: int,
    project_id: int,
    upload_id: str,
    *,
    client: AuthenticatedClient | Client,
    user_id: int | str,
    data_source_id: int | str | Unset = UNSET,
    object_storage_id: int | str | Unset = UNSET,
) -> Response[Any]:
    """
    Args:
        organization_id (int):
        project_id (int):
        upload_id (str):
        user_id (int | str):
        data_source_id (int | str | Unset):
        object_storage_id (int | str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any]
    """

    kwargs = _get_kwargs(
        organization_id=organization_id,
        project_id=project_id,
        upload_id=upload_id,
        user_id=user_id,
        data_source_id=data_source_id,
        object_storage_id=object_storage_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)
