# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED.

from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="UserResponseDto")


@_attrs_define
class UserResponseDto:
    """
    Attributes:
        id (int | str | Unset):
        name (str | Unset):
        account_type (str | Unset):
        email (None | str | Unset):
        username (None | str | Unset):
        is_sys_admin (bool | Unset):
        is_org_admin (bool | None | Unset):
        is_archived (bool | Unset):
        is_active (bool | Unset):
        last_login (datetime.datetime | None | Unset):
    """

    id: int | str | Unset = UNSET
    name: str | Unset = UNSET
    account_type: str | Unset = UNSET
    email: None | str | Unset = UNSET
    username: None | str | Unset = UNSET
    is_sys_admin: bool | Unset = UNSET
    is_org_admin: bool | None | Unset = UNSET
    is_archived: bool | Unset = UNSET
    is_active: bool | Unset = UNSET
    last_login: datetime.datetime | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id: int | str | Unset
        if isinstance(self.id, Unset):
            id = UNSET
        else:
            id = self.id

        name = self.name

        account_type = self.account_type

        email: None | str | Unset
        if isinstance(self.email, Unset):
            email = UNSET
        else:
            email = self.email

        username: None | str | Unset
        if isinstance(self.username, Unset):
            username = UNSET
        else:
            username = self.username

        is_sys_admin = self.is_sys_admin

        is_org_admin: bool | None | Unset
        if isinstance(self.is_org_admin, Unset):
            is_org_admin = UNSET
        else:
            is_org_admin = self.is_org_admin

        is_archived = self.is_archived

        is_active = self.is_active

        last_login: None | str | Unset
        if isinstance(self.last_login, Unset):
            last_login = UNSET
        elif self.last_login is None:
            last_login = None
        else:
            last_login = self.last_login.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if name is not UNSET:
            field_dict["name"] = name
        if account_type is not UNSET:
            field_dict["accountType"] = account_type
        if email is not UNSET:
            field_dict["email"] = email
        if username is not UNSET:
            field_dict["username"] = username
        if is_sys_admin is not UNSET:
            field_dict["isSysAdmin"] = is_sys_admin
        if is_org_admin is not UNSET:
            field_dict["isOrgAdmin"] = is_org_admin
        if is_archived is not UNSET:
            field_dict["isArchived"] = is_archived
        if is_active is not UNSET:
            field_dict["isActive"] = is_active
        if last_login is not UNSET:
            field_dict["lastLogin"] = last_login

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_id(data: object) -> int | str | Unset:
            if isinstance(data, Unset):
                return data
            return cast(int | str | Unset, data)

        id = _parse_id(d.pop("id", UNSET))

        name = d.pop("name", UNSET)

        account_type = d.pop("accountType", UNSET)

        def _parse_email(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        email = _parse_email(d.pop("email", UNSET))

        def _parse_username(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        username = _parse_username(d.pop("username", UNSET))

        is_sys_admin = d.pop("isSysAdmin", UNSET)

        def _parse_is_org_admin(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        is_org_admin = _parse_is_org_admin(d.pop("isOrgAdmin", UNSET))

        is_archived = d.pop("isArchived", UNSET)

        is_active = d.pop("isActive", UNSET)

        def _parse_last_login(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return isoparse(cast(str, data))

        last_login = _parse_last_login(d.pop("lastLogin", UNSET))

        user_response_dto = cls(
            id=id,
            name=name,
            account_type=account_type,
            email=email,
            username=username,
            is_sys_admin=is_sys_admin,
            is_org_admin=is_org_admin,
            is_archived=is_archived,
            is_active=is_active,
            last_login=last_login,
        )

        user_response_dto.additional_properties = d
        return user_response_dto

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
