# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED.

from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.object_storage_config_dto import ObjectStorageConfigDto


T = TypeVar("T", bound="CreateObjectStorageRequestDto")


@_attrs_define
class CreateObjectStorageRequestDto:
    """
    Attributes:
        name (str):
        config (ObjectStorageConfigDto):
        default (bool | Unset):  Default: False.
        files_deletable (bool | Unset):  Default: True.
    """

    name: str
    config: ObjectStorageConfigDto
    default: bool | Unset = False
    files_deletable: bool | Unset = True
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        config = self.config.to_dict()

        default = self.default

        files_deletable = self.files_deletable

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "name": name,
                "config": config,
            }
        )
        if default is not UNSET:
            field_dict["default"] = default
        if files_deletable is not UNSET:
            field_dict["filesDeletable"] = files_deletable

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.object_storage_config_dto import ObjectStorageConfigDto

        d = dict(src_dict)
        name = d.pop("name")

        config = ObjectStorageConfigDto.from_dict(d.pop("config"))

        default = d.pop("default", UNSET)

        files_deletable = d.pop("filesDeletable", UNSET)

        create_object_storage_request_dto = cls(
            name=name,
            config=config,
            default=default,
            files_deletable=files_deletable,
        )

        create_object_storage_request_dto.additional_properties = d
        return create_object_storage_request_dto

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
