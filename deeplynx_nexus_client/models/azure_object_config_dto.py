# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED.

from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="AzureObjectConfigDto")


@_attrs_define
class AzureObjectConfigDto:
    """
    Attributes:
        azure_connection_string (str | Unset):
        azure_container_name (None | str | Unset):
        azure_file_path (None | str | Unset):
        existing_container (bool | Unset):
    """

    azure_connection_string: str | Unset = UNSET
    azure_container_name: None | str | Unset = UNSET
    azure_file_path: None | str | Unset = UNSET
    existing_container: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        azure_connection_string = self.azure_connection_string

        azure_container_name: None | str | Unset
        if isinstance(self.azure_container_name, Unset):
            azure_container_name = UNSET
        else:
            azure_container_name = self.azure_container_name

        azure_file_path: None | str | Unset
        if isinstance(self.azure_file_path, Unset):
            azure_file_path = UNSET
        else:
            azure_file_path = self.azure_file_path

        existing_container = self.existing_container

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if azure_connection_string is not UNSET:
            field_dict["azureConnectionString"] = azure_connection_string
        if azure_container_name is not UNSET:
            field_dict["azureContainerName"] = azure_container_name
        if azure_file_path is not UNSET:
            field_dict["azureFilePath"] = azure_file_path
        if existing_container is not UNSET:
            field_dict["existingContainer"] = existing_container

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        azure_connection_string = d.pop("azureConnectionString", UNSET)

        def _parse_azure_container_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        azure_container_name = _parse_azure_container_name(d.pop("azureContainerName", UNSET))

        def _parse_azure_file_path(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        azure_file_path = _parse_azure_file_path(d.pop("azureFilePath", UNSET))

        existing_container = d.pop("existingContainer", UNSET)

        azure_object_config_dto = cls(
            azure_connection_string=azure_connection_string,
            azure_container_name=azure_container_name,
            azure_file_path=azure_file_path,
            existing_container=existing_container,
        )

        azure_object_config_dto.additional_properties = d
        return azure_object_config_dto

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
