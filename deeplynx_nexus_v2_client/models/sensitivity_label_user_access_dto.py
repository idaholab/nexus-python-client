# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED.

from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.sensitivity_label_group_permission_flags_dto import SensitivityLabelGroupPermissionFlagsDto
    from ..models.sensitivity_label_permission_flag_dto import SensitivityLabelPermissionFlagDto


T = TypeVar("T", bound="SensitivityLabelUserAccessDto")


@_attrs_define
class SensitivityLabelUserAccessDto:
    """
    Attributes:
        user_id (int | str | Unset):
        label_id (int | str | Unset):
        total_permissions (list[SensitivityLabelPermissionFlagDto] | Unset):
        user_permissions (list[SensitivityLabelPermissionFlagDto] | Unset):
        group_permissions (list[SensitivityLabelGroupPermissionFlagsDto] | Unset):
    """

    user_id: int | str | Unset = UNSET
    label_id: int | str | Unset = UNSET
    total_permissions: list[SensitivityLabelPermissionFlagDto] | Unset = UNSET
    user_permissions: list[SensitivityLabelPermissionFlagDto] | Unset = UNSET
    group_permissions: list[SensitivityLabelGroupPermissionFlagsDto] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        user_id: int | str | Unset
        if isinstance(self.user_id, Unset):
            user_id = UNSET
        else:
            user_id = self.user_id

        label_id: int | str | Unset
        if isinstance(self.label_id, Unset):
            label_id = UNSET
        else:
            label_id = self.label_id

        total_permissions: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.total_permissions, Unset):
            total_permissions = []
            for total_permissions_item_data in self.total_permissions:
                total_permissions_item = total_permissions_item_data.to_dict()
                total_permissions.append(total_permissions_item)

        user_permissions: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.user_permissions, Unset):
            user_permissions = []
            for user_permissions_item_data in self.user_permissions:
                user_permissions_item = user_permissions_item_data.to_dict()
                user_permissions.append(user_permissions_item)

        group_permissions: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.group_permissions, Unset):
            group_permissions = []
            for group_permissions_item_data in self.group_permissions:
                group_permissions_item = group_permissions_item_data.to_dict()
                group_permissions.append(group_permissions_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if user_id is not UNSET:
            field_dict["userId"] = user_id
        if label_id is not UNSET:
            field_dict["labelId"] = label_id
        if total_permissions is not UNSET:
            field_dict["totalPermissions"] = total_permissions
        if user_permissions is not UNSET:
            field_dict["userPermissions"] = user_permissions
        if group_permissions is not UNSET:
            field_dict["groupPermissions"] = group_permissions

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.sensitivity_label_group_permission_flags_dto import SensitivityLabelGroupPermissionFlagsDto
        from ..models.sensitivity_label_permission_flag_dto import SensitivityLabelPermissionFlagDto

        d = dict(src_dict)

        def _parse_user_id(data: object) -> int | str | Unset:
            if isinstance(data, Unset):
                return data
            return cast(int | str | Unset, data)

        user_id = _parse_user_id(d.pop("userId", UNSET))

        def _parse_label_id(data: object) -> int | str | Unset:
            if isinstance(data, Unset):
                return data
            return cast(int | str | Unset, data)

        label_id = _parse_label_id(d.pop("labelId", UNSET))

        _total_permissions = d.pop("totalPermissions", UNSET)
        total_permissions: list[SensitivityLabelPermissionFlagDto] | Unset = UNSET
        if _total_permissions is not UNSET:
            total_permissions = []
            for total_permissions_item_data in _total_permissions:
                total_permissions_item = SensitivityLabelPermissionFlagDto.from_dict(total_permissions_item_data)

                total_permissions.append(total_permissions_item)

        _user_permissions = d.pop("userPermissions", UNSET)
        user_permissions: list[SensitivityLabelPermissionFlagDto] | Unset = UNSET
        if _user_permissions is not UNSET:
            user_permissions = []
            for user_permissions_item_data in _user_permissions:
                user_permissions_item = SensitivityLabelPermissionFlagDto.from_dict(user_permissions_item_data)

                user_permissions.append(user_permissions_item)

        _group_permissions = d.pop("groupPermissions", UNSET)
        group_permissions: list[SensitivityLabelGroupPermissionFlagsDto] | Unset = UNSET
        if _group_permissions is not UNSET:
            group_permissions = []
            for group_permissions_item_data in _group_permissions:
                group_permissions_item = SensitivityLabelGroupPermissionFlagsDto.from_dict(group_permissions_item_data)

                group_permissions.append(group_permissions_item)

        sensitivity_label_user_access_dto = cls(
            user_id=user_id,
            label_id=label_id,
            total_permissions=total_permissions,
            user_permissions=user_permissions,
            group_permissions=group_permissions,
        )

        sensitivity_label_user_access_dto.additional_properties = d
        return sensitivity_label_user_access_dto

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
