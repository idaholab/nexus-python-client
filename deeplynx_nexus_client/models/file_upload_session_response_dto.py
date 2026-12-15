# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED.

from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="FileUploadSessionResponseDto")


@_attrs_define
class FileUploadSessionResponseDto:
    """
    Attributes:
        upload_id (str | Unset):
        chunk_size (int | str | Unset):
        total_chunks (int | str | Unset):
    """

    upload_id: str | Unset = UNSET
    chunk_size: int | str | Unset = UNSET
    total_chunks: int | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        upload_id = self.upload_id

        chunk_size: int | str | Unset
        if isinstance(self.chunk_size, Unset):
            chunk_size = UNSET
        else:
            chunk_size = self.chunk_size

        total_chunks: int | str | Unset
        if isinstance(self.total_chunks, Unset):
            total_chunks = UNSET
        else:
            total_chunks = self.total_chunks

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if upload_id is not UNSET:
            field_dict["uploadId"] = upload_id
        if chunk_size is not UNSET:
            field_dict["chunkSize"] = chunk_size
        if total_chunks is not UNSET:
            field_dict["totalChunks"] = total_chunks

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        upload_id = d.pop("uploadId", UNSET)

        def _parse_chunk_size(data: object) -> int | str | Unset:
            if isinstance(data, Unset):
                return data
            return cast(int | str | Unset, data)

        chunk_size = _parse_chunk_size(d.pop("chunkSize", UNSET))

        def _parse_total_chunks(data: object) -> int | str | Unset:
            if isinstance(data, Unset):
                return data
            return cast(int | str | Unset, data)

        total_chunks = _parse_total_chunks(d.pop("totalChunks", UNSET))

        file_upload_session_response_dto = cls(
            upload_id=upload_id,
            chunk_size=chunk_size,
            total_chunks=total_chunks,
        )

        file_upload_session_response_dto.additional_properties = d
        return file_upload_session_response_dto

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
