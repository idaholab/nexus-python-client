# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED.

from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.historical_edge_response_dto import HistoricalEdgeResponseDto
from ...models.problem_details import ProblemDetails
from ...types import UNSET, Response


def _get_kwargs(
    organization_id: int,
    project_id: int,
    *,
    origin_id: int | str,
    destination_id: int | str,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_origin_id: int | str
    json_origin_id = origin_id
    params["originId"] = json_origin_id

    json_destination_id: int | str
    json_destination_id = destination_id
    params["destinationId"] = json_destination_id

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/organizations/{organization_id}/projects/{project_id}/edges/historical/by-relationship/history".format(
            organization_id=quote(str(organization_id), safe=""),
            project_id=quote(str(project_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ProblemDetails | list[HistoricalEdgeResponseDto] | None:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in _response_200:
            response_200_item = HistoricalEdgeResponseDto.from_dict(response_200_item_data)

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
) -> Response[ProblemDetails | list[HistoricalEdgeResponseDto]]:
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
    origin_id: int | str,
    destination_id: int | str,
) -> Response[ProblemDetails | list[HistoricalEdgeResponseDto]]:
    """
    Args:
        organization_id (int):
        project_id (int):
        origin_id (int | str):
        destination_id (int | str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ProblemDetails | list[HistoricalEdgeResponseDto]]
    """

    kwargs = _get_kwargs(
        organization_id=organization_id,
        project_id=project_id,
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
    origin_id: int | str,
    destination_id: int | str,
) -> ProblemDetails | list[HistoricalEdgeResponseDto] | None:
    """
    Args:
        organization_id (int):
        project_id (int):
        origin_id (int | str):
        destination_id (int | str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ProblemDetails | list[HistoricalEdgeResponseDto]
    """

    return sync_detailed(
        organization_id=organization_id,
        project_id=project_id,
        client=client,
        origin_id=origin_id,
        destination_id=destination_id,
    ).parsed


async def asyncio_detailed(
    organization_id: int,
    project_id: int,
    *,
    client: AuthenticatedClient | Client,
    origin_id: int | str,
    destination_id: int | str,
) -> Response[ProblemDetails | list[HistoricalEdgeResponseDto]]:
    """
    Args:
        organization_id (int):
        project_id (int):
        origin_id (int | str):
        destination_id (int | str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ProblemDetails | list[HistoricalEdgeResponseDto]]
    """

    kwargs = _get_kwargs(
        organization_id=organization_id,
        project_id=project_id,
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
    origin_id: int | str,
    destination_id: int | str,
) -> ProblemDetails | list[HistoricalEdgeResponseDto] | None:
    """
    Args:
        organization_id (int):
        project_id (int):
        origin_id (int | str):
        destination_id (int | str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ProblemDetails | list[HistoricalEdgeResponseDto]
    """

    return (
        await asyncio_detailed(
            organization_id=organization_id,
            project_id=project_id,
            client=client,
            origin_id=origin_id,
            destination_id=destination_id,
        )
    ).parsed
