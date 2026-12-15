# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED.

from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.create_record_request_dto import CreateRecordRequestDto
from ...models.problem_details import ProblemDetails
from ...models.record_response_dto_v2 import RecordResponseDtoV2
from ...types import UNSET, Response, Unset


def _get_kwargs(
    organization_id: int,
    project_id: int,
    *,
    body: list[CreateRecordRequestDto],
    data_source_id: int | str,
    sensitivity_label_ids: list[int | str] | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    params: dict[str, Any] = {}

    json_data_source_id: int | str
    json_data_source_id = data_source_id
    params["dataSourceId"] = json_data_source_id

    json_sensitivity_label_ids: list[int | str] | Unset = UNSET
    if not isinstance(sensitivity_label_ids, Unset):
        json_sensitivity_label_ids = []
        for sensitivity_label_ids_item_data in sensitivity_label_ids:
            sensitivity_label_ids_item: int | str
            sensitivity_label_ids_item = sensitivity_label_ids_item_data
            json_sensitivity_label_ids.append(sensitivity_label_ids_item)

    params["sensitivityLabelIds"] = json_sensitivity_label_ids

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/organizations/{organization_id}/projects/{project_id}/records/bulk".format(
            organization_id=quote(str(organization_id), safe=""),
            project_id=quote(str(project_id), safe=""),
        ),
        "params": params,
    }

    _kwargs["json"] = []
    for body_item_data in body:
        body_item = body_item_data.to_dict()
        _kwargs["json"].append(body_item)

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ProblemDetails | list[RecordResponseDtoV2] | None:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in _response_200:
            response_200_item = RecordResponseDtoV2.from_dict(response_200_item_data)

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
) -> Response[ProblemDetails | list[RecordResponseDtoV2]]:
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
    body: list[CreateRecordRequestDto],
    data_source_id: int | str,
    sensitivity_label_ids: list[int | str] | Unset = UNSET,
) -> Response[ProblemDetails | list[RecordResponseDtoV2]]:
    """
    Args:
        organization_id (int):
        project_id (int):
        data_source_id (int | str):
        sensitivity_label_ids (list[int | str] | Unset):
        body (list[CreateRecordRequestDto]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ProblemDetails | list[RecordResponseDtoV2]]
    """

    kwargs = _get_kwargs(
        organization_id=organization_id,
        project_id=project_id,
        body=body,
        data_source_id=data_source_id,
        sensitivity_label_ids=sensitivity_label_ids,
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
    body: list[CreateRecordRequestDto],
    data_source_id: int | str,
    sensitivity_label_ids: list[int | str] | Unset = UNSET,
) -> ProblemDetails | list[RecordResponseDtoV2] | None:
    """
    Args:
        organization_id (int):
        project_id (int):
        data_source_id (int | str):
        sensitivity_label_ids (list[int | str] | Unset):
        body (list[CreateRecordRequestDto]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ProblemDetails | list[RecordResponseDtoV2]
    """

    return sync_detailed(
        organization_id=organization_id,
        project_id=project_id,
        client=client,
        body=body,
        data_source_id=data_source_id,
        sensitivity_label_ids=sensitivity_label_ids,
    ).parsed


async def asyncio_detailed(
    organization_id: int,
    project_id: int,
    *,
    client: AuthenticatedClient | Client,
    body: list[CreateRecordRequestDto],
    data_source_id: int | str,
    sensitivity_label_ids: list[int | str] | Unset = UNSET,
) -> Response[ProblemDetails | list[RecordResponseDtoV2]]:
    """
    Args:
        organization_id (int):
        project_id (int):
        data_source_id (int | str):
        sensitivity_label_ids (list[int | str] | Unset):
        body (list[CreateRecordRequestDto]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ProblemDetails | list[RecordResponseDtoV2]]
    """

    kwargs = _get_kwargs(
        organization_id=organization_id,
        project_id=project_id,
        body=body,
        data_source_id=data_source_id,
        sensitivity_label_ids=sensitivity_label_ids,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    organization_id: int,
    project_id: int,
    *,
    client: AuthenticatedClient | Client,
    body: list[CreateRecordRequestDto],
    data_source_id: int | str,
    sensitivity_label_ids: list[int | str] | Unset = UNSET,
) -> ProblemDetails | list[RecordResponseDtoV2] | None:
    """
    Args:
        organization_id (int):
        project_id (int):
        data_source_id (int | str):
        sensitivity_label_ids (list[int | str] | Unset):
        body (list[CreateRecordRequestDto]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ProblemDetails | list[RecordResponseDtoV2]
    """

    return (
        await asyncio_detailed(
            organization_id=organization_id,
            project_id=project_id,
            client=client,
            body=body,
            data_source_id=data_source_id,
            sensitivity_label_ids=sensitivity_label_ids,
        )
    ).parsed
