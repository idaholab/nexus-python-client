# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED.

from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="UserModelTokenResponseDto")


@_attrs_define
class UserModelTokenResponseDto:
    """
    Attributes:
        id (int | str | Unset):
        user_id (int | str | Unset):
        ai_model_config_id (int | str | Unset):
        token (str | Unset):
        last_updated_at (datetime.datetime | Unset):
    """

    id: int | str | Unset = UNSET
    user_id: int | str | Unset = UNSET
    ai_model_config_id: int | str | Unset = UNSET
    token: str | Unset = UNSET
    last_updated_at: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id: int | str | Unset
        if isinstance(self.id, Unset):
            id = UNSET
        else:
            id = self.id

        user_id: int | str | Unset
        if isinstance(self.user_id, Unset):
            user_id = UNSET
        else:
            user_id = self.user_id

        ai_model_config_id: int | str | Unset
        if isinstance(self.ai_model_config_id, Unset):
            ai_model_config_id = UNSET
        else:
            ai_model_config_id = self.ai_model_config_id

        token = self.token

        last_updated_at: str | Unset = UNSET
        if not isinstance(self.last_updated_at, Unset):
            last_updated_at = self.last_updated_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if user_id is not UNSET:
            field_dict["userId"] = user_id
        if ai_model_config_id is not UNSET:
            field_dict["aiModelConfigId"] = ai_model_config_id
        if token is not UNSET:
            field_dict["token"] = token
        if last_updated_at is not UNSET:
            field_dict["lastUpdatedAt"] = last_updated_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_id(data: object) -> int | str | Unset:
            if isinstance(data, Unset):
                return data
            return cast(int | str | Unset, data)

        id = _parse_id(d.pop("id", UNSET))

        def _parse_user_id(data: object) -> int | str | Unset:
            if isinstance(data, Unset):
                return data
            return cast(int | str | Unset, data)

        user_id = _parse_user_id(d.pop("userId", UNSET))

        def _parse_ai_model_config_id(data: object) -> int | str | Unset:
            if isinstance(data, Unset):
                return data
            return cast(int | str | Unset, data)

        ai_model_config_id = _parse_ai_model_config_id(d.pop("aiModelConfigId", UNSET))

        token = d.pop("token", UNSET)

        _last_updated_at = d.pop("lastUpdatedAt", UNSET)
        last_updated_at: datetime.datetime | Unset
        if isinstance(_last_updated_at, Unset):
            last_updated_at = UNSET
        else:
            last_updated_at = isoparse(_last_updated_at)

        user_model_token_response_dto = cls(
            id=id,
            user_id=user_id,
            ai_model_config_id=ai_model_config_id,
            token=token,
            last_updated_at=last_updated_at,
        )

        user_model_token_response_dto.additional_properties = d
        return user_model_token_response_dto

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
