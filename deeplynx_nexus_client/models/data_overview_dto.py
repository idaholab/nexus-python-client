# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED.

from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="DataOverviewDto")


@_attrs_define
class DataOverviewDto:
    """
    Attributes:
        projects (int | None | str | Unset):
        records (int | None | str | Unset):
        tags (int | None | str | Unset):
        connections (int | None | str | Unset):
    """

    projects: int | None | str | Unset = UNSET
    records: int | None | str | Unset = UNSET
    tags: int | None | str | Unset = UNSET
    connections: int | None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        projects: int | None | str | Unset
        if isinstance(self.projects, Unset):
            projects = UNSET
        else:
            projects = self.projects

        records: int | None | str | Unset
        if isinstance(self.records, Unset):
            records = UNSET
        else:
            records = self.records

        tags: int | None | str | Unset
        if isinstance(self.tags, Unset):
            tags = UNSET
        else:
            tags = self.tags

        connections: int | None | str | Unset
        if isinstance(self.connections, Unset):
            connections = UNSET
        else:
            connections = self.connections

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if projects is not UNSET:
            field_dict["projects"] = projects
        if records is not UNSET:
            field_dict["records"] = records
        if tags is not UNSET:
            field_dict["tags"] = tags
        if connections is not UNSET:
            field_dict["connections"] = connections

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_projects(data: object) -> int | None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | str | Unset, data)

        projects = _parse_projects(d.pop("projects", UNSET))

        def _parse_records(data: object) -> int | None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | str | Unset, data)

        records = _parse_records(d.pop("records", UNSET))

        def _parse_tags(data: object) -> int | None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | str | Unset, data)

        tags = _parse_tags(d.pop("tags", UNSET))

        def _parse_connections(data: object) -> int | None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | str | Unset, data)

        connections = _parse_connections(d.pop("connections", UNSET))

        data_overview_dto = cls(
            projects=projects,
            records=records,
            tags=tags,
            connections=connections,
        )

        data_overview_dto.additional_properties = d
        return data_overview_dto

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
