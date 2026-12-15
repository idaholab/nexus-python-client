# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED.

from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.problem_details import ProblemDetails
from ...models.update_user_model_token_request_dto import UpdateUserModelTokenRequestDto
from ...models.user_model_token_response_dto import UserModelTokenResponseDto
from ...types import Response


def _get_kwargs(
    user_model_token_id: int,
    *,
    body: UpdateUserModelTokenRequestDto,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/model-tokens/{user_model_token_id}".format(
            user_model_token_id=quote(str(user_model_token_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ProblemDetails | UserModelTokenResponseDto | None:
    if response.status_code == 200:
        response_200 = UserModelTokenResponseDto.from_dict(response.json())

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
) -> Response[ProblemDetails | UserModelTokenResponseDto]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    user_model_token_id: int,
    *,
    client: AuthenticatedClient | Client,
    body: UpdateUserModelTokenRequestDto,
) -> Response[ProblemDetails | UserModelTokenResponseDto]:
    """
    Args:
        user_model_token_id (int):
        body (UpdateUserModelTokenRequestDto):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ProblemDetails | UserModelTokenResponseDto]
    """

    kwargs = _get_kwargs(
        user_model_token_id=user_model_token_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    user_model_token_id: int,
    *,
    client: AuthenticatedClient | Client,
    body: UpdateUserModelTokenRequestDto,
) -> ProblemDetails | UserModelTokenResponseDto | None:
    """
    Args:
        user_model_token_id (int):
        body (UpdateUserModelTokenRequestDto):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ProblemDetails | UserModelTokenResponseDto
    """

    return sync_detailed(
        user_model_token_id=user_model_token_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    user_model_token_id: int,
    *,
    client: AuthenticatedClient | Client,
    body: UpdateUserModelTokenRequestDto,
) -> Response[ProblemDetails | UserModelTokenResponseDto]:
    """
    Args:
        user_model_token_id (int):
        body (UpdateUserModelTokenRequestDto):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ProblemDetails | UserModelTokenResponseDto]
    """

    kwargs = _get_kwargs(
        user_model_token_id=user_model_token_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    user_model_token_id: int,
    *,
    client: AuthenticatedClient | Client,
    body: UpdateUserModelTokenRequestDto,
) -> ProblemDetails | UserModelTokenResponseDto | None:
    """
    Args:
        user_model_token_id (int):
        body (UpdateUserModelTokenRequestDto):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ProblemDetails | UserModelTokenResponseDto
    """

    return (
        await asyncio_detailed(
            user_model_token_id=user_model_token_id,
            client=client,
            body=body,
        )
    ).parsed
