# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED.

from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.sensitivity_label_permission_flag_dto import SensitivityLabelPermissionFlagDto


T = TypeVar("T", bound="SensitivityLabelGroupPermissionFlagsDto")


@_attrs_define
class SensitivityLabelGroupPermissionFlagsDto:
    """
    Attributes:
        group_id (int | str | Unset):
        group_name (str | Unset):
        permissions (list[SensitivityLabelPermissionFlagDto] | Unset):
    """

    group_id: int | str | Unset = UNSET
    group_name: str | Unset = UNSET
    permissions: list[SensitivityLabelPermissionFlagDto] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        group_id: int | str | Unset
        if isinstance(self.group_id, Unset):
            group_id = UNSET
        else:
            group_id = self.group_id

        group_name = self.group_name

        permissions: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.permissions, Unset):
            permissions = []
            for permissions_item_data in self.permissions:
                permissions_item = permissions_item_data.to_dict()
                permissions.append(permissions_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if group_id is not UNSET:
            field_dict["groupId"] = group_id
        if group_name is not UNSET:
            field_dict["groupName"] = group_name
        if permissions is not UNSET:
            field_dict["permissions"] = permissions

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.sensitivity_label_permission_flag_dto import SensitivityLabelPermissionFlagDto

        d = dict(src_dict)

        def _parse_group_id(data: object) -> int | str | Unset:
            if isinstance(data, Unset):
                return data
            return cast(int | str | Unset, data)

        group_id = _parse_group_id(d.pop("groupId", UNSET))

        group_name = d.pop("groupName", UNSET)

        _permissions = d.pop("permissions", UNSET)
        permissions: list[SensitivityLabelPermissionFlagDto] | Unset = UNSET
        if _permissions is not UNSET:
            permissions = []
            for permissions_item_data in _permissions:
                permissions_item = SensitivityLabelPermissionFlagDto.from_dict(permissions_item_data)

                permissions.append(permissions_item)

        sensitivity_label_group_permission_flags_dto = cls(
            group_id=group_id,
            group_name=group_name,
            permissions=permissions,
        )

        sensitivity_label_group_permission_flags_dto.additional_properties = d
        return sensitivity_label_group_permission_flags_dto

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
