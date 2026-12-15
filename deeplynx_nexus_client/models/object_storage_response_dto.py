# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED.

from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="ObjectStorageResponseDto")


@_attrs_define
class ObjectStorageResponseDto:
    """
    Attributes:
        id (int | str | Unset):
        name (str | Unset):
        type_ (str | Unset):
        files_deletable (bool | Unset):
        project_id (int | None | str | Unset):
        organization_id (int | None | str | Unset):
        default (bool | Unset):
        last_updated_at (datetime.datetime | Unset):
        last_updated_by (int | None | str | Unset):
        is_archived (bool | Unset):
        azure_file_path (None | str | Unset):
        has_associated_records (bool | Unset):
    """

    id: int | str | Unset = UNSET
    name: str | Unset = UNSET
    type_: str | Unset = UNSET
    files_deletable: bool | Unset = UNSET
    project_id: int | None | str | Unset = UNSET
    organization_id: int | None | str | Unset = UNSET
    default: bool | Unset = UNSET
    last_updated_at: datetime.datetime | Unset = UNSET
    last_updated_by: int | None | str | Unset = UNSET
    is_archived: bool | Unset = UNSET
    azure_file_path: None | str | Unset = UNSET
    has_associated_records: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id: int | str | Unset
        if isinstance(self.id, Unset):
            id = UNSET
        else:
            id = self.id

        name = self.name

        type_ = self.type_

        files_deletable = self.files_deletable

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

        default = self.default

        last_updated_at: str | Unset = UNSET
        if not isinstance(self.last_updated_at, Unset):
            last_updated_at = self.last_updated_at.isoformat()

        last_updated_by: int | None | str | Unset
        if isinstance(self.last_updated_by, Unset):
            last_updated_by = UNSET
        else:
            last_updated_by = self.last_updated_by

        is_archived = self.is_archived

        azure_file_path: None | str | Unset
        if isinstance(self.azure_file_path, Unset):
            azure_file_path = UNSET
        else:
            azure_file_path = self.azure_file_path

        has_associated_records = self.has_associated_records

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if name is not UNSET:
            field_dict["name"] = name
        if type_ is not UNSET:
            field_dict["type"] = type_
        if files_deletable is not UNSET:
            field_dict["filesDeletable"] = files_deletable
        if project_id is not UNSET:
            field_dict["projectId"] = project_id
        if organization_id is not UNSET:
            field_dict["organizationId"] = organization_id
        if default is not UNSET:
            field_dict["default"] = default
        if last_updated_at is not UNSET:
            field_dict["lastUpdatedAt"] = last_updated_at
        if last_updated_by is not UNSET:
            field_dict["lastUpdatedBy"] = last_updated_by
        if is_archived is not UNSET:
            field_dict["isArchived"] = is_archived
        if azure_file_path is not UNSET:
            field_dict["azureFilePath"] = azure_file_path
        if has_associated_records is not UNSET:
            field_dict["hasAssociatedRecords"] = has_associated_records

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_id(data: object) -> int | str | Unset:
            if isinstance(data, Unset):
                return data
            return cast(int | str | Unset, data)

        id = _parse_id(d.pop("id", UNSET))

        name = d.pop("name", UNSET)

        type_ = d.pop("type", UNSET)

        files_deletable = d.pop("filesDeletable", UNSET)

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

        default = d.pop("default", UNSET)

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

        def _parse_azure_file_path(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        azure_file_path = _parse_azure_file_path(d.pop("azureFilePath", UNSET))

        has_associated_records = d.pop("hasAssociatedRecords", UNSET)

        object_storage_response_dto = cls(
            id=id,
            name=name,
            type_=type_,
            files_deletable=files_deletable,
            project_id=project_id,
            organization_id=organization_id,
            default=default,
            last_updated_at=last_updated_at,
            last_updated_by=last_updated_by,
            is_archived=is_archived,
            azure_file_path=azure_file_path,
            has_associated_records=has_associated_records,
        )

        object_storage_response_dto.additional_properties = d
        return object_storage_response_dto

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
