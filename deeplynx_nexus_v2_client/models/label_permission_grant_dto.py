# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED.

from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="LabelPermissionGrantDto")


@_attrs_define
class LabelPermissionGrantDto:
    """
    Attributes:
        grant_id (int | str | Unset):
        label_permission_id (int | None | str | Unset):
        label_permission_name (None | str | Unset):
        label_permission_description (None | str | Unset):
        granted_at (datetime.datetime | Unset):
        granted_by (int | None | str | Unset):
    """

    grant_id: int | str | Unset = UNSET
    label_permission_id: int | None | str | Unset = UNSET
    label_permission_name: None | str | Unset = UNSET
    label_permission_description: None | str | Unset = UNSET
    granted_at: datetime.datetime | Unset = UNSET
    granted_by: int | None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        grant_id: int | str | Unset
        if isinstance(self.grant_id, Unset):
            grant_id = UNSET
        else:
            grant_id = self.grant_id

        label_permission_id: int | None | str | Unset
        if isinstance(self.label_permission_id, Unset):
            label_permission_id = UNSET
        else:
            label_permission_id = self.label_permission_id

        label_permission_name: None | str | Unset
        if isinstance(self.label_permission_name, Unset):
            label_permission_name = UNSET
        else:
            label_permission_name = self.label_permission_name

        label_permission_description: None | str | Unset
        if isinstance(self.label_permission_description, Unset):
            label_permission_description = UNSET
        else:
            label_permission_description = self.label_permission_description

        granted_at: str | Unset = UNSET
        if not isinstance(self.granted_at, Unset):
            granted_at = self.granted_at.isoformat()

        granted_by: int | None | str | Unset
        if isinstance(self.granted_by, Unset):
            granted_by = UNSET
        else:
            granted_by = self.granted_by

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if grant_id is not UNSET:
            field_dict["grantId"] = grant_id
        if label_permission_id is not UNSET:
            field_dict["labelPermissionId"] = label_permission_id
        if label_permission_name is not UNSET:
            field_dict["labelPermissionName"] = label_permission_name
        if label_permission_description is not UNSET:
            field_dict["labelPermissionDescription"] = label_permission_description
        if granted_at is not UNSET:
            field_dict["grantedAt"] = granted_at
        if granted_by is not UNSET:
            field_dict["grantedBy"] = granted_by

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_grant_id(data: object) -> int | str | Unset:
            if isinstance(data, Unset):
                return data
            return cast(int | str | Unset, data)

        grant_id = _parse_grant_id(d.pop("grantId", UNSET))

        def _parse_label_permission_id(data: object) -> int | None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | str | Unset, data)

        label_permission_id = _parse_label_permission_id(d.pop("labelPermissionId", UNSET))

        def _parse_label_permission_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        label_permission_name = _parse_label_permission_name(d.pop("labelPermissionName", UNSET))

        def _parse_label_permission_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        label_permission_description = _parse_label_permission_description(d.pop("labelPermissionDescription", UNSET))

        _granted_at = d.pop("grantedAt", UNSET)
        granted_at: datetime.datetime | Unset
        if isinstance(_granted_at, Unset):
            granted_at = UNSET
        else:
            granted_at = isoparse(_granted_at)

        def _parse_granted_by(data: object) -> int | None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | str | Unset, data)

        granted_by = _parse_granted_by(d.pop("grantedBy", UNSET))

        label_permission_grant_dto = cls(
            grant_id=grant_id,
            label_permission_id=label_permission_id,
            label_permission_name=label_permission_name,
            label_permission_description=label_permission_description,
            granted_at=granted_at,
            granted_by=granted_by,
        )

        label_permission_grant_dto.additional_properties = d
        return label_permission_grant_dto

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
