# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED.

from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.api_upload_file_chunk_body import ApiUploadFileChunkBody
from ...models.problem_details import ProblemDetails
from ...types import UNSET, Response, Unset


def _get_kwargs(
    organization_id: int,
    project_id: int,
    *,
    body: ApiUploadFileChunkBody,
    data_source_id: int | str | Unset = UNSET,
    object_storage_id: int | str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    params: dict[str, Any] = {}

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
        "method": "post",
        "url": "/organizations/{organization_id}/projects/{project_id}/files/upload/chunk".format(
            organization_id=quote(str(organization_id), safe=""),
            project_id=quote(str(project_id), safe=""),
        ),
        "params": params,
    }

    _kwargs["files"] = body.to_multipart()

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Any | ProblemDetails | None:
    if response.status_code == 200:
        response_200 = cast(Any, None)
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
) -> Response[Any | ProblemDetails]:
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
    body: ApiUploadFileChunkBody,
    data_source_id: int | str | Unset = UNSET,
    object_storage_id: int | str | Unset = UNSET,
) -> Response[Any | ProblemDetails]:
    """
    Args:
        organization_id (int):
        project_id (int):
        data_source_id (int | str | Unset):
        object_storage_id (int | str | Unset):
        body (ApiUploadFileChunkBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | ProblemDetails]
    """

    kwargs = _get_kwargs(
        organization_id=organization_id,
        project_id=project_id,
        body=body,
        data_source_id=data_source_id,
        object_storage_id=object_storage_id,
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
    body: ApiUploadFileChunkBody,
    data_source_id: int | str | Unset = UNSET,
    object_storage_id: int | str | Unset = UNSET,
) -> Any | ProblemDetails | None:
    """
    Args:
        organization_id (int):
        project_id (int):
        data_source_id (int | str | Unset):
        object_storage_id (int | str | Unset):
        body (ApiUploadFileChunkBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | ProblemDetails
    """

    return sync_detailed(
        organization_id=organization_id,
        project_id=project_id,
        client=client,
        body=body,
        data_source_id=data_source_id,
        object_storage_id=object_storage_id,
    ).parsed


async def asyncio_detailed(
    organization_id: int,
    project_id: int,
    *,
    client: AuthenticatedClient | Client,
    body: ApiUploadFileChunkBody,
    data_source_id: int | str | Unset = UNSET,
    object_storage_id: int | str | Unset = UNSET,
) -> Response[Any | ProblemDetails]:
    """
    Args:
        organization_id (int):
        project_id (int):
        data_source_id (int | str | Unset):
        object_storage_id (int | str | Unset):
        body (ApiUploadFileChunkBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | ProblemDetails]
    """

    kwargs = _get_kwargs(
        organization_id=organization_id,
        project_id=project_id,
        body=body,
        data_source_id=data_source_id,
        object_storage_id=object_storage_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    organization_id: int,
    project_id: int,
    *,
    client: AuthenticatedClient | Client,
    body: ApiUploadFileChunkBody,
    data_source_id: int | str | Unset = UNSET,
    object_storage_id: int | str | Unset = UNSET,
) -> Any | ProblemDetails | None:
    """
    Args:
        organization_id (int):
        project_id (int):
        data_source_id (int | str | Unset):
        object_storage_id (int | str | Unset):
        body (ApiUploadFileChunkBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | ProblemDetails
    """

    return (
        await asyncio_detailed(
            organization_id=organization_id,
            project_id=project_id,
            client=client,
            body=body,
            data_source_id=data_source_id,
            object_storage_id=object_storage_id,
        )
    ).parsed
