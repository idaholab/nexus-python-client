# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED.

from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.file_info_dto import FileInfoDto


T = TypeVar("T", bound="InsightUploadApiRequestDto")


@_attrs_define
class InsightUploadApiRequestDto:
    """
    Attributes:
        file_info (list[FileInfoDto] | Unset):
    """

    file_info: list[FileInfoDto] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        file_info: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.file_info, Unset):
            file_info = []
            for file_info_item_data in self.file_info:
                file_info_item = file_info_item_data.to_dict()
                file_info.append(file_info_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if file_info is not UNSET:
            field_dict["fileInfo"] = file_info

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.file_info_dto import FileInfoDto

        d = dict(src_dict)
        _file_info = d.pop("fileInfo", UNSET)
        file_info: list[FileInfoDto] | Unset = UNSET
        if _file_info is not UNSET:
            file_info = []
            for file_info_item_data in _file_info:
                file_info_item = FileInfoDto.from_dict(file_info_item_data)

                file_info.append(file_info_item)

        insight_upload_api_request_dto = cls(
            file_info=file_info,
        )

        insight_upload_api_request_dto.additional_properties = d
        return insight_upload_api_request_dto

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
