# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED.

from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.edge_response_dto import EdgeResponseDto
from ...models.update_edge_request_dto import UpdateEdgeRequestDto
from ...types import UNSET, Response


def _get_kwargs(
    organization_id: int,
    project_id: int,
    *,
    body: UpdateEdgeRequestDto,
    origin_id: int | str,
    destination_id: int | str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    params: dict[str, Any] = {}

    json_origin_id: int | str
    json_origin_id = origin_id
    params["originId"] = json_origin_id

    json_destination_id: int | str
    json_destination_id = destination_id
    params["destinationId"] = json_destination_id

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/organizations/{organization_id}/projects/{project_id}/edges/by-relationship".format(
            organization_id=quote(str(organization_id), safe=""),
            project_id=quote(str(project_id), safe=""),
        ),
        "params": params,
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Any | EdgeResponseDto | None:
    if response.status_code == 200:
        response_200 = EdgeResponseDto.from_dict(response.json())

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
) -> Response[Any | EdgeResponseDto]:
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
    body: UpdateEdgeRequestDto,
    origin_id: int | str,
    destination_id: int | str,
) -> Response[Any | EdgeResponseDto]:
    """
    Args:
        organization_id (int):
        project_id (int):
        origin_id (int | str):
        destination_id (int | str):
        body (UpdateEdgeRequestDto):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | EdgeResponseDto]
    """

    kwargs = _get_kwargs(
        organization_id=organization_id,
        project_id=project_id,
        body=body,
        origin_id=origin_id,
        destination_id=destination_id,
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
    body: UpdateEdgeRequestDto,
    origin_id: int | str,
    destination_id: int | str,
) -> Any | EdgeResponseDto | None:
    """
    Args:
        organization_id (int):
        project_id (int):
        origin_id (int | str):
        destination_id (int | str):
        body (UpdateEdgeRequestDto):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | EdgeResponseDto
    """

    return sync_detailed(
        organization_id=organization_id,
        project_id=project_id,
        client=client,
        body=body,
        origin_id=origin_id,
        destination_id=destination_id,
    ).parsed


async def asyncio_detailed(
    organization_id: int,
    project_id: int,
    *,
    client: AuthenticatedClient | Client,
    body: UpdateEdgeRequestDto,
    origin_id: int | str,
    destination_id: int | str,
) -> Response[Any | EdgeResponseDto]:
    """
    Args:
        organization_id (int):
        project_id (int):
        origin_id (int | str):
        destination_id (int | str):
        body (UpdateEdgeRequestDto):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | EdgeResponseDto]
    """

    kwargs = _get_kwargs(
        organization_id=organization_id,
        project_id=project_id,
        body=body,
        origin_id=origin_id,
        destination_id=destination_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    organization_id: int,
    project_id: int,
    *,
    client: AuthenticatedClient | Client,
    body: UpdateEdgeRequestDto,
    origin_id: int | str,
    destination_id: int | str,
) -> Any | EdgeResponseDto | None:
    """
    Args:
        organization_id (int):
        project_id (int):
        origin_id (int | str):
        destination_id (int | str):
        body (UpdateEdgeRequestDto):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | EdgeResponseDto
    """

    return (
        await asyncio_detailed(
            organization_id=organization_id,
            project_id=project_id,
            client=client,
            body=body,
            origin_id=origin_id,
            destination_id=destination_id,
        )
    ).parsed
