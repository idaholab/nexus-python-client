# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED.

from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.api_append_tabular_file_body import ApiAppendTabularFileBody
from ...types import UNSET, Response


def _get_kwargs(
    organization_id: int,
    project_id: int,
    record_id: int,
    *,
    body: ApiAppendTabularFileBody,
    part_number: int | str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    params: dict[str, Any] = {}

    json_part_number: int | str
    json_part_number = part_number
    params["partNumber"] = json_part_number

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/organizations/{organization_id}/projects/{project_id}/records/{record_id}/olap/append".format(
            organization_id=quote(str(organization_id), safe=""),
            project_id=quote(str(project_id), safe=""),
            record_id=quote(str(record_id), safe=""),
        ),
        "params": params,
    }

    _kwargs["files"] = body.to_multipart()

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Any | str | None:
    if response.status_code == 200:
        response_200 = response.text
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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Any | str]:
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
    body: ApiAppendTabularFileBody,
    part_number: int | str,
) -> Response[Any | str]:
    """
    Args:
        organization_id (int):
        project_id (int):
        record_id (int):
        part_number (int | str):
        body (ApiAppendTabularFileBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | str]
    """

    kwargs = _get_kwargs(
        organization_id=organization_id,
        project_id=project_id,
        record_id=record_id,
        body=body,
        part_number=part_number,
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
    body: ApiAppendTabularFileBody,
    part_number: int | str,
) -> Any | str | None:
    """
    Args:
        organization_id (int):
        project_id (int):
        record_id (int):
        part_number (int | str):
        body (ApiAppendTabularFileBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | str
    """

    return sync_detailed(
        organization_id=organization_id,
        project_id=project_id,
        record_id=record_id,
        client=client,
        body=body,
        part_number=part_number,
    ).parsed


async def asyncio_detailed(
    organization_id: int,
    project_id: int,
    record_id: int,
    *,
    client: AuthenticatedClient | Client,
    body: ApiAppendTabularFileBody,
    part_number: int | str,
) -> Response[Any | str]:
    """
    Args:
        organization_id (int):
        project_id (int):
        record_id (int):
        part_number (int | str):
        body (ApiAppendTabularFileBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | str]
    """

    kwargs = _get_kwargs(
        organization_id=organization_id,
        project_id=project_id,
        record_id=record_id,
        body=body,
        part_number=part_number,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    organization_id: int,
    project_id: int,
    record_id: int,
    *,
    client: AuthenticatedClient | Client,
    body: ApiAppendTabularFileBody,
    part_number: int | str,
) -> Any | str | None:
    """
    Args:
        organization_id (int):
        project_id (int):
        record_id (int):
        part_number (int | str):
        body (ApiAppendTabularFileBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | str
    """

    return (
        await asyncio_detailed(
            organization_id=organization_id,
            project_id=project_id,
            record_id=record_id,
            client=client,
            body=body,
            part_number=part_number,
        )
    ).parsed
