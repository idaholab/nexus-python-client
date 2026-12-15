# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED.

from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.azure_object_config_dto import AzureObjectConfigDto


T = TypeVar("T", bound="ObjectStorageConfigDto")


@_attrs_define
class ObjectStorageConfigDto:
    """
    Attributes:
        mount_path (None | str | Unset):
        azure_object_config (AzureObjectConfigDto | None | Unset):
        aws_connection_string (None | str | Unset):
    """

    mount_path: None | str | Unset = UNSET
    azure_object_config: AzureObjectConfigDto | None | Unset = UNSET
    aws_connection_string: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.azure_object_config_dto import AzureObjectConfigDto

        mount_path: None | str | Unset
        if isinstance(self.mount_path, Unset):
            mount_path = UNSET
        else:
            mount_path = self.mount_path

        azure_object_config: dict[str, Any] | None | Unset
        if isinstance(self.azure_object_config, Unset):
            azure_object_config = UNSET
        elif isinstance(self.azure_object_config, AzureObjectConfigDto):
            azure_object_config = self.azure_object_config.to_dict()
        else:
            azure_object_config = self.azure_object_config

        aws_connection_string: None | str | Unset
        if isinstance(self.aws_connection_string, Unset):
            aws_connection_string = UNSET
        else:
            aws_connection_string = self.aws_connection_string

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if mount_path is not UNSET:
            field_dict["mountPath"] = mount_path
        if azure_object_config is not UNSET:
            field_dict["AzureObjectConfig"] = azure_object_config
        if aws_connection_string is not UNSET:
            field_dict["awsConnectionString"] = aws_connection_string

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.azure_object_config_dto import AzureObjectConfigDto

        d = dict(src_dict)

        def _parse_mount_path(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mount_path = _parse_mount_path(d.pop("mountPath", UNSET))

        def _parse_azure_object_config(data: object) -> AzureObjectConfigDto | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                azure_object_config_type_1 = AzureObjectConfigDto.from_dict(data)

                return azure_object_config_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(AzureObjectConfigDto | None | Unset, data)

        azure_object_config = _parse_azure_object_config(d.pop("AzureObjectConfig", UNSET))

        def _parse_aws_connection_string(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        aws_connection_string = _parse_aws_connection_string(d.pop("awsConnectionString", UNSET))

        object_storage_config_dto = cls(
            mount_path=mount_path,
            azure_object_config=azure_object_config,
            aws_connection_string=aws_connection_string,
        )

        object_storage_config_dto.additional_properties = d
        return object_storage_config_dto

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
