# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED.

from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="CreateTokenDto")


@_attrs_define
class CreateTokenDto:
    """
    Attributes:
        api_key (str | Unset):
        api_secret (str | Unset):
        expiration_minutes (float | None | str | Unset):
    """

    api_key: str | Unset = UNSET
    api_secret: str | Unset = UNSET
    expiration_minutes: float | None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        api_key = self.api_key

        api_secret = self.api_secret

        expiration_minutes: float | None | str | Unset
        if isinstance(self.expiration_minutes, Unset):
            expiration_minutes = UNSET
        else:
            expiration_minutes = self.expiration_minutes

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if api_key is not UNSET:
            field_dict["apiKey"] = api_key
        if api_secret is not UNSET:
            field_dict["apiSecret"] = api_secret
        if expiration_minutes is not UNSET:
            field_dict["expirationMinutes"] = expiration_minutes

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        api_key = d.pop("apiKey", UNSET)

        api_secret = d.pop("apiSecret", UNSET)

        def _parse_expiration_minutes(data: object) -> float | None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | str | Unset, data)

        expiration_minutes = _parse_expiration_minutes(d.pop("expirationMinutes", UNSET))

        create_token_dto = cls(
            api_key=api_key,
            api_secret=api_secret,
            expiration_minutes=expiration_minutes,
        )

        create_token_dto.additional_properties = d
        return create_token_dto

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
