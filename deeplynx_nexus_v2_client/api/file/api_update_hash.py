# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED.

from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.problem_details import ProblemDetails
from ...models.record_response_dto_v2 import RecordResponseDtoV2
from ...models.update_file_content_hash_request_dto import UpdateFileContentHashRequestDto
from ...types import Response


def _get_kwargs(
    organization_id: int,
    project_id: int,
    record_id: int,
    *,
    body: UpdateFileContentHashRequestDto,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/organizations/{organization_id}/projects/{project_id}/files/{record_id}/hash".format(
            organization_id=quote(str(organization_id), safe=""),
            project_id=quote(str(project_id), safe=""),
            record_id=quote(str(record_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ProblemDetails | RecordResponseDtoV2 | None:
    if response.status_code == 200:
        response_200 = RecordResponseDtoV2.from_dict(response.json())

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
) -> Response[ProblemDetails | RecordResponseDtoV2]:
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
    body: UpdateFileContentHashRequestDto,
) -> Response[ProblemDetails | RecordResponseDtoV2]:
    """
    Args:
        organization_id (int):
        project_id (int):
        record_id (int):
        body (UpdateFileContentHashRequestDto):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ProblemDetails | RecordResponseDtoV2]
    """

    kwargs = _get_kwargs(
        organization_id=organization_id,
        project_id=project_id,
        record_id=record_id,
        body=body,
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
    body: UpdateFileContentHashRequestDto,
) -> ProblemDetails | RecordResponseDtoV2 | None:
    """
    Args:
        organization_id (int):
        project_id (int):
        record_id (int):
        body (UpdateFileContentHashRequestDto):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ProblemDetails | RecordResponseDtoV2
    """

    return sync_detailed(
        organization_id=organization_id,
        project_id=project_id,
        record_id=record_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    organization_id: int,
    project_id: int,
    record_id: int,
    *,
    client: AuthenticatedClient | Client,
    body: UpdateFileContentHashRequestDto,
) -> Response[ProblemDetails | RecordResponseDtoV2]:
    """
    Args:
        organization_id (int):
        project_id (int):
        record_id (int):
        body (UpdateFileContentHashRequestDto):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ProblemDetails | RecordResponseDtoV2]
    """

    kwargs = _get_kwargs(
        organization_id=organization_id,
        project_id=project_id,
        record_id=record_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    organization_id: int,
    project_id: int,
    record_id: int,
    *,
    client: AuthenticatedClient | Client,
    body: UpdateFileContentHashRequestDto,
) -> ProblemDetails | RecordResponseDtoV2 | None:
    """
    Args:
        organization_id (int):
        project_id (int):
        record_id (int):
        body (UpdateFileContentHashRequestDto):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ProblemDetails | RecordResponseDtoV2
    """

    return (
        await asyncio_detailed(
            organization_id=organization_id,
            project_id=project_id,
            record_id=record_id,
            client=client,
            body=body,
        )
    ).parsed
