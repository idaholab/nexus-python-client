# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED.

from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="CreateUserModelTokenRequestDto")


@_attrs_define
class CreateUserModelTokenRequestDto:
    """
    Attributes:
        token (str):
        ai_model_config_id (int | str):
    """

    token: str
    ai_model_config_id: int | str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        token = self.token

        ai_model_config_id: int | str
        ai_model_config_id = self.ai_model_config_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "token": token,
                "aiModelConfigId": ai_model_config_id,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        token = d.pop("token")

        def _parse_ai_model_config_id(data: object) -> int | str:
            return cast(int | str, data)

        ai_model_config_id = _parse_ai_model_config_id(d.pop("aiModelConfigId"))

        create_user_model_token_request_dto = cls(
            token=token,
            ai_model_config_id=ai_model_config_id,
        )

        create_user_model_token_request_dto.additional_properties = d
        return create_user_model_token_request_dto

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
