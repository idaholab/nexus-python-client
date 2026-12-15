# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED.

from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="CreateSensitivityLabelRequestDto")


@_attrs_define
class CreateSensitivityLabelRequestDto:
    """
    Attributes:
        name (str):
        description (None | str | Unset):
        permission_actions (list[str] | None | Unset):
    """

    name: str
    description: None | str | Unset = UNSET
    permission_actions: list[str] | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        permission_actions: list[str] | None | Unset
        if isinstance(self.permission_actions, Unset):
            permission_actions = UNSET
        elif isinstance(self.permission_actions, list):
            permission_actions = self.permission_actions

        else:
            permission_actions = self.permission_actions

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "name": name,
            }
        )
        if description is not UNSET:
            field_dict["description"] = description
        if permission_actions is not UNSET:
            field_dict["permissionActions"] = permission_actions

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

        def _parse_permission_actions(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                permission_actions_type_1 = cast(list[str], data)

                return permission_actions_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        permission_actions = _parse_permission_actions(d.pop("permissionActions", UNSET))

        create_sensitivity_label_request_dto = cls(
            name=name,
            description=description,
            permission_actions=permission_actions,
        )

        create_sensitivity_label_request_dto.additional_properties = d
        return create_sensitivity_label_request_dto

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
