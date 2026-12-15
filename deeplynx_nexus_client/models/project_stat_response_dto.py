# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED.

from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ProjectStatResponseDto")


@_attrs_define
class ProjectStatResponseDto:
    """
    Attributes:
        classes (int | str | Unset):
        records (int | str | Unset):
        datasources (int | str | Unset):
    """

    classes: int | str | Unset = UNSET
    records: int | str | Unset = UNSET
    datasources: int | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        classes: int | str | Unset
        if isinstance(self.classes, Unset):
            classes = UNSET
        else:
            classes = self.classes

        records: int | str | Unset
        if isinstance(self.records, Unset):
            records = UNSET
        else:
            records = self.records

        datasources: int | str | Unset
        if isinstance(self.datasources, Unset):
            datasources = UNSET
        else:
            datasources = self.datasources

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if classes is not UNSET:
            field_dict["classes"] = classes
        if records is not UNSET:
            field_dict["records"] = records
        if datasources is not UNSET:
            field_dict["datasources"] = datasources

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_classes(data: object) -> int | str | Unset:
            if isinstance(data, Unset):
                return data
            return cast(int | str | Unset, data)

        classes = _parse_classes(d.pop("classes", UNSET))

        def _parse_records(data: object) -> int | str | Unset:
            if isinstance(data, Unset):
                return data
            return cast(int | str | Unset, data)

        records = _parse_records(d.pop("records", UNSET))

        def _parse_datasources(data: object) -> int | str | Unset:
            if isinstance(data, Unset):
                return data
            return cast(int | str | Unset, data)

        datasources = _parse_datasources(d.pop("datasources", UNSET))

        project_stat_response_dto = cls(
            classes=classes,
            records=records,
            datasources=datasources,
        )

        project_stat_response_dto.additional_properties = d
        return project_stat_response_dto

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
