# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED.

from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.create_record_file_upload_request_dto import CreateRecordFileUploadRequestDto


T = TypeVar("T", bound="FileUploadCompleteRequestDto")


@_attrs_define
class FileUploadCompleteRequestDto:
    """
    Attributes:
        upload_id (str):
        file_name (str):
        total_chunks (int | str | Unset):
        metadata (CreateRecordFileUploadRequestDto | None | Unset):
    """

    upload_id: str
    file_name: str
    total_chunks: int | str | Unset = UNSET
    metadata: CreateRecordFileUploadRequestDto | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.create_record_file_upload_request_dto import CreateRecordFileUploadRequestDto

        upload_id = self.upload_id

        file_name = self.file_name

        total_chunks: int | str | Unset
        if isinstance(self.total_chunks, Unset):
            total_chunks = UNSET
        else:
            total_chunks = self.total_chunks

        metadata: dict[str, Any] | None | Unset
        if isinstance(self.metadata, Unset):
            metadata = UNSET
        elif isinstance(self.metadata, CreateRecordFileUploadRequestDto):
            metadata = self.metadata.to_dict()
        else:
            metadata = self.metadata

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "uploadId": upload_id,
                "fileName": file_name,
            }
        )
        if total_chunks is not UNSET:
            field_dict["totalChunks"] = total_chunks
        if metadata is not UNSET:
            field_dict["metadata"] = metadata

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.create_record_file_upload_request_dto import CreateRecordFileUploadRequestDto

        d = dict(src_dict)
        upload_id = d.pop("uploadId")

        file_name = d.pop("fileName")

        def _parse_total_chunks(data: object) -> int | str | Unset:
            if isinstance(data, Unset):
                return data
            return cast(int | str | Unset, data)

        total_chunks = _parse_total_chunks(d.pop("totalChunks", UNSET))

        def _parse_metadata(data: object) -> CreateRecordFileUploadRequestDto | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                metadata_type_1 = CreateRecordFileUploadRequestDto.from_dict(data)

                return metadata_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CreateRecordFileUploadRequestDto | None | Unset, data)

        metadata = _parse_metadata(d.pop("metadata", UNSET))

        file_upload_complete_request_dto = cls(
            upload_id=upload_id,
            file_name=file_name,
            total_chunks=total_chunks,
            metadata=metadata,
        )

        file_upload_complete_request_dto.additional_properties = d
        return file_upload_complete_request_dto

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
