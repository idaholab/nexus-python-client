# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED.

from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ProjectMemberResponseDto")


@_attrs_define
class ProjectMemberResponseDto:
    """
    Attributes:
        name (str | Unset):
        member_id (int | None | str | Unset):
        email (str | Unset):
        role (None | str | Unset):
        type_ (None | str | Unset):
        role_id (int | None | str | Unset):
        is_project_admin (bool | Unset):
    """

    name: str | Unset = UNSET
    member_id: int | None | str | Unset = UNSET
    email: str | Unset = UNSET
    role: None | str | Unset = UNSET
    type_: None | str | Unset = UNSET
    role_id: int | None | str | Unset = UNSET
    is_project_admin: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        member_id: int | None | str | Unset
        if isinstance(self.member_id, Unset):
            member_id = UNSET
        else:
            member_id = self.member_id

        email = self.email

        role: None | str | Unset
        if isinstance(self.role, Unset):
            role = UNSET
        else:
            role = self.role

        type_: None | str | Unset
        if isinstance(self.type_, Unset):
            type_ = UNSET
        else:
            type_ = self.type_

        role_id: int | None | str | Unset
        if isinstance(self.role_id, Unset):
            role_id = UNSET
        else:
            role_id = self.role_id

        is_project_admin = self.is_project_admin

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if name is not UNSET:
            field_dict["name"] = name
        if member_id is not UNSET:
            field_dict["memberId"] = member_id
        if email is not UNSET:
            field_dict["email"] = email
        if role is not UNSET:
            field_dict["role"] = role
        if type_ is not UNSET:
            field_dict["type"] = type_
        if role_id is not UNSET:
            field_dict["roleId"] = role_id
        if is_project_admin is not UNSET:
            field_dict["isProjectAdmin"] = is_project_admin

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name", UNSET)

        def _parse_member_id(data: object) -> int | None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | str | Unset, data)

        member_id = _parse_member_id(d.pop("memberId", UNSET))

        email = d.pop("email", UNSET)

        def _parse_role(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        role = _parse_role(d.pop("role", UNSET))

        def _parse_type_(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        type_ = _parse_type_(d.pop("type", UNSET))

        def _parse_role_id(data: object) -> int | None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | str | Unset, data)

        role_id = _parse_role_id(d.pop("roleId", UNSET))

        is_project_admin = d.pop("isProjectAdmin", UNSET)

        project_member_response_dto = cls(
            name=name,
            member_id=member_id,
            email=email,
            role=role,
            type_=type_,
            role_id=role_id,
            is_project_admin=is_project_admin,
        )

        project_member_response_dto.additional_properties = d
        return project_member_response_dto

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
