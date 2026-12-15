# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED.

from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="UpdateObjectStorageRequestDto")


@_attrs_define
class UpdateObjectStorageRequestDto:
    """
    Attributes:
        name (str | Unset):
        default (bool | Unset):
        azure_file_path (None | str | Unset):
        files_deletable (bool | Unset):  Default: True.
    """

    name: str | Unset = UNSET
    default: bool | Unset = UNSET
    azure_file_path: None | str | Unset = UNSET
    files_deletable: bool | Unset = True
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        default = self.default

        azure_file_path: None | str | Unset
        if isinstance(self.azure_file_path, Unset):
            azure_file_path = UNSET
        else:
            azure_file_path = self.azure_file_path

        files_deletable = self.files_deletable

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if name is not UNSET:
            field_dict["name"] = name
        if default is not UNSET:
            field_dict["default"] = default
        if azure_file_path is not UNSET:
            field_dict["azureFilePath"] = azure_file_path
        if files_deletable is not UNSET:
            field_dict["filesDeletable"] = files_deletable

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name", UNSET)

        default = d.pop("default", UNSET)

        def _parse_azure_file_path(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        azure_file_path = _parse_azure_file_path(d.pop("azureFilePath", UNSET))

        files_deletable = d.pop("filesDeletable", UNSET)

        update_object_storage_request_dto = cls(
            name=name,
            default=default,
            azure_file_path=azure_file_path,
            files_deletable=files_deletable,
        )

        update_object_storage_request_dto.additional_properties = d
        return update_object_storage_request_dto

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
