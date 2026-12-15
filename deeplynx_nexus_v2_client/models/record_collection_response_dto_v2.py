# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED.

from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.record_collection_label_dto import RecordCollectionLabelDto
    from ..models.record_collection_tag_dto import RecordCollectionTagDto


T = TypeVar("T", bound="RecordCollectionResponseDtoV2")


@_attrs_define
class RecordCollectionResponseDtoV2:
    """
    Attributes:
        id (int | str | Unset):
        name (str | Unset):
        description (str | Unset):
        properties (None | str | Unset):
        project_id (int | str | Unset):
        organization_id (int | str | Unset):
        last_updated_at (datetime.datetime | Unset):
        last_updated_by (int | None | str | Unset):
        is_archived (bool | Unset):
        record_count (int | str | Unset):
        tags (list[RecordCollectionTagDto] | Unset):
        sensitivity_labels (list[RecordCollectionLabelDto] | Unset):
    """

    id: int | str | Unset = UNSET
    name: str | Unset = UNSET
    description: str | Unset = UNSET
    properties: None | str | Unset = UNSET
    project_id: int | str | Unset = UNSET
    organization_id: int | str | Unset = UNSET
    last_updated_at: datetime.datetime | Unset = UNSET
    last_updated_by: int | None | str | Unset = UNSET
    is_archived: bool | Unset = UNSET
    record_count: int | str | Unset = UNSET
    tags: list[RecordCollectionTagDto] | Unset = UNSET
    sensitivity_labels: list[RecordCollectionLabelDto] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id: int | str | Unset
        if isinstance(self.id, Unset):
            id = UNSET
        else:
            id = self.id

        name = self.name

        description = self.description

        properties: None | str | Unset
        if isinstance(self.properties, Unset):
            properties = UNSET
        else:
            properties = self.properties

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

        last_updated_at: str | Unset = UNSET
        if not isinstance(self.last_updated_at, Unset):
            last_updated_at = self.last_updated_at.isoformat()

        last_updated_by: int | None | str | Unset
        if isinstance(self.last_updated_by, Unset):
            last_updated_by = UNSET
        else:
            last_updated_by = self.last_updated_by

        is_archived = self.is_archived

        record_count: int | str | Unset
        if isinstance(self.record_count, Unset):
            record_count = UNSET
        else:
            record_count = self.record_count

        tags: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.tags, Unset):
            tags = []
            for tags_item_data in self.tags:
                tags_item = tags_item_data.to_dict()
                tags.append(tags_item)

        sensitivity_labels: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.sensitivity_labels, Unset):
            sensitivity_labels = []
            for sensitivity_labels_item_data in self.sensitivity_labels:
                sensitivity_labels_item = sensitivity_labels_item_data.to_dict()
                sensitivity_labels.append(sensitivity_labels_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if name is not UNSET:
            field_dict["name"] = name
        if description is not UNSET:
            field_dict["description"] = description
        if properties is not UNSET:
            field_dict["properties"] = properties
        if project_id is not UNSET:
            field_dict["projectId"] = project_id
        if organization_id is not UNSET:
            field_dict["organizationId"] = organization_id
        if last_updated_at is not UNSET:
            field_dict["lastUpdatedAt"] = last_updated_at
        if last_updated_by is not UNSET:
            field_dict["lastUpdatedBy"] = last_updated_by
        if is_archived is not UNSET:
            field_dict["isArchived"] = is_archived
        if record_count is not UNSET:
            field_dict["recordCount"] = record_count
        if tags is not UNSET:
            field_dict["tags"] = tags
        if sensitivity_labels is not UNSET:
            field_dict["sensitivityLabels"] = sensitivity_labels

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.record_collection_label_dto import RecordCollectionLabelDto
        from ..models.record_collection_tag_dto import RecordCollectionTagDto

        d = dict(src_dict)

        def _parse_id(data: object) -> int | str | Unset:
            if isinstance(data, Unset):
                return data
            return cast(int | str | Unset, data)

        id = _parse_id(d.pop("id", UNSET))

        name = d.pop("name", UNSET)

        description = d.pop("description", UNSET)

        def _parse_properties(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        properties = _parse_properties(d.pop("properties", UNSET))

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

        def _parse_record_count(data: object) -> int | str | Unset:
            if isinstance(data, Unset):
                return data
            return cast(int | str | Unset, data)

        record_count = _parse_record_count(d.pop("recordCount", UNSET))

        _tags = d.pop("tags", UNSET)
        tags: list[RecordCollectionTagDto] | Unset = UNSET
        if _tags is not UNSET:
            tags = []
            for tags_item_data in _tags:
                tags_item = RecordCollectionTagDto.from_dict(tags_item_data)

                tags.append(tags_item)

        _sensitivity_labels = d.pop("sensitivityLabels", UNSET)
        sensitivity_labels: list[RecordCollectionLabelDto] | Unset = UNSET
        if _sensitivity_labels is not UNSET:
            sensitivity_labels = []
            for sensitivity_labels_item_data in _sensitivity_labels:
                sensitivity_labels_item = RecordCollectionLabelDto.from_dict(sensitivity_labels_item_data)

                sensitivity_labels.append(sensitivity_labels_item)

        record_collection_response_dto_v2 = cls(
            id=id,
            name=name,
            description=description,
            properties=properties,
            project_id=project_id,
            organization_id=organization_id,
            last_updated_at=last_updated_at,
            last_updated_by=last_updated_by,
            is_archived=is_archived,
            record_count=record_count,
            tags=tags,
            sensitivity_labels=sensitivity_labels,
        )

        record_collection_response_dto_v2.additional_properties = d
        return record_collection_response_dto_v2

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
