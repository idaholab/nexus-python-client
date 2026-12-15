# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED.

from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.group_member_dto import GroupMemberDto
    from ..models.label_permission_grant_dto import LabelPermissionGrantDto


T = TypeVar("T", bound="SensitivityLabelMemberAccessDto")


@_attrs_define
class SensitivityLabelMemberAccessDto:
    """
    Attributes:
        user_id (int | None | str | Unset):
        user_name (None | str | Unset):
        user_email (None | str | Unset):
        group_id (int | None | str | Unset):
        group_name (None | str | Unset):
        group_members (list[GroupMemberDto] | None | Unset):
        permissions (list[LabelPermissionGrantDto] | Unset):
    """

    user_id: int | None | str | Unset = UNSET
    user_name: None | str | Unset = UNSET
    user_email: None | str | Unset = UNSET
    group_id: int | None | str | Unset = UNSET
    group_name: None | str | Unset = UNSET
    group_members: list[GroupMemberDto] | None | Unset = UNSET
    permissions: list[LabelPermissionGrantDto] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        user_id: int | None | str | Unset
        if isinstance(self.user_id, Unset):
            user_id = UNSET
        else:
            user_id = self.user_id

        user_name: None | str | Unset
        if isinstance(self.user_name, Unset):
            user_name = UNSET
        else:
            user_name = self.user_name

        user_email: None | str | Unset
        if isinstance(self.user_email, Unset):
            user_email = UNSET
        else:
            user_email = self.user_email

        group_id: int | None | str | Unset
        if isinstance(self.group_id, Unset):
            group_id = UNSET
        else:
            group_id = self.group_id

        group_name: None | str | Unset
        if isinstance(self.group_name, Unset):
            group_name = UNSET
        else:
            group_name = self.group_name

        group_members: list[dict[str, Any]] | None | Unset
        if isinstance(self.group_members, Unset):
            group_members = UNSET
        elif isinstance(self.group_members, list):
            group_members = []
            for group_members_type_1_item_data in self.group_members:
                group_members_type_1_item = group_members_type_1_item_data.to_dict()
                group_members.append(group_members_type_1_item)

        else:
            group_members = self.group_members

        permissions: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.permissions, Unset):
            permissions = []
            for permissions_item_data in self.permissions:
                permissions_item = permissions_item_data.to_dict()
                permissions.append(permissions_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if user_id is not UNSET:
            field_dict["userId"] = user_id
        if user_name is not UNSET:
            field_dict["userName"] = user_name
        if user_email is not UNSET:
            field_dict["userEmail"] = user_email
        if group_id is not UNSET:
            field_dict["groupId"] = group_id
        if group_name is not UNSET:
            field_dict["groupName"] = group_name
        if group_members is not UNSET:
            field_dict["groupMembers"] = group_members
        if permissions is not UNSET:
            field_dict["permissions"] = permissions

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.group_member_dto import GroupMemberDto
        from ..models.label_permission_grant_dto import LabelPermissionGrantDto

        d = dict(src_dict)

        def _parse_user_id(data: object) -> int | None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | str | Unset, data)

        user_id = _parse_user_id(d.pop("userId", UNSET))

        def _parse_user_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        user_name = _parse_user_name(d.pop("userName", UNSET))

        def _parse_user_email(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        user_email = _parse_user_email(d.pop("userEmail", UNSET))

        def _parse_group_id(data: object) -> int | None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | str | Unset, data)

        group_id = _parse_group_id(d.pop("groupId", UNSET))

        def _parse_group_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        group_name = _parse_group_name(d.pop("groupName", UNSET))

        def _parse_group_members(data: object) -> list[GroupMemberDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                group_members_type_1 = []
                _group_members_type_1 = data
                for group_members_type_1_item_data in _group_members_type_1:
                    group_members_type_1_item = GroupMemberDto.from_dict(group_members_type_1_item_data)

                    group_members_type_1.append(group_members_type_1_item)

                return group_members_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[GroupMemberDto] | None | Unset, data)

        group_members = _parse_group_members(d.pop("groupMembers", UNSET))

        _permissions = d.pop("permissions", UNSET)
        permissions: list[LabelPermissionGrantDto] | Unset = UNSET
        if _permissions is not UNSET:
            permissions = []
            for permissions_item_data in _permissions:
                permissions_item = LabelPermissionGrantDto.from_dict(permissions_item_data)

                permissions.append(permissions_item)

        sensitivity_label_member_access_dto = cls(
            user_id=user_id,
            user_name=user_name,
            user_email=user_email,
            group_id=group_id,
            group_name=group_name,
            group_members=group_members,
            permissions=permissions,
        )

        sensitivity_label_member_access_dto.additional_properties = d
        return sensitivity_label_member_access_dto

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
