# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED.

from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="BackfillFileSizesResponseDto")


@_attrs_define
class BackfillFileSizesResponseDto:
    """
    Attributes:
        processed (int | str | Unset):
        updated (int | str | Unset):
        failed (int | str | Unset):
        last_record_id (int | None | str | Unset):
    """

    processed: int | str | Unset = UNSET
    updated: int | str | Unset = UNSET
    failed: int | str | Unset = UNSET
    last_record_id: int | None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        processed: int | str | Unset
        if isinstance(self.processed, Unset):
            processed = UNSET
        else:
            processed = self.processed

        updated: int | str | Unset
        if isinstance(self.updated, Unset):
            updated = UNSET
        else:
            updated = self.updated

        failed: int | str | Unset
        if isinstance(self.failed, Unset):
            failed = UNSET
        else:
            failed = self.failed

        last_record_id: int | None | str | Unset
        if isinstance(self.last_record_id, Unset):
            last_record_id = UNSET
        else:
            last_record_id = self.last_record_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if processed is not UNSET:
            field_dict["processed"] = processed
        if updated is not UNSET:
            field_dict["updated"] = updated
        if failed is not UNSET:
            field_dict["failed"] = failed
        if last_record_id is not UNSET:
            field_dict["lastRecordId"] = last_record_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_processed(data: object) -> int | str | Unset:
            if isinstance(data, Unset):
                return data
            return cast(int | str | Unset, data)

        processed = _parse_processed(d.pop("processed", UNSET))

        def _parse_updated(data: object) -> int | str | Unset:
            if isinstance(data, Unset):
                return data
            return cast(int | str | Unset, data)

        updated = _parse_updated(d.pop("updated", UNSET))

        def _parse_failed(data: object) -> int | str | Unset:
            if isinstance(data, Unset):
                return data
            return cast(int | str | Unset, data)

        failed = _parse_failed(d.pop("failed", UNSET))

        def _parse_last_record_id(data: object) -> int | None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | str | Unset, data)

        last_record_id = _parse_last_record_id(d.pop("lastRecordId", UNSET))

        backfill_file_sizes_response_dto = cls(
            processed=processed,
            updated=updated,
            failed=failed,
            last_record_id=last_record_id,
        )

        backfill_file_sizes_response_dto.additional_properties = d
        return backfill_file_sizes_response_dto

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
