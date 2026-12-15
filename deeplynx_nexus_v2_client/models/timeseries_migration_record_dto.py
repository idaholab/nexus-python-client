# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED.

from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="TimeseriesMigrationRecordDto")


@_attrs_define
class TimeseriesMigrationRecordDto:
    """
    Attributes:
        record_id (int | str | Unset):
        uri (str | Unset):
        organization_id (int | str | Unset):
        project_id (int | str | Unset):
        project_name (str | Unset):
        data_source_id (int | str | Unset):
    """

    record_id: int | str | Unset = UNSET
    uri: str | Unset = UNSET
    organization_id: int | str | Unset = UNSET
    project_id: int | str | Unset = UNSET
    project_name: str | Unset = UNSET
    data_source_id: int | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        record_id: int | str | Unset
        if isinstance(self.record_id, Unset):
            record_id = UNSET
        else:
            record_id = self.record_id

        uri = self.uri

        organization_id: int | str | Unset
        if isinstance(self.organization_id, Unset):
            organization_id = UNSET
        else:
            organization_id = self.organization_id

        project_id: int | str | Unset
        if isinstance(self.project_id, Unset):
            project_id = UNSET
        else:
            project_id = self.project_id

        project_name = self.project_name

        data_source_id: int | str | Unset
        if isinstance(self.data_source_id, Unset):
            data_source_id = UNSET
        else:
            data_source_id = self.data_source_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if record_id is not UNSET:
            field_dict["recordId"] = record_id
        if uri is not UNSET:
            field_dict["uri"] = uri
        if organization_id is not UNSET:
            field_dict["organizationId"] = organization_id
        if project_id is not UNSET:
            field_dict["projectId"] = project_id
        if project_name is not UNSET:
            field_dict["projectName"] = project_name
        if data_source_id is not UNSET:
            field_dict["dataSourceId"] = data_source_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_record_id(data: object) -> int | str | Unset:
            if isinstance(data, Unset):
                return data
            return cast(int | str | Unset, data)

        record_id = _parse_record_id(d.pop("recordId", UNSET))

        uri = d.pop("uri", UNSET)

        def _parse_organization_id(data: object) -> int | str | Unset:
            if isinstance(data, Unset):
                return data
            return cast(int | str | Unset, data)

        organization_id = _parse_organization_id(d.pop("organizationId", UNSET))

        def _parse_project_id(data: object) -> int | str | Unset:
            if isinstance(data, Unset):
                return data
            return cast(int | str | Unset, data)

        project_id = _parse_project_id(d.pop("projectId", UNSET))

        project_name = d.pop("projectName", UNSET)

        def _parse_data_source_id(data: object) -> int | str | Unset:
            if isinstance(data, Unset):
                return data
            return cast(int | str | Unset, data)

        data_source_id = _parse_data_source_id(d.pop("dataSourceId", UNSET))

        timeseries_migration_record_dto = cls(
            record_id=record_id,
            uri=uri,
            organization_id=organization_id,
            project_id=project_id,
            project_name=project_name,
            data_source_id=data_source_id,
        )

        timeseries_migration_record_dto.additional_properties = d
        return timeseries_migration_record_dto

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
