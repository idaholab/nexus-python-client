# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED.

from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.organization_theme_type_1 import OrganizationThemeType1
from ..types import UNSET, Unset

T = TypeVar("T", bound="UpdateOrganizationRequestDto")


@_attrs_define
class UpdateOrganizationRequestDto:
    """
    Attributes:
        name (None | str | Unset):
        description (None | str | Unset):
        default_org (bool | None | Unset):
        banner (None | str | Unset):
        require_sensitivity_label (bool | None | Unset):
        theme (None | OrganizationThemeType1 | Unset):
        create_container_per_project (bool | None | Unset):
        disable_file_transfer (bool | None | Unset):
        default_object_storage_id (int | None | str | Unset):
    """

    name: None | str | Unset = UNSET
    description: None | str | Unset = UNSET
    default_org: bool | None | Unset = UNSET
    banner: None | str | Unset = UNSET
    require_sensitivity_label: bool | None | Unset = UNSET
    theme: None | OrganizationThemeType1 | Unset = UNSET
    create_container_per_project: bool | None | Unset = UNSET
    disable_file_transfer: bool | None | Unset = UNSET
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

        default_org: bool | None | Unset
        if isinstance(self.default_org, Unset):
            default_org = UNSET
        else:
            default_org = self.default_org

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

        theme: None | str | Unset
        if isinstance(self.theme, Unset):
            theme = UNSET
        elif isinstance(self.theme, OrganizationThemeType1):
            theme = self.theme.value
        else:
            theme = self.theme

        create_container_per_project: bool | None | Unset
        if isinstance(self.create_container_per_project, Unset):
            create_container_per_project = UNSET
        else:
            create_container_per_project = self.create_container_per_project

        disable_file_transfer: bool | None | Unset
        if isinstance(self.disable_file_transfer, Unset):
            disable_file_transfer = UNSET
        else:
            disable_file_transfer = self.disable_file_transfer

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
        if default_org is not UNSET:
            field_dict["defaultOrg"] = default_org
        if banner is not UNSET:
            field_dict["banner"] = banner
        if require_sensitivity_label is not UNSET:
            field_dict["requireSensitivityLabel"] = require_sensitivity_label
        if theme is not UNSET:
            field_dict["theme"] = theme
        if create_container_per_project is not UNSET:
            field_dict["createContainerPerProject"] = create_container_per_project
        if disable_file_transfer is not UNSET:
            field_dict["disableFileTransfer"] = disable_file_transfer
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

        def _parse_default_org(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        default_org = _parse_default_org(d.pop("defaultOrg", UNSET))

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

        def _parse_theme(data: object) -> None | OrganizationThemeType1 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                componentsschemas_organization_theme_type_1 = OrganizationThemeType1(data)

                return componentsschemas_organization_theme_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | OrganizationThemeType1 | Unset, data)

        theme = _parse_theme(d.pop("theme", UNSET))

        def _parse_create_container_per_project(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        create_container_per_project = _parse_create_container_per_project(d.pop("createContainerPerProject", UNSET))

        def _parse_disable_file_transfer(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        disable_file_transfer = _parse_disable_file_transfer(d.pop("disableFileTransfer", UNSET))

        def _parse_default_object_storage_id(data: object) -> int | None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | str | Unset, data)

        default_object_storage_id = _parse_default_object_storage_id(d.pop("defaultObjectStorageId", UNSET))

        update_organization_request_dto = cls(
            name=name,
            description=description,
            default_org=default_org,
            banner=banner,
            require_sensitivity_label=require_sensitivity_label,
            theme=theme,
            create_container_per_project=create_container_per_project,
            disable_file_transfer=disable_file_transfer,
            default_object_storage_id=default_object_storage_id,
        )

        update_organization_request_dto.additional_properties = d
        return update_organization_request_dto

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
