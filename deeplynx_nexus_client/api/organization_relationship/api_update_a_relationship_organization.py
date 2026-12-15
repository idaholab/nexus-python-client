# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED.

from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.relationship_response_dto import RelationshipResponseDto
from ...models.update_relationship_request_dto import UpdateRelationshipRequestDto
from ...types import Response


def _get_kwargs(
    organization_id: int,
    relationship_id: int,
    *,
    body: UpdateRelationshipRequestDto,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/organizations/{organization_id}/relationships/{relationship_id}".format(
            organization_id=quote(str(organization_id), safe=""),
            relationship_id=quote(str(relationship_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | RelationshipResponseDto | None:
    if response.status_code == 200:
        response_200 = RelationshipResponseDto.from_dict(response.json())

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
) -> Response[Any | RelationshipResponseDto]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    organization_id: int,
    relationship_id: int,
    *,
    client: AuthenticatedClient | Client,
    body: UpdateRelationshipRequestDto,
) -> Response[Any | RelationshipResponseDto]:
    """
    Args:
        organization_id (int):
        relationship_id (int):
        body (UpdateRelationshipRequestDto):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | RelationshipResponseDto]
    """

    kwargs = _get_kwargs(
        organization_id=organization_id,
        relationship_id=relationship_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    organization_id: int,
    relationship_id: int,
    *,
    client: AuthenticatedClient | Client,
    body: UpdateRelationshipRequestDto,
) -> Any | RelationshipResponseDto | None:
    """
    Args:
        organization_id (int):
        relationship_id (int):
        body (UpdateRelationshipRequestDto):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | RelationshipResponseDto
    """

    return sync_detailed(
        organization_id=organization_id,
        relationship_id=relationship_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    organization_id: int,
    relationship_id: int,
    *,
    client: AuthenticatedClient | Client,
    body: UpdateRelationshipRequestDto,
) -> Response[Any | RelationshipResponseDto]:
    """
    Args:
        organization_id (int):
        relationship_id (int):
        body (UpdateRelationshipRequestDto):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | RelationshipResponseDto]
    """

    kwargs = _get_kwargs(
        organization_id=organization_id,
        relationship_id=relationship_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    organization_id: int,
    relationship_id: int,
    *,
    client: AuthenticatedClient | Client,
    body: UpdateRelationshipRequestDto,
) -> Any | RelationshipResponseDto | None:
    """
    Args:
        organization_id (int):
        relationship_id (int):
        body (UpdateRelationshipRequestDto):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | RelationshipResponseDto
    """

    return (
        await asyncio_detailed(
            organization_id=organization_id,
            relationship_id=relationship_id,
            client=client,
            body=body,
        )
    ).parsed
