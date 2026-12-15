# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED.

from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.backfill_file_sizes_response_dto import BackfillFileSizesResponseDto
from ...models.problem_details import ProblemDetails
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    organization_id: int | str | Unset = UNSET,
    project_id: int | str | Unset = UNSET,
    after_record_id: int | str | Unset = UNSET,
    batch_size: int | str = 500,
    max_batches: int | str = 5,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_organization_id: int | str | Unset
    if isinstance(organization_id, Unset):
        json_organization_id = UNSET
    else:
        json_organization_id = organization_id
    params["organizationId"] = json_organization_id

    json_project_id: int | str | Unset
    if isinstance(project_id, Unset):
        json_project_id = UNSET
    else:
        json_project_id = project_id
    params["projectId"] = json_project_id

    json_after_record_id: int | str | Unset
    if isinstance(after_record_id, Unset):
        json_after_record_id = UNSET
    else:
        json_after_record_id = after_record_id
    params["afterRecordId"] = json_after_record_id

    json_batch_size: int | str
    json_batch_size = batch_size
    params["batchSize"] = json_batch_size

    json_max_batches: int | str
    json_max_batches = max_batches
    params["maxBatches"] = json_max_batches

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/maintenance/backfill-file-sizes",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> BackfillFileSizesResponseDto | ProblemDetails | None:
    if response.status_code == 200:
        response_200 = BackfillFileSizesResponseDto.from_dict(response.json())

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
) -> Response[BackfillFileSizesResponseDto | ProblemDetails]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    organization_id: int | str | Unset = UNSET,
    project_id: int | str | Unset = UNSET,
    after_record_id: int | str | Unset = UNSET,
    batch_size: int | str = 500,
    max_batches: int | str = 5,
) -> Response[BackfillFileSizesResponseDto | ProblemDetails]:
    """
    Args:
        organization_id (int | str | Unset):
        project_id (int | str | Unset):
        after_record_id (int | str | Unset):
        batch_size (int | str):  Default: 500.
        max_batches (int | str):  Default: 5.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BackfillFileSizesResponseDto | ProblemDetails]
    """

    kwargs = _get_kwargs(
        organization_id=organization_id,
        project_id=project_id,
        after_record_id=after_record_id,
        batch_size=batch_size,
        max_batches=max_batches,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    organization_id: int | str | Unset = UNSET,
    project_id: int | str | Unset = UNSET,
    after_record_id: int | str | Unset = UNSET,
    batch_size: int | str = 500,
    max_batches: int | str = 5,
) -> BackfillFileSizesResponseDto | ProblemDetails | None:
    """
    Args:
        organization_id (int | str | Unset):
        project_id (int | str | Unset):
        after_record_id (int | str | Unset):
        batch_size (int | str):  Default: 500.
        max_batches (int | str):  Default: 5.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BackfillFileSizesResponseDto | ProblemDetails
    """

    return sync_detailed(
        client=client,
        organization_id=organization_id,
        project_id=project_id,
        after_record_id=after_record_id,
        batch_size=batch_size,
        max_batches=max_batches,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    organization_id: int | str | Unset = UNSET,
    project_id: int | str | Unset = UNSET,
    after_record_id: int | str | Unset = UNSET,
    batch_size: int | str = 500,
    max_batches: int | str = 5,
) -> Response[BackfillFileSizesResponseDto | ProblemDetails]:
    """
    Args:
        organization_id (int | str | Unset):
        project_id (int | str | Unset):
        after_record_id (int | str | Unset):
        batch_size (int | str):  Default: 500.
        max_batches (int | str):  Default: 5.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BackfillFileSizesResponseDto | ProblemDetails]
    """

    kwargs = _get_kwargs(
        organization_id=organization_id,
        project_id=project_id,
        after_record_id=after_record_id,
        batch_size=batch_size,
        max_batches=max_batches,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    organization_id: int | str | Unset = UNSET,
    project_id: int | str | Unset = UNSET,
    after_record_id: int | str | Unset = UNSET,
    batch_size: int | str = 500,
    max_batches: int | str = 5,
) -> BackfillFileSizesResponseDto | ProblemDetails | None:
    """
    Args:
        organization_id (int | str | Unset):
        project_id (int | str | Unset):
        after_record_id (int | str | Unset):
        batch_size (int | str):  Default: 500.
        max_batches (int | str):  Default: 5.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BackfillFileSizesResponseDto | ProblemDetails
    """

    return (
        await asyncio_detailed(
            client=client,
            organization_id=organization_id,
            project_id=project_id,
            after_record_id=after_record_id,
            batch_size=batch_size,
            max_batches=max_batches,
        )
    ).parsed
