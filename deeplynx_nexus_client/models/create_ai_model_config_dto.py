# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED.

from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="CreateAiModelConfigDto")


@_attrs_define
class CreateAiModelConfigDto:
    """
    Attributes:
        server_url (str):
        model_type (str):
        model_provider (str):
        model_name (str):
        requires_token (bool):
        default (bool):
    """

    server_url: str
    model_type: str
    model_provider: str
    model_name: str
    requires_token: bool
    default: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        server_url = self.server_url

        model_type = self.model_type

        model_provider = self.model_provider

        model_name = self.model_name

        requires_token = self.requires_token

        default = self.default

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "server_url": server_url,
                "model_type": model_type,
                "model_provider": model_provider,
                "model_name": model_name,
                "requires_token": requires_token,
                "default": default,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        server_url = d.pop("server_url")

        model_type = d.pop("model_type")

        model_provider = d.pop("model_provider")

        model_name = d.pop("model_name")

        requires_token = d.pop("requires_token")

        default = d.pop("default")

        create_ai_model_config_dto = cls(
            server_url=server_url,
            model_type=model_type,
            model_provider=model_provider,
            model_name=model_name,
            requires_token=requires_token,
            default=default,
        )

        create_ai_model_config_dto.additional_properties = d
        return create_ai_model_config_dto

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
