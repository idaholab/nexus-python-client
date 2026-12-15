# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED.

from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="HistoricalRecordResponseDto")


@_attrs_define
class HistoricalRecordResponseDto:
    """
    Attributes:
        id (int | None | str | Unset):
        uri (None | str | Unset):
        properties (None | str | Unset):
        original_id (None | str | Unset):
        name (None | str | Unset):
        description (None | str | Unset):
        class_id (int | None | str | Unset):
        class_name (None | str | Unset):
        data_source_id (int | str | Unset):
        data_source_name (str | Unset):
        object_storage_id (int | None | str | Unset):
        object_storage_name (None | str | Unset):
        project_id (int | str | Unset):
        project_name (str | Unset):
        file_type (None | str | Unset):
        file_size (int | None | str | Unset):
        tags (None | str | Unset):
        labels (list[str] | None | Unset):
        last_updated_at (datetime.datetime | Unset):
        last_updated_by (None | str | Unset):
        is_archived (bool | Unset):
    """

    id: int | None | str | Unset = UNSET
    uri: None | str | Unset = UNSET
    properties: None | str | Unset = UNSET
    original_id: None | str | Unset = UNSET
    name: None | str | Unset = UNSET
    description: None | str | Unset = UNSET
    class_id: int | None | str | Unset = UNSET
    class_name: None | str | Unset = UNSET
    data_source_id: int | str | Unset = UNSET
    data_source_name: str | Unset = UNSET
    object_storage_id: int | None | str | Unset = UNSET
    object_storage_name: None | str | Unset = UNSET
    project_id: int | str | Unset = UNSET
    project_name: str | Unset = UNSET
    file_type: None | str | Unset = UNSET
    file_size: int | None | str | Unset = UNSET
    tags: None | str | Unset = UNSET
    labels: list[str] | None | Unset = UNSET
    last_updated_at: datetime.datetime | Unset = UNSET
    last_updated_by: None | str | Unset = UNSET
    is_archived: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id: int | None | str | Unset
        if isinstance(self.id, Unset):
            id = UNSET
        else:
            id = self.id

        uri: None | str | Unset
        if isinstance(self.uri, Unset):
            uri = UNSET
        else:
            uri = self.uri

        properties: None | str | Unset
        if isinstance(self.properties, Unset):
            properties = UNSET
        else:
            properties = self.properties

        original_id: None | str | Unset
        if isinstance(self.original_id, Unset):
            original_id = UNSET
        else:
            original_id = self.original_id

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        class_id: int | None | str | Unset
        if isinstance(self.class_id, Unset):
            class_id = UNSET
        else:
            class_id = self.class_id

        class_name: None | str | Unset
        if isinstance(self.class_name, Unset):
            class_name = UNSET
        else:
            class_name = self.class_name

        data_source_id: int | str | Unset
        if isinstance(self.data_source_id, Unset):
            data_source_id = UNSET
        else:
            data_source_id = self.data_source_id

        data_source_name = self.data_source_name

        object_storage_id: int | None | str | Unset
        if isinstance(self.object_storage_id, Unset):
            object_storage_id = UNSET
        else:
            object_storage_id = self.object_storage_id

        object_storage_name: None | str | Unset
        if isinstance(self.object_storage_name, Unset):
            object_storage_name = UNSET
        else:
            object_storage_name = self.object_storage_name

        project_id: int | str | Unset
        if isinstance(self.project_id, Unset):
            project_id = UNSET
        else:
            project_id = self.project_id

        project_name = self.project_name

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

        tags: None | str | Unset
        if isinstance(self.tags, Unset):
            tags = UNSET
        else:
            tags = self.tags

        labels: list[str] | None | Unset
        if isinstance(self.labels, Unset):
            labels = UNSET
        elif isinstance(self.labels, list):
            labels = self.labels

        else:
            labels = self.labels

        last_updated_at: str | Unset = UNSET
        if not isinstance(self.last_updated_at, Unset):
            last_updated_at = self.last_updated_at.isoformat()

        last_updated_by: None | str | Unset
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
        if uri is not UNSET:
            field_dict["uri"] = uri
        if properties is not UNSET:
            field_dict["properties"] = properties
        if original_id is not UNSET:
            field_dict["originalId"] = original_id
        if name is not UNSET:
            field_dict["name"] = name
        if description is not UNSET:
            field_dict["description"] = description
        if class_id is not UNSET:
            field_dict["classId"] = class_id
        if class_name is not UNSET:
            field_dict["className"] = class_name
        if data_source_id is not UNSET:
            field_dict["dataSourceId"] = data_source_id
        if data_source_name is not UNSET:
            field_dict["dataSourceName"] = data_source_name
        if object_storage_id is not UNSET:
            field_dict["objectStorageId"] = object_storage_id
        if object_storage_name is not UNSET:
            field_dict["objectStorageName"] = object_storage_name
        if project_id is not UNSET:
            field_dict["projectId"] = project_id
        if project_name is not UNSET:
            field_dict["projectName"] = project_name
        if file_type is not UNSET:
            field_dict["fileType"] = file_type
        if file_size is not UNSET:
            field_dict["fileSize"] = file_size
        if tags is not UNSET:
            field_dict["tags"] = tags
        if labels is not UNSET:
            field_dict["labels"] = labels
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

        def _parse_id(data: object) -> int | None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | str | Unset, data)

        id = _parse_id(d.pop("id", UNSET))

        def _parse_uri(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        uri = _parse_uri(d.pop("uri", UNSET))

        def _parse_properties(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        properties = _parse_properties(d.pop("properties", UNSET))

        def _parse_original_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        original_id = _parse_original_id(d.pop("originalId", UNSET))

        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))

        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))

        def _parse_class_id(data: object) -> int | None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | str | Unset, data)

        class_id = _parse_class_id(d.pop("classId", UNSET))

        def _parse_class_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        class_name = _parse_class_name(d.pop("className", UNSET))

        def _parse_data_source_id(data: object) -> int | str | Unset:
            if isinstance(data, Unset):
                return data
            return cast(int | str | Unset, data)

        data_source_id = _parse_data_source_id(d.pop("dataSourceId", UNSET))

        data_source_name = d.pop("dataSourceName", UNSET)

        def _parse_object_storage_id(data: object) -> int | None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | str | Unset, data)

        object_storage_id = _parse_object_storage_id(d.pop("objectStorageId", UNSET))

        def _parse_object_storage_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        object_storage_name = _parse_object_storage_name(d.pop("objectStorageName", UNSET))

        def _parse_project_id(data: object) -> int | str | Unset:
            if isinstance(data, Unset):
                return data
            return cast(int | str | Unset, data)

        project_id = _parse_project_id(d.pop("projectId", UNSET))

        project_name = d.pop("projectName", UNSET)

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

        def _parse_tags(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        tags = _parse_tags(d.pop("tags", UNSET))

        def _parse_labels(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                labels_type_1 = cast(list[str], data)

                return labels_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        labels = _parse_labels(d.pop("labels", UNSET))

        _last_updated_at = d.pop("lastUpdatedAt", UNSET)
        last_updated_at: datetime.datetime | Unset
        if isinstance(_last_updated_at, Unset):
            last_updated_at = UNSET
        else:
            last_updated_at = isoparse(_last_updated_at)

        def _parse_last_updated_by(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        last_updated_by = _parse_last_updated_by(d.pop("lastUpdatedBy", UNSET))

        is_archived = d.pop("isArchived", UNSET)

        historical_record_response_dto = cls(
            id=id,
            uri=uri,
            properties=properties,
            original_id=original_id,
            name=name,
            description=description,
            class_id=class_id,
            class_name=class_name,
            data_source_id=data_source_id,
            data_source_name=data_source_name,
            object_storage_id=object_storage_id,
            object_storage_name=object_storage_name,
            project_id=project_id,
            project_name=project_name,
            file_type=file_type,
            file_size=file_size,
            tags=tags,
            labels=labels,
            last_updated_at=last_updated_at,
            last_updated_by=last_updated_by,
            is_archived=is_archived,
        )

        historical_record_response_dto.additional_properties = d
        return historical_record_response_dto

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
