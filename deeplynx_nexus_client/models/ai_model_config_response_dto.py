# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED.

from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="AiModelConfigResponseDto")


@_attrs_define
class AiModelConfigResponseDto:
    """
    Attributes:
        id (int | str | Unset):
        organization_id (int | str | Unset):
        project_id (int | None | str | Unset):
        server_url (str | Unset):
        model_provider (str | Unset):
        model_name (str | Unset):
        model_type (str | Unset):
        requires_token (bool | Unset):
        default (bool | Unset):
        is_archived (bool | Unset):
        last_updated_at (datetime.datetime | Unset):
        last_updated_by (int | None | str | Unset):
    """

    id: int | str | Unset = UNSET
    organization_id: int | str | Unset = UNSET
    project_id: int | None | str | Unset = UNSET
    server_url: str | Unset = UNSET
    model_provider: str | Unset = UNSET
    model_name: str | Unset = UNSET
    model_type: str | Unset = UNSET
    requires_token: bool | Unset = UNSET
    default: bool | Unset = UNSET
    is_archived: bool | Unset = UNSET
    last_updated_at: datetime.datetime | Unset = UNSET
    last_updated_by: int | None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id: int | str | Unset
        if isinstance(self.id, Unset):
            id = UNSET
        else:
            id = self.id

        organization_id: int | str | Unset
        if isinstance(self.organization_id, Unset):
            organization_id = UNSET
        else:
            organization_id = self.organization_id

        project_id: int | None | str | Unset
        if isinstance(self.project_id, Unset):
            project_id = UNSET
        else:
            project_id = self.project_id

        server_url = self.server_url

        model_provider = self.model_provider

        model_name = self.model_name

        model_type = self.model_type

        requires_token = self.requires_token

        default = self.default

        is_archived = self.is_archived

        last_updated_at: str | Unset = UNSET
        if not isinstance(self.last_updated_at, Unset):
            last_updated_at = self.last_updated_at.isoformat()

        last_updated_by: int | None | str | Unset
        if isinstance(self.last_updated_by, Unset):
            last_updated_by = UNSET
        else:
            last_updated_by = self.last_updated_by

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if organization_id is not UNSET:
            field_dict["organizationId"] = organization_id
        if project_id is not UNSET:
            field_dict["projectId"] = project_id
        if server_url is not UNSET:
            field_dict["serverUrl"] = server_url
        if model_provider is not UNSET:
            field_dict["modelProvider"] = model_provider
        if model_name is not UNSET:
            field_dict["modelName"] = model_name
        if model_type is not UNSET:
            field_dict["modelType"] = model_type
        if requires_token is not UNSET:
            field_dict["requiresToken"] = requires_token
        if default is not UNSET:
            field_dict["default"] = default
        if is_archived is not UNSET:
            field_dict["isArchived"] = is_archived
        if last_updated_at is not UNSET:
            field_dict["lastUpdatedAt"] = last_updated_at
        if last_updated_by is not UNSET:
            field_dict["lastUpdatedBy"] = last_updated_by

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_id(data: object) -> int | str | Unset:
            if isinstance(data, Unset):
                return data
            return cast(int | str | Unset, data)

        id = _parse_id(d.pop("id", UNSET))

        def _parse_organization_id(data: object) -> int | str | Unset:
            if isinstance(data, Unset):
                return data
            return cast(int | str | Unset, data)

        organization_id = _parse_organization_id(d.pop("organizationId", UNSET))

        def _parse_project_id(data: object) -> int | None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | str | Unset, data)

        project_id = _parse_project_id(d.pop("projectId", UNSET))

        server_url = d.pop("serverUrl", UNSET)

        model_provider = d.pop("modelProvider", UNSET)

        model_name = d.pop("modelName", UNSET)

        model_type = d.pop("modelType", UNSET)

        requires_token = d.pop("requiresToken", UNSET)

        default = d.pop("default", UNSET)

        is_archived = d.pop("isArchived", UNSET)

        _last_updated_at = d.pop("lastUpdatedAt", UNSET)
        last_updated_at: datetime.datetime | Unset
        if isinstance(_last_updated_at, Unset):
            last_updated_at = UNSET
        else:
            last_updated_at = isoparse(_last_updated_at)

        def _parse_last_updated_by(data: object) -> int | None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | str | Unset, data)

        last_updated_by = _parse_last_updated_by(d.pop("lastUpdatedBy", UNSET))

        ai_model_config_response_dto = cls(
            id=id,
            organization_id=organization_id,
            project_id=project_id,
            server_url=server_url,
            model_provider=model_provider,
            model_name=model_name,
            model_type=model_type,
            requires_token=requires_token,
            default=default,
            is_archived=is_archived,
            last_updated_at=last_updated_at,
            last_updated_by=last_updated_by,
        )

        ai_model_config_response_dto.additional_properties = d
        return ai_model_config_response_dto

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
