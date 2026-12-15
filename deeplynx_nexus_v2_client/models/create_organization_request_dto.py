# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED.

from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="CreateOrganizationRequestDto")


@_attrs_define
class CreateOrganizationRequestDto:
    """
    Attributes:
        name (str):
        description (None | str | Unset):
        banner (None | str | Unset):
        require_sensitivity_label (bool | None | Unset):
        create_container_per_project (bool | None | Unset):
    """

    name: str
    description: None | str | Unset = UNSET
    banner: None | str | Unset = UNSET
    require_sensitivity_label: bool | None | Unset = UNSET
    create_container_per_project: bool | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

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

        create_container_per_project: bool | None | Unset
        if isinstance(self.create_container_per_project, Unset):
            create_container_per_project = UNSET
        else:
            create_container_per_project = self.create_container_per_project

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "name": name,
            }
        )
        if description is not UNSET:
            field_dict["description"] = description
        if banner is not UNSET:
            field_dict["banner"] = banner
        if require_sensitivity_label is not UNSET:
            field_dict["requireSensitivityLabel"] = require_sensitivity_label
        if create_container_per_project is not UNSET:
            field_dict["createContainerPerProject"] = create_container_per_project

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name")

        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))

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

        def _parse_create_container_per_project(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        create_container_per_project = _parse_create_container_per_project(d.pop("createContainerPerProject", UNSET))

        create_organization_request_dto = cls(
            name=name,
            description=description,
            banner=banner,
            require_sensitivity_label=require_sensitivity_label,
            create_container_per_project=create_container_per_project,
        )

        create_organization_request_dto.additional_properties = d
        return create_organization_request_dto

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
