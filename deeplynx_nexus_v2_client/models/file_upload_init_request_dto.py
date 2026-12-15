# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED.

from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.create_record_file_upload_request_dto import CreateRecordFileUploadRequestDto


T = TypeVar("T", bound="FileUploadInitRequestDto")


@_attrs_define
class FileUploadInitRequestDto:
    """
    Attributes:
        file_name (str):
        file_size (int | str | Unset):
        metadata (CreateRecordFileUploadRequestDto | None | Unset):
    """

    file_name: str
    file_size: int | str | Unset = UNSET
    metadata: CreateRecordFileUploadRequestDto | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.create_record_file_upload_request_dto import CreateRecordFileUploadRequestDto

        file_name = self.file_name

        file_size: int | str | Unset
        if isinstance(self.file_size, Unset):
            file_size = UNSET
        else:
            file_size = self.file_size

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
                "fileName": file_name,
            }
        )
        if file_size is not UNSET:
            field_dict["fileSize"] = file_size
        if metadata is not UNSET:
            field_dict["metadata"] = metadata

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.create_record_file_upload_request_dto import CreateRecordFileUploadRequestDto

        d = dict(src_dict)
        file_name = d.pop("fileName")

        def _parse_file_size(data: object) -> int | str | Unset:
            if isinstance(data, Unset):
                return data
            return cast(int | str | Unset, data)

        file_size = _parse_file_size(d.pop("fileSize", UNSET))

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

        file_upload_init_request_dto = cls(
            file_name=file_name,
            file_size=file_size,
            metadata=metadata,
        )

        file_upload_init_request_dto.additional_properties = d
        return file_upload_init_request_dto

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
