# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED.

from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="SensitivityLabelPermissionFlagDto")


@_attrs_define
class SensitivityLabelPermissionFlagDto:
    """
    Attributes:
        permission_id (int | str | Unset):
        permission_name (str | Unset):
        has_permission (bool | Unset):
    """

    permission_id: int | str | Unset = UNSET
    permission_name: str | Unset = UNSET
    has_permission: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        permission_id: int | str | Unset
        if isinstance(self.permission_id, Unset):
            permission_id = UNSET
        else:
            permission_id = self.permission_id

        permission_name = self.permission_name

        has_permission = self.has_permission

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if permission_id is not UNSET:
            field_dict["permissionId"] = permission_id
        if permission_name is not UNSET:
            field_dict["permissionName"] = permission_name
        if has_permission is not UNSET:
            field_dict["hasPermission"] = has_permission

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_permission_id(data: object) -> int | str | Unset:
            if isinstance(data, Unset):
                return data
            return cast(int | str | Unset, data)

        permission_id = _parse_permission_id(d.pop("permissionId", UNSET))

        permission_name = d.pop("permissionName", UNSET)

        has_permission = d.pop("hasPermission", UNSET)

        sensitivity_label_permission_flag_dto = cls(
            permission_id=permission_id,
            permission_name=permission_name,
            has_permission=has_permission,
        )

        sensitivity_label_permission_flag_dto.additional_properties = d
        return sensitivity_label_permission_flag_dto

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
