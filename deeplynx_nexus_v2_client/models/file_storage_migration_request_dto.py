# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED.

from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="FileStorageMigrationRequestDto")


@_attrs_define
class FileStorageMigrationRequestDto:
    """
    Attributes:
        organization_id (int | str | Unset):
        source_object_storage_id (int | str | Unset):
        target_object_storage_id (int | str | Unset):
        after_record_id (int | None | str | Unset):
        record_id (int | None | str | Unset):
        batch_size (int | str | Unset):
        dry_run (bool | Unset):
    """

    organization_id: int | str | Unset = UNSET
    source_object_storage_id: int | str | Unset = UNSET
    target_object_storage_id: int | str | Unset = UNSET
    after_record_id: int | None | str | Unset = UNSET
    record_id: int | None | str | Unset = UNSET
    batch_size: int | str | Unset = UNSET
    dry_run: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        organization_id: int | str | Unset
        if isinstance(self.organization_id, Unset):
            organization_id = UNSET
        else:
            organization_id = self.organization_id

        source_object_storage_id: int | str | Unset
        if isinstance(self.source_object_storage_id, Unset):
            source_object_storage_id = UNSET
        else:
            source_object_storage_id = self.source_object_storage_id

        target_object_storage_id: int | str | Unset
        if isinstance(self.target_object_storage_id, Unset):
            target_object_storage_id = UNSET
        else:
            target_object_storage_id = self.target_object_storage_id

        after_record_id: int | None | str | Unset
        if isinstance(self.after_record_id, Unset):
            after_record_id = UNSET
        else:
            after_record_id = self.after_record_id

        record_id: int | None | str | Unset
        if isinstance(self.record_id, Unset):
            record_id = UNSET
        else:
            record_id = self.record_id

        batch_size: int | str | Unset
        if isinstance(self.batch_size, Unset):
            batch_size = UNSET
        else:
            batch_size = self.batch_size

        dry_run = self.dry_run

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if organization_id is not UNSET:
            field_dict["organizationId"] = organization_id
        if source_object_storage_id is not UNSET:
            field_dict["sourceObjectStorageId"] = source_object_storage_id
        if target_object_storage_id is not UNSET:
            field_dict["targetObjectStorageId"] = target_object_storage_id
        if after_record_id is not UNSET:
            field_dict["afterRecordId"] = after_record_id
        if record_id is not UNSET:
            field_dict["recordId"] = record_id
        if batch_size is not UNSET:
            field_dict["batchSize"] = batch_size
        if dry_run is not UNSET:
            field_dict["dryRun"] = dry_run

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_organization_id(data: object) -> int | str | Unset:
            if isinstance(data, Unset):
                return data
            return cast(int | str | Unset, data)

        organization_id = _parse_organization_id(d.pop("organizationId", UNSET))

        def _parse_source_object_storage_id(data: object) -> int | str | Unset:
            if isinstance(data, Unset):
                return data
            return cast(int | str | Unset, data)

        source_object_storage_id = _parse_source_object_storage_id(d.pop("sourceObjectStorageId", UNSET))

        def _parse_target_object_storage_id(data: object) -> int | str | Unset:
            if isinstance(data, Unset):
                return data
            return cast(int | str | Unset, data)

        target_object_storage_id = _parse_target_object_storage_id(d.pop("targetObjectStorageId", UNSET))

        def _parse_after_record_id(data: object) -> int | None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | str | Unset, data)

        after_record_id = _parse_after_record_id(d.pop("afterRecordId", UNSET))

        def _parse_record_id(data: object) -> int | None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | str | Unset, data)

        record_id = _parse_record_id(d.pop("recordId", UNSET))

        def _parse_batch_size(data: object) -> int | str | Unset:
            if isinstance(data, Unset):
                return data
            return cast(int | str | Unset, data)

        batch_size = _parse_batch_size(d.pop("batchSize", UNSET))

        dry_run = d.pop("dryRun", UNSET)

        file_storage_migration_request_dto = cls(
            organization_id=organization_id,
            source_object_storage_id=source_object_storage_id,
            target_object_storage_id=target_object_storage_id,
            after_record_id=after_record_id,
            record_id=record_id,
            batch_size=batch_size,
            dry_run=dry_run,
        )

        file_storage_migration_request_dto.additional_properties = d
        return file_storage_migration_request_dto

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
