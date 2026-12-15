# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED.

from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="EdgeResponseDto")


@_attrs_define
class EdgeResponseDto:
    """
    Attributes:
        id (int | str | Unset):
        origin_original_id (None | str | Unset):
        destination_original_id (None | str | Unset):
        origin_id (int | str | Unset):
        destination_id (int | str | Unset):
        relationship_id (int | None | str | Unset):
        data_source_id (int | str | Unset):
        project_id (int | str | Unset):
        organization_id (int | str | Unset):
        properties (None | str | Unset):
        last_updated_at (datetime.datetime | Unset):
        last_updated_by (int | None | str | Unset):
        is_archived (bool | Unset):
    """

    id: int | str | Unset = UNSET
    origin_original_id: None | str | Unset = UNSET
    destination_original_id: None | str | Unset = UNSET
    origin_id: int | str | Unset = UNSET
    destination_id: int | str | Unset = UNSET
    relationship_id: int | None | str | Unset = UNSET
    data_source_id: int | str | Unset = UNSET
    project_id: int | str | Unset = UNSET
    organization_id: int | str | Unset = UNSET
    properties: None | str | Unset = UNSET
    last_updated_at: datetime.datetime | Unset = UNSET
    last_updated_by: int | None | str | Unset = UNSET
    is_archived: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id: int | str | Unset
        if isinstance(self.id, Unset):
            id = UNSET
        else:
            id = self.id

        origin_original_id: None | str | Unset
        if isinstance(self.origin_original_id, Unset):
            origin_original_id = UNSET
        else:
            origin_original_id = self.origin_original_id

        destination_original_id: None | str | Unset
        if isinstance(self.destination_original_id, Unset):
            destination_original_id = UNSET
        else:
            destination_original_id = self.destination_original_id

        origin_id: int | str | Unset
        if isinstance(self.origin_id, Unset):
            origin_id = UNSET
        else:
            origin_id = self.origin_id

        destination_id: int | str | Unset
        if isinstance(self.destination_id, Unset):
            destination_id = UNSET
        else:
            destination_id = self.destination_id

        relationship_id: int | None | str | Unset
        if isinstance(self.relationship_id, Unset):
            relationship_id = UNSET
        else:
            relationship_id = self.relationship_id

        data_source_id: int | str | Unset
        if isinstance(self.data_source_id, Unset):
            data_source_id = UNSET
        else:
            data_source_id = self.data_source_id

        project_id: int | str | Unset
        if isinstance(self.project_id, Unset):
            project_id = UNSET
        else:
            project_id = self.project_id

        organization_id: int | str | Unset
        if isinstance(self.organization_id, Unset):
            organization_id = UNSET
        else:
            organization_id = self.organization_id

        properties: None | str | Unset
        if isinstance(self.properties, Unset):
            properties = UNSET
        else:
            properties = self.properties

        last_updated_at: str | Unset = UNSET
        if not isinstance(self.last_updated_at, Unset):
            last_updated_at = self.last_updated_at.isoformat()

        last_updated_by: int | None | str | Unset
        if isinstance(self.last_updated_by, Unset):
            last_updated_by = UNSET
        else:
            last_updated_by = self.last_updated_by

        is_archived = self.is_archived

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if origin_original_id is not UNSET:
            field_dict["originOriginalId"] = origin_original_id
        if destination_original_id is not UNSET:
            field_dict["destinationOriginalId"] = destination_original_id
        if origin_id is not UNSET:
            field_dict["originId"] = origin_id
        if destination_id is not UNSET:
            field_dict["destinationId"] = destination_id
        if relationship_id is not UNSET:
            field_dict["relationshipId"] = relationship_id
        if data_source_id is not UNSET:
            field_dict["dataSourceId"] = data_source_id
        if project_id is not UNSET:
            field_dict["projectId"] = project_id
        if organization_id is not UNSET:
            field_dict["organizationId"] = organization_id
        if properties is not UNSET:
            field_dict["properties"] = properties
        if last_updated_at is not UNSET:
            field_dict["lastUpdatedAt"] = last_updated_at
        if last_updated_by is not UNSET:
            field_dict["lastUpdatedBy"] = last_updated_by
        if is_archived is not UNSET:
            field_dict["isArchived"] = is_archived

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_id(data: object) -> int | str | Unset:
            if isinstance(data, Unset):
                return data
            return cast(int | str | Unset, data)

        id = _parse_id(d.pop("id", UNSET))

        def _parse_origin_original_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        origin_original_id = _parse_origin_original_id(d.pop("originOriginalId", UNSET))

        def _parse_destination_original_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        destination_original_id = _parse_destination_original_id(d.pop("destinationOriginalId", UNSET))

        def _parse_origin_id(data: object) -> int | str | Unset:
            if isinstance(data, Unset):
                return data
            return cast(int | str | Unset, data)

        origin_id = _parse_origin_id(d.pop("originId", UNSET))

        def _parse_destination_id(data: object) -> int | str | Unset:
            if isinstance(data, Unset):
                return data
            return cast(int | str | Unset, data)

        destination_id = _parse_destination_id(d.pop("destinationId", UNSET))

        def _parse_relationship_id(data: object) -> int | None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | str | Unset, data)

        relationship_id = _parse_relationship_id(d.pop("relationshipId", UNSET))

        def _parse_data_source_id(data: object) -> int | str | Unset:
            if isinstance(data, Unset):
                return data
            return cast(int | str | Unset, data)

        data_source_id = _parse_data_source_id(d.pop("dataSourceId", UNSET))

        def _parse_project_id(data: object) -> int | str | Unset:
            if isinstance(data, Unset):
                return data
            return cast(int | str | Unset, data)

        project_id = _parse_project_id(d.pop("projectId", UNSET))

        def _parse_organization_id(data: object) -> int | str | Unset:
            if isinstance(data, Unset):
                return data
            return cast(int | str | Unset, data)

        organization_id = _parse_organization_id(d.pop("organizationId", UNSET))

        def _parse_properties(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        properties = _parse_properties(d.pop("properties", UNSET))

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

        is_archived = d.pop("isArchived", UNSET)

        edge_response_dto = cls(
            id=id,
            origin_original_id=origin_original_id,
            destination_original_id=destination_original_id,
            origin_id=origin_id,
            destination_id=destination_id,
            relationship_id=relationship_id,
            data_source_id=data_source_id,
            project_id=project_id,
            organization_id=organization_id,
            properties=properties,
            last_updated_at=last_updated_at,
            last_updated_by=last_updated_by,
            is_archived=is_archived,
        )

        edge_response_dto.additional_properties = d
        return edge_response_dto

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
