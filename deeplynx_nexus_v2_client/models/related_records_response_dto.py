# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED.

from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="RelatedRecordsResponseDto")


@_attrs_define
class RelatedRecordsResponseDto:
    """
    Attributes:
        related_record_name (str | Unset):
        related_record_id (int | str | Unset):
        related_record_project_id (int | str | Unset):
        relationship_name (None | str | Unset):
    """

    related_record_name: str | Unset = UNSET
    related_record_id: int | str | Unset = UNSET
    related_record_project_id: int | str | Unset = UNSET
    relationship_name: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        related_record_name = self.related_record_name

        related_record_id: int | str | Unset
        if isinstance(self.related_record_id, Unset):
            related_record_id = UNSET
        else:
            related_record_id = self.related_record_id

        related_record_project_id: int | str | Unset
        if isinstance(self.related_record_project_id, Unset):
            related_record_project_id = UNSET
        else:
            related_record_project_id = self.related_record_project_id

        relationship_name: None | str | Unset
        if isinstance(self.relationship_name, Unset):
            relationship_name = UNSET
        else:
            relationship_name = self.relationship_name

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if related_record_name is not UNSET:
            field_dict["relatedRecordName"] = related_record_name
        if related_record_id is not UNSET:
            field_dict["relatedRecordId"] = related_record_id
        if related_record_project_id is not UNSET:
            field_dict["relatedRecordProjectId"] = related_record_project_id
        if relationship_name is not UNSET:
            field_dict["relationshipName"] = relationship_name

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        related_record_name = d.pop("relatedRecordName", UNSET)

        def _parse_related_record_id(data: object) -> int | str | Unset:
            if isinstance(data, Unset):
                return data
            return cast(int | str | Unset, data)

        related_record_id = _parse_related_record_id(d.pop("relatedRecordId", UNSET))

        def _parse_related_record_project_id(data: object) -> int | str | Unset:
            if isinstance(data, Unset):
                return data
            return cast(int | str | Unset, data)

        related_record_project_id = _parse_related_record_project_id(d.pop("relatedRecordProjectId", UNSET))

        def _parse_relationship_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        relationship_name = _parse_relationship_name(d.pop("relationshipName", UNSET))

        related_records_response_dto = cls(
            related_record_name=related_record_name,
            related_record_id=related_record_id,
            related_record_project_id=related_record_project_id,
            relationship_name=relationship_name,
        )

        related_records_response_dto.additional_properties = d
        return related_records_response_dto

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
