# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED.

from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.ai_model_config_response_dto import AiModelConfigResponseDto
from ...models.problem_details import ProblemDetails
from ...types import UNSET, Response


def _get_kwargs(
    organization_id: int,
    project_id: int,
    ai_model_config_id: int,
    *,
    hide_archived: bool = True,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["hideArchived"] = hide_archived

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/organizations/{organization_id}/projects/{project_id}/ai-model-configs/{ai_model_config_id}".format(
            organization_id=quote(str(organization_id), safe=""),
            project_id=quote(str(project_id), safe=""),
            ai_model_config_id=quote(str(ai_model_config_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> AiModelConfigResponseDto | ProblemDetails | None:
    if response.status_code == 200:
        response_200 = AiModelConfigResponseDto.from_dict(response.json())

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
) -> Response[AiModelConfigResponseDto | ProblemDetails]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    organization_id: int,
    project_id: int,
    ai_model_config_id: int,
    *,
    client: AuthenticatedClient | Client,
    hide_archived: bool = True,
) -> Response[AiModelConfigResponseDto | ProblemDetails]:
    """
    Args:
        organization_id (int):
        project_id (int):
        ai_model_config_id (int):
        hide_archived (bool):  Default: True.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AiModelConfigResponseDto | ProblemDetails]
    """

    kwargs = _get_kwargs(
        organization_id=organization_id,
        project_id=project_id,
        ai_model_config_id=ai_model_config_id,
        hide_archived=hide_archived,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    organization_id: int,
    project_id: int,
    ai_model_config_id: int,
    *,
    client: AuthenticatedClient | Client,
    hide_archived: bool = True,
) -> AiModelConfigResponseDto | ProblemDetails | None:
    """
    Args:
        organization_id (int):
        project_id (int):
        ai_model_config_id (int):
        hide_archived (bool):  Default: True.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AiModelConfigResponseDto | ProblemDetails
    """

    return sync_detailed(
        organization_id=organization_id,
        project_id=project_id,
        ai_model_config_id=ai_model_config_id,
        client=client,
        hide_archived=hide_archived,
    ).parsed


async def asyncio_detailed(
    organization_id: int,
    project_id: int,
    ai_model_config_id: int,
    *,
    client: AuthenticatedClient | Client,
    hide_archived: bool = True,
) -> Response[AiModelConfigResponseDto | ProblemDetails]:
    """
    Args:
        organization_id (int):
        project_id (int):
        ai_model_config_id (int):
        hide_archived (bool):  Default: True.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AiModelConfigResponseDto | ProblemDetails]
    """

    kwargs = _get_kwargs(
        organization_id=organization_id,
        project_id=project_id,
        ai_model_config_id=ai_model_config_id,
        hide_archived=hide_archived,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    organization_id: int,
    project_id: int,
    ai_model_config_id: int,
    *,
    client: AuthenticatedClient | Client,
    hide_archived: bool = True,
) -> AiModelConfigResponseDto | ProblemDetails | None:
    """
    Args:
        organization_id (int):
        project_id (int):
        ai_model_config_id (int):
        hide_archived (bool):  Default: True.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AiModelConfigResponseDto | ProblemDetails
    """

    return (
        await asyncio_detailed(
            organization_id=organization_id,
            project_id=project_id,
            ai_model_config_id=ai_model_config_id,
            client=client,
            hide_archived=hide_archived,
        )
    ).parsed
