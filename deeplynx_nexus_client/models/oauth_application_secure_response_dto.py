# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED.

from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="OauthApplicationSecureResponseDto")


@_attrs_define
class OauthApplicationSecureResponseDto:
    """
    Attributes:
        name (str | Unset):
        client_id (str | Unset):
        client_secret_raw (str | Unset):
    """

    name: str | Unset = UNSET
    client_id: str | Unset = UNSET
    client_secret_raw: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        client_id = self.client_id

        client_secret_raw = self.client_secret_raw

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if name is not UNSET:
            field_dict["name"] = name
        if client_id is not UNSET:
            field_dict["clientId"] = client_id
        if client_secret_raw is not UNSET:
            field_dict["clientSecretRaw"] = client_secret_raw

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name", UNSET)

        client_id = d.pop("clientId", UNSET)

        client_secret_raw = d.pop("clientSecretRaw", UNSET)

        oauth_application_secure_response_dto = cls(
            name=name,
            client_id=client_id,
            client_secret_raw=client_secret_raw,
        )

        oauth_application_secure_response_dto.additional_properties = d
        return oauth_application_secure_response_dto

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
