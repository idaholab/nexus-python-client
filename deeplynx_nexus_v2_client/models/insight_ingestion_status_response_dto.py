# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED.

from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="InsightIngestionStatusResponseDto")


@_attrs_define
class InsightIngestionStatusResponseDto:
    """
    Attributes:
        file_id (int | str | Unset):
        indexed (bool | Unset):
        chunk_count (int | str | Unset):
        page_count (int | str | Unset):
    """

    file_id: int | str | Unset = UNSET
    indexed: bool | Unset = UNSET
    chunk_count: int | str | Unset = UNSET
    page_count: int | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        file_id: int | str | Unset
        if isinstance(self.file_id, Unset):
            file_id = UNSET
        else:
            file_id = self.file_id

        indexed = self.indexed

        chunk_count: int | str | Unset
        if isinstance(self.chunk_count, Unset):
            chunk_count = UNSET
        else:
            chunk_count = self.chunk_count

        page_count: int | str | Unset
        if isinstance(self.page_count, Unset):
            page_count = UNSET
        else:
            page_count = self.page_count

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if file_id is not UNSET:
            field_dict["file_id"] = file_id
        if indexed is not UNSET:
            field_dict["indexed"] = indexed
        if chunk_count is not UNSET:
            field_dict["chunk_count"] = chunk_count
        if page_count is not UNSET:
            field_dict["page_count"] = page_count

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_file_id(data: object) -> int | str | Unset:
            if isinstance(data, Unset):
                return data
            return cast(int | str | Unset, data)

        file_id = _parse_file_id(d.pop("file_id", UNSET))

        indexed = d.pop("indexed", UNSET)

        def _parse_chunk_count(data: object) -> int | str | Unset:
            if isinstance(data, Unset):
                return data
            return cast(int | str | Unset, data)

        chunk_count = _parse_chunk_count(d.pop("chunk_count", UNSET))

        def _parse_page_count(data: object) -> int | str | Unset:
            if isinstance(data, Unset):
                return data
            return cast(int | str | Unset, data)

        page_count = _parse_page_count(d.pop("page_count", UNSET))

        insight_ingestion_status_response_dto = cls(
            file_id=file_id,
            indexed=indexed,
            chunk_count=chunk_count,
            page_count=page_count,
        )

        insight_ingestion_status_response_dto.additional_properties = d
        return insight_ingestion_status_response_dto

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
