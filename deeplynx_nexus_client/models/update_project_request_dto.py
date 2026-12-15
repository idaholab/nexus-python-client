# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED.

from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="UpdateProjectRequestDto")


@_attrs_define
class UpdateProjectRequestDto:
    """
    Attributes:
        name (None | str | Unset):
        description (None | str | Unset):
        abbreviation (None | str | Unset):
        banner (None | str | Unset):
        require_sensitivity_label (bool | None | Unset):
        file_path (None | str | Unset):
        default_object_storage_id (int | None | str | Unset):
    """

    name: None | str | Unset = UNSET
    description: None | str | Unset = UNSET
    abbreviation: None | str | Unset = UNSET
    banner: None | str | Unset = UNSET
    require_sensitivity_label: bool | None | Unset = UNSET
    file_path: None | str | Unset = UNSET
    default_object_storage_id: int | None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        abbreviation: None | str | Unset
        if isinstance(self.abbreviation, Unset):
            abbreviation = UNSET
        else:
            abbreviation = self.abbreviation

        banner: None | str | Unset
        if isinstance(self.banner, Unset):
            banner = UNSET
        else:
            banner = self.banner

        require_sensitivity_label: bool | None | Unset
        if isinstance(self.require_sensitivity_label, Unset):
            require_sensitivity_label = UNSET
        else:
            require_sensitivity_label = self.require_sensitivity_label

        file_path: None | str | Unset
        if isinstance(self.file_path, Unset):
            file_path = UNSET
        else:
            file_path = self.file_path

        default_object_storage_id: int | None | str | Unset
        if isinstance(self.default_object_storage_id, Unset):
            default_object_storage_id = UNSET
        else:
            default_object_storage_id = self.default_object_storage_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if name is not UNSET:
            field_dict["name"] = name
        if description is not UNSET:
            field_dict["description"] = description
        if abbreviation is not UNSET:
            field_dict["abbreviation"] = abbreviation
        if banner is not UNSET:
            field_dict["banner"] = banner
        if require_sensitivity_label is not UNSET:
            field_dict["requireSensitivityLabel"] = require_sensitivity_label
        if file_path is not UNSET:
            field_dict["filePath"] = file_path
        if default_object_storage_id is not UNSET:
            field_dict["defaultObjectStorageId"] = default_object_storage_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))

        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))

        def _parse_abbreviation(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        abbreviation = _parse_abbreviation(d.pop("abbreviation", UNSET))

        def _parse_banner(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        banner = _parse_banner(d.pop("banner", UNSET))

        def _parse_require_sensitivity_label(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        require_sensitivity_label = _parse_require_sensitivity_label(d.pop("requireSensitivityLabel", UNSET))

        def _parse_file_path(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        file_path = _parse_file_path(d.pop("filePath", UNSET))

        def _parse_default_object_storage_id(data: object) -> int | None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | str | Unset, data)

        default_object_storage_id = _parse_default_object_storage_id(d.pop("defaultObjectStorageId", UNSET))

        update_project_request_dto = cls(
            name=name,
            description=description,
            abbreviation=abbreviation,
            banner=banner,
            require_sensitivity_label=require_sensitivity_label,
            file_path=file_path,
            default_object_storage_id=default_object_storage_id,
        )

        update_project_request_dto.additional_properties = d
        return update_project_request_dto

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
