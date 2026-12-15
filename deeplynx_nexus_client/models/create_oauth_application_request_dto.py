# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED.

from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="CreateOauthApplicationRequestDto")


@_attrs_define
class CreateOauthApplicationRequestDto:
    """
    Attributes:
        name (str):
        callback_url (str):
        description (None | str | Unset):
        base_url (None | str | Unset):
        app_owner_email (None | str | Unset):
    """

    name: str
    callback_url: str
    description: None | str | Unset = UNSET
    base_url: None | str | Unset = UNSET
    app_owner_email: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        callback_url = self.callback_url

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        base_url: None | str | Unset
        if isinstance(self.base_url, Unset):
            base_url = UNSET
        else:
            base_url = self.base_url

        app_owner_email: None | str | Unset
        if isinstance(self.app_owner_email, Unset):
            app_owner_email = UNSET
        else:
            app_owner_email = self.app_owner_email

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "name": name,
                "callbackUrl": callback_url,
            }
        )
        if description is not UNSET:
            field_dict["description"] = description
        if base_url is not UNSET:
            field_dict["baseUrl"] = base_url
        if app_owner_email is not UNSET:
            field_dict["appOwnerEmail"] = app_owner_email

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name")

        callback_url = d.pop("callbackUrl")

        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))

        def _parse_base_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        base_url = _parse_base_url(d.pop("baseUrl", UNSET))

        def _parse_app_owner_email(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        app_owner_email = _parse_app_owner_email(d.pop("appOwnerEmail", UNSET))

        create_oauth_application_request_dto = cls(
            name=name,
            callback_url=callback_url,
            description=description,
            base_url=base_url,
            app_owner_email=app_owner_email,
        )

        create_oauth_application_request_dto.additional_properties = d
        return create_oauth_application_request_dto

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
