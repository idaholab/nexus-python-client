# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED.

from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="GrantLabelAccessDto")


@_attrs_define
class GrantLabelAccessDto:
    """
    Attributes:
        user_ids (list[int | str] | None | Unset):
        group_ids (list[int | str] | None | Unset):
        label_permission_ids (list[int | str] | Unset):
    """

    user_ids: list[int | str] | None | Unset = UNSET
    group_ids: list[int | str] | None | Unset = UNSET
    label_permission_ids: list[int | str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        user_ids: list[int | str] | None | Unset
        if isinstance(self.user_ids, Unset):
            user_ids = UNSET
        elif isinstance(self.user_ids, list):
            user_ids = []
            for user_ids_type_1_item_data in self.user_ids:
                user_ids_type_1_item: int | str
                user_ids_type_1_item = user_ids_type_1_item_data
                user_ids.append(user_ids_type_1_item)

        else:
            user_ids = self.user_ids

        group_ids: list[int | str] | None | Unset
        if isinstance(self.group_ids, Unset):
            group_ids = UNSET
        elif isinstance(self.group_ids, list):
            group_ids = []
            for group_ids_type_1_item_data in self.group_ids:
                group_ids_type_1_item: int | str
                group_ids_type_1_item = group_ids_type_1_item_data
                group_ids.append(group_ids_type_1_item)

        else:
            group_ids = self.group_ids

        label_permission_ids: list[int | str] | Unset = UNSET
        if not isinstance(self.label_permission_ids, Unset):
            label_permission_ids = []
            for label_permission_ids_item_data in self.label_permission_ids:
                label_permission_ids_item: int | str
                label_permission_ids_item = label_permission_ids_item_data
                label_permission_ids.append(label_permission_ids_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if user_ids is not UNSET:
            field_dict["userIds"] = user_ids
        if group_ids is not UNSET:
            field_dict["groupIds"] = group_ids
        if label_permission_ids is not UNSET:
            field_dict["labelPermissionIds"] = label_permission_ids

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_user_ids(data: object) -> list[int | str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                user_ids_type_1 = []
                _user_ids_type_1 = data
                for user_ids_type_1_item_data in _user_ids_type_1:

                    def _parse_user_ids_type_1_item(data: object) -> int | str:
                        return cast(int | str, data)

                    user_ids_type_1_item = _parse_user_ids_type_1_item(user_ids_type_1_item_data)

                    user_ids_type_1.append(user_ids_type_1_item)

                return user_ids_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[int | str] | None | Unset, data)

        user_ids = _parse_user_ids(d.pop("userIds", UNSET))

        def _parse_group_ids(data: object) -> list[int | str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                group_ids_type_1 = []
                _group_ids_type_1 = data
                for group_ids_type_1_item_data in _group_ids_type_1:

                    def _parse_group_ids_type_1_item(data: object) -> int | str:
                        return cast(int | str, data)

                    group_ids_type_1_item = _parse_group_ids_type_1_item(group_ids_type_1_item_data)

                    group_ids_type_1.append(group_ids_type_1_item)

                return group_ids_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[int | str] | None | Unset, data)

        group_ids = _parse_group_ids(d.pop("groupIds", UNSET))

        _label_permission_ids = d.pop("labelPermissionIds", UNSET)
        label_permission_ids: list[int | str] | Unset = UNSET
        if _label_permission_ids is not UNSET:
            label_permission_ids = []
            for label_permission_ids_item_data in _label_permission_ids:

                def _parse_label_permission_ids_item(data: object) -> int | str:
                    return cast(int | str, data)

                label_permission_ids_item = _parse_label_permission_ids_item(label_permission_ids_item_data)

                label_permission_ids.append(label_permission_ids_item)

        grant_label_access_dto = cls(
            user_ids=user_ids,
            group_ids=group_ids,
            label_permission_ids=label_permission_ids,
        )

        grant_label_access_dto.additional_properties = d
        return grant_label_access_dto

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
