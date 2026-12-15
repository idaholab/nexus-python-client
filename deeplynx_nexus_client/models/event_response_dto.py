# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED.

from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="EventResponseDto")


@_attrs_define
class EventResponseDto:
    """
    Attributes:
        id (int | str | Unset):
        operation (str | Unset):
        entity_type (str | Unset):
        entity_id (int | None | str | Unset):
        project_id (int | None | str | Unset):
        organization_id (int | None | str | Unset):
        organization_name (str | Unset):
        data_source_id (int | None | str | Unset):
        properties (str | Unset):
        project_name (None | str | Unset):
        entity_name (None | str | Unset):
        data_source_name (None | str | Unset):
        last_updated_at (datetime.datetime | Unset):
        last_updated_by (int | None | str | Unset):
        last_updated_by_user_name (None | str | Unset):
    """

    id: int | str | Unset = UNSET
    operation: str | Unset = UNSET
    entity_type: str | Unset = UNSET
    entity_id: int | None | str | Unset = UNSET
    project_id: int | None | str | Unset = UNSET
    organization_id: int | None | str | Unset = UNSET
    organization_name: str | Unset = UNSET
    data_source_id: int | None | str | Unset = UNSET
    properties: str | Unset = UNSET
    project_name: None | str | Unset = UNSET
    entity_name: None | str | Unset = UNSET
    data_source_name: None | str | Unset = UNSET
    last_updated_at: datetime.datetime | Unset = UNSET
    last_updated_by: int | None | str | Unset = UNSET
    last_updated_by_user_name: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id: int | str | Unset
        if isinstance(self.id, Unset):
            id = UNSET
        else:
            id = self.id

        operation = self.operation

        entity_type = self.entity_type

        entity_id: int | None | str | Unset
        if isinstance(self.entity_id, Unset):
            entity_id = UNSET
        else:
            entity_id = self.entity_id

        project_id: int | None | str | Unset
        if isinstance(self.project_id, Unset):
            project_id = UNSET
        else:
            project_id = self.project_id

        organization_id: int | None | str | Unset
        if isinstance(self.organization_id, Unset):
            organization_id = UNSET
        else:
            organization_id = self.organization_id

        organization_name = self.organization_name

        data_source_id: int | None | str | Unset
        if isinstance(self.data_source_id, Unset):
            data_source_id = UNSET
        else:
            data_source_id = self.data_source_id

        properties = self.properties

        project_name: None | str | Unset
        if isinstance(self.project_name, Unset):
            project_name = UNSET
        else:
            project_name = self.project_name

        entity_name: None | str | Unset
        if isinstance(self.entity_name, Unset):
            entity_name = UNSET
        else:
            entity_name = self.entity_name

        data_source_name: None | str | Unset
        if isinstance(self.data_source_name, Unset):
            data_source_name = UNSET
        else:
            data_source_name = self.data_source_name

        last_updated_at: str | Unset = UNSET
        if not isinstance(self.last_updated_at, Unset):
            last_updated_at = self.last_updated_at.isoformat()

        last_updated_by: int | None | str | Unset
        if isinstance(self.last_updated_by, Unset):
            last_updated_by = UNSET
        else:
            last_updated_by = self.last_updated_by

        last_updated_by_user_name: None | str | Unset
        if isinstance(self.last_updated_by_user_name, Unset):
            last_updated_by_user_name = UNSET
        else:
            last_updated_by_user_name = self.last_updated_by_user_name

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if operation is not UNSET:
            field_dict["operation"] = operation
        if entity_type is not UNSET:
            field_dict["entityType"] = entity_type
        if entity_id is not UNSET:
            field_dict["entityId"] = entity_id
        if project_id is not UNSET:
            field_dict["projectId"] = project_id
        if organization_id is not UNSET:
            field_dict["organizationId"] = organization_id
        if organization_name is not UNSET:
            field_dict["organizationName"] = organization_name
        if data_source_id is not UNSET:
            field_dict["dataSourceId"] = data_source_id
        if properties is not UNSET:
            field_dict["properties"] = properties
        if project_name is not UNSET:
            field_dict["projectName"] = project_name
        if entity_name is not UNSET:
            field_dict["entityName"] = entity_name
        if data_source_name is not UNSET:
            field_dict["dataSourceName"] = data_source_name
        if last_updated_at is not UNSET:
            field_dict["lastUpdatedAt"] = last_updated_at
        if last_updated_by is not UNSET:
            field_dict["lastUpdatedBy"] = last_updated_by
        if last_updated_by_user_name is not UNSET:
            field_dict["lastUpdatedByUserName"] = last_updated_by_user_name

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_id(data: object) -> int | str | Unset:
            if isinstance(data, Unset):
                return data
            return cast(int | str | Unset, data)

        id = _parse_id(d.pop("id", UNSET))

        operation = d.pop("operation", UNSET)

        entity_type = d.pop("entityType", UNSET)

        def _parse_entity_id(data: object) -> int | None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | str | Unset, data)

        entity_id = _parse_entity_id(d.pop("entityId", UNSET))

        def _parse_project_id(data: object) -> int | None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | str | Unset, data)

        project_id = _parse_project_id(d.pop("projectId", UNSET))

        def _parse_organization_id(data: object) -> int | None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | str | Unset, data)

        organization_id = _parse_organization_id(d.pop("organizationId", UNSET))

        organization_name = d.pop("organizationName", UNSET)

        def _parse_data_source_id(data: object) -> int | None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | str | Unset, data)

        data_source_id = _parse_data_source_id(d.pop("dataSourceId", UNSET))

        properties = d.pop("properties", UNSET)

        def _parse_project_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        project_name = _parse_project_name(d.pop("projectName", UNSET))

        def _parse_entity_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        entity_name = _parse_entity_name(d.pop("entityName", UNSET))

        def _parse_data_source_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        data_source_name = _parse_data_source_name(d.pop("dataSourceName", UNSET))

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

        def _parse_last_updated_by_user_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        last_updated_by_user_name = _parse_last_updated_by_user_name(d.pop("lastUpdatedByUserName", UNSET))

        event_response_dto = cls(
            id=id,
            operation=operation,
            entity_type=entity_type,
            entity_id=entity_id,
            project_id=project_id,
            organization_id=organization_id,
            organization_name=organization_name,
            data_source_id=data_source_id,
            properties=properties,
            project_name=project_name,
            entity_name=entity_name,
            data_source_name=data_source_name,
            last_updated_at=last_updated_at,
            last_updated_by=last_updated_by,
            last_updated_by_user_name=last_updated_by_user_name,
        )

        event_response_dto.additional_properties = d
        return event_response_dto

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
