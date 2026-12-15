# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED.

from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.problem_details import ProblemDetails
from ...models.user_model_token_response_dto import UserModelTokenResponseDto
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    ai_model_config_id: int | str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_ai_model_config_id: int | str | Unset
    if isinstance(ai_model_config_id, Unset):
        json_ai_model_config_id = UNSET
    else:
        json_ai_model_config_id = ai_model_config_id
    params["aiModelConfigId"] = json_ai_model_config_id

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/model-tokens",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ProblemDetails | list[UserModelTokenResponseDto] | None:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in _response_200:
            response_200_item = UserModelTokenResponseDto.from_dict(response_200_item_data)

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
) -> Response[ProblemDetails | list[UserModelTokenResponseDto]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    ai_model_config_id: int | str | Unset = UNSET,
) -> Response[ProblemDetails | list[UserModelTokenResponseDto]]:
    """
    Args:
        ai_model_config_id (int | str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ProblemDetails | list[UserModelTokenResponseDto]]
    """

    kwargs = _get_kwargs(
        ai_model_config_id=ai_model_config_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    ai_model_config_id: int | str | Unset = UNSET,
) -> ProblemDetails | list[UserModelTokenResponseDto] | None:
    """
    Args:
        ai_model_config_id (int | str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ProblemDetails | list[UserModelTokenResponseDto]
    """

    return sync_detailed(
        client=client,
        ai_model_config_id=ai_model_config_id,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    ai_model_config_id: int | str | Unset = UNSET,
) -> Response[ProblemDetails | list[UserModelTokenResponseDto]]:
    """
    Args:
        ai_model_config_id (int | str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ProblemDetails | list[UserModelTokenResponseDto]]
    """

    kwargs = _get_kwargs(
        ai_model_config_id=ai_model_config_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    ai_model_config_id: int | str | Unset = UNSET,
) -> ProblemDetails | list[UserModelTokenResponseDto] | None:
    """
    Args:
        ai_model_config_id (int | str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ProblemDetails | list[UserModelTokenResponseDto]
    """

    return (
        await asyncio_detailed(
            client=client,
            ai_model_config_id=ai_model_config_id,
        )
    ).parsed
