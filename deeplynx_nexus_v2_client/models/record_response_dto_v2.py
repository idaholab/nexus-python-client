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
    from ..models.record_label_dto import RecordLabelDto
    from ..models.record_tag_dto import RecordTagDto


T = TypeVar("T", bound="RecordResponseDtoV2")


@_attrs_define
class RecordResponseDtoV2:
    """
    Attributes:
        id (int | str | Unset):
        name (str | Unset):
        description (str | Unset):
        uri (None | str | Unset):
        properties (str | Unset):
        object_storage_id (int | None | str | Unset):
        original_id (str | Unset):
        class_id (int | None | str | Unset):
        data_source_id (int | str | Unset):
        project_id (int | str | Unset):
        organization_id (int | str | Unset):
        last_updated_at (datetime.datetime | Unset):
        last_updated_by (int | None | str | Unset):
        is_archived (bool | Unset):
        file_type (None | str | Unset):
        file_size (int | None | str | Unset):
        extraction_id (int | None | str | Unset):
        file_content_hash (None | str | Unset):
        tags (list[RecordTagDto] | Unset):
        sensitivity_labels (list[RecordLabelDto] | Unset):
        embedded (bool | Unset):
    """

    id: int | str | Unset = UNSET
    name: str | Unset = UNSET
    description: str | Unset = UNSET
    uri: None | str | Unset = UNSET
    properties: str | Unset = UNSET
    object_storage_id: int | None | str | Unset = UNSET
    original_id: str | Unset = UNSET
    class_id: int | None | str | Unset = UNSET
    data_source_id: int | str | Unset = UNSET
    project_id: int | str | Unset = UNSET
    organization_id: int | str | Unset = UNSET
    last_updated_at: datetime.datetime | Unset = UNSET
    last_updated_by: int | None | str | Unset = UNSET
    is_archived: bool | Unset = UNSET
    file_type: None | str | Unset = UNSET
    file_size: int | None | str | Unset = UNSET
    extraction_id: int | None | str | Unset = UNSET
    file_content_hash: None | str | Unset = UNSET
    tags: list[RecordTagDto] | Unset = UNSET
    sensitivity_labels: list[RecordLabelDto] | Unset = UNSET
    embedded: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id: int | str | Unset
        if isinstance(self.id, Unset):
            id = UNSET
        else:
            id = self.id

        name = self.name

        description = self.description

        uri: None | str | Unset
        if isinstance(self.uri, Unset):
            uri = UNSET
        else:
            uri = self.uri

        properties = self.properties

        object_storage_id: int | None | str | Unset
        if isinstance(self.object_storage_id, Unset):
            object_storage_id = UNSET
        else:
            object_storage_id = self.object_storage_id

        original_id = self.original_id

        class_id: int | None | str | Unset
        if isinstance(self.class_id, Unset):
            class_id = UNSET
        else:
            class_id = self.class_id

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

        last_updated_at: str | Unset = UNSET
        if not isinstance(self.last_updated_at, Unset):
            last_updated_at = self.last_updated_at.isoformat()

        last_updated_by: int | None | str | Unset
        if isinstance(self.last_updated_by, Unset):
            last_updated_by = UNSET
        else:
            last_updated_by = self.last_updated_by

        is_archived = self.is_archived

        file_type: None | str | Unset
        if isinstance(self.file_type, Unset):
            file_type = UNSET
        else:
            file_type = self.file_type

        file_size: int | None | str | Unset
        if isinstance(self.file_size, Unset):
            file_size = UNSET
        else:
            file_size = self.file_size

        extraction_id: int | None | str | Unset
        if isinstance(self.extraction_id, Unset):
            extraction_id = UNSET
        else:
            extraction_id = self.extraction_id

        file_content_hash: None | str | Unset
        if isinstance(self.file_content_hash, Unset):
            file_content_hash = UNSET
        else:
            file_content_hash = self.file_content_hash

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

        embedded = self.embedded

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if name is not UNSET:
            field_dict["name"] = name
        if description is not UNSET:
            field_dict["description"] = description
        if uri is not UNSET:
            field_dict["uri"] = uri
        if properties is not UNSET:
            field_dict["properties"] = properties
        if object_storage_id is not UNSET:
            field_dict["objectStorageId"] = object_storage_id
        if original_id is not UNSET:
            field_dict["originalId"] = original_id
        if class_id is not UNSET:
            field_dict["classId"] = class_id
        if data_source_id is not UNSET:
            field_dict["dataSourceId"] = data_source_id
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
        if file_type is not UNSET:
            field_dict["fileType"] = file_type
        if file_size is not UNSET:
            field_dict["fileSize"] = file_size
        if extraction_id is not UNSET:
            field_dict["extractionId"] = extraction_id
        if file_content_hash is not UNSET:
            field_dict["fileContentHash"] = file_content_hash
        if tags is not UNSET:
            field_dict["tags"] = tags
        if sensitivity_labels is not UNSET:
            field_dict["sensitivityLabels"] = sensitivity_labels
        if embedded is not UNSET:
            field_dict["embedded"] = embedded

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.record_label_dto import RecordLabelDto
        from ..models.record_tag_dto import RecordTagDto

        d = dict(src_dict)

        def _parse_id(data: object) -> int | str | Unset:
            if isinstance(data, Unset):
                return data
            return cast(int | str | Unset, data)

        id = _parse_id(d.pop("id", UNSET))

        name = d.pop("name", UNSET)

        description = d.pop("description", UNSET)

        def _parse_uri(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        uri = _parse_uri(d.pop("uri", UNSET))

        properties = d.pop("properties", UNSET)

        def _parse_object_storage_id(data: object) -> int | None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | str | Unset, data)

        object_storage_id = _parse_object_storage_id(d.pop("objectStorageId", UNSET))

        original_id = d.pop("originalId", UNSET)

        def _parse_class_id(data: object) -> int | None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | str | Unset, data)

        class_id = _parse_class_id(d.pop("classId", UNSET))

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

        def _parse_file_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        file_type = _parse_file_type(d.pop("fileType", UNSET))

        def _parse_file_size(data: object) -> int | None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | str | Unset, data)

        file_size = _parse_file_size(d.pop("fileSize", UNSET))

        def _parse_extraction_id(data: object) -> int | None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | str | Unset, data)

        extraction_id = _parse_extraction_id(d.pop("extractionId", UNSET))

        def _parse_file_content_hash(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        file_content_hash = _parse_file_content_hash(d.pop("fileContentHash", UNSET))

        _tags = d.pop("tags", UNSET)
        tags: list[RecordTagDto] | Unset = UNSET
        if _tags is not UNSET:
            tags = []
            for tags_item_data in _tags:
                tags_item = RecordTagDto.from_dict(tags_item_data)

                tags.append(tags_item)

        _sensitivity_labels = d.pop("sensitivityLabels", UNSET)
        sensitivity_labels: list[RecordLabelDto] | Unset = UNSET
        if _sensitivity_labels is not UNSET:
            sensitivity_labels = []
            for sensitivity_labels_item_data in _sensitivity_labels:
                sensitivity_labels_item = RecordLabelDto.from_dict(sensitivity_labels_item_data)

                sensitivity_labels.append(sensitivity_labels_item)

        embedded = d.pop("embedded", UNSET)

        record_response_dto_v2 = cls(
            id=id,
            name=name,
            description=description,
            uri=uri,
            properties=properties,
            object_storage_id=object_storage_id,
            original_id=original_id,
            class_id=class_id,
            data_source_id=data_source_id,
            project_id=project_id,
            organization_id=organization_id,
            last_updated_at=last_updated_at,
            last_updated_by=last_updated_by,
            is_archived=is_archived,
            file_type=file_type,
            file_size=file_size,
            extraction_id=extraction_id,
            file_content_hash=file_content_hash,
            tags=tags,
            sensitivity_labels=sensitivity_labels,
            embedded=embedded,
        )

        record_response_dto_v2.additional_properties = d
        return record_response_dto_v2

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
