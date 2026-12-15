# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED.

from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="UpdateFileContentHashRequestDto")


@_attrs_define
class UpdateFileContentHashRequestDto:
    """
    Attributes:
        hash_algorithm (str):
        hash_hex (str):
        content_length (int | None | str | Unset):
    """

    hash_algorithm: str
    hash_hex: str
    content_length: int | None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        hash_algorithm = self.hash_algorithm

        hash_hex = self.hash_hex

        content_length: int | None | str | Unset
        if isinstance(self.content_length, Unset):
            content_length = UNSET
        else:
            content_length = self.content_length

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "hashAlgorithm": hash_algorithm,
                "hashHex": hash_hex,
            }
        )
        if content_length is not UNSET:
            field_dict["contentLength"] = content_length

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        hash_algorithm = d.pop("hashAlgorithm")

        hash_hex = d.pop("hashHex")

        def _parse_content_length(data: object) -> int | None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | str | Unset, data)

        content_length = _parse_content_length(d.pop("contentLength", UNSET))

        update_file_content_hash_request_dto = cls(
            hash_algorithm=hash_algorithm,
            hash_hex=hash_hex,
            content_length=content_length,
        )

        update_file_content_hash_request_dto.additional_properties = d
        return update_file_content_hash_request_dto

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
