# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED.

from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.file_storage_migration_item_dto import FileStorageMigrationItemDto


T = TypeVar("T", bound="FileStorageMigrationResponseDto")


@_attrs_define
class FileStorageMigrationResponseDto:
    """
    Attributes:
        dry_run (bool | Unset):
        scanned (int | str | Unset):
        migrated (int | str | Unset):
        failed (int | str | Unset):
        last_record_id (int | None | str | Unset):
        items (list[FileStorageMigrationItemDto] | Unset):
    """

    dry_run: bool | Unset = UNSET
    scanned: int | str | Unset = UNSET
    migrated: int | str | Unset = UNSET
    failed: int | str | Unset = UNSET
    last_record_id: int | None | str | Unset = UNSET
    items: list[FileStorageMigrationItemDto] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        dry_run = self.dry_run

        scanned: int | str | Unset
        if isinstance(self.scanned, Unset):
            scanned = UNSET
        else:
            scanned = self.scanned

        migrated: int | str | Unset
        if isinstance(self.migrated, Unset):
            migrated = UNSET
        else:
            migrated = self.migrated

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

        items: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.items, Unset):
            items = []
            for items_item_data in self.items:
                items_item = items_item_data.to_dict()
                items.append(items_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if dry_run is not UNSET:
            field_dict["dryRun"] = dry_run
        if scanned is not UNSET:
            field_dict["scanned"] = scanned
        if migrated is not UNSET:
            field_dict["migrated"] = migrated
        if failed is not UNSET:
            field_dict["failed"] = failed
        if last_record_id is not UNSET:
            field_dict["lastRecordId"] = last_record_id
        if items is not UNSET:
            field_dict["items"] = items

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.file_storage_migration_item_dto import FileStorageMigrationItemDto

        d = dict(src_dict)
        dry_run = d.pop("dryRun", UNSET)

        def _parse_scanned(data: object) -> int | str | Unset:
            if isinstance(data, Unset):
                return data
            return cast(int | str | Unset, data)

        scanned = _parse_scanned(d.pop("scanned", UNSET))

        def _parse_migrated(data: object) -> int | str | Unset:
            if isinstance(data, Unset):
                return data
            return cast(int | str | Unset, data)

        migrated = _parse_migrated(d.pop("migrated", UNSET))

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

        _items = d.pop("items", UNSET)
        items: list[FileStorageMigrationItemDto] | Unset = UNSET
        if _items is not UNSET:
            items = []
            for items_item_data in _items:
                items_item = FileStorageMigrationItemDto.from_dict(items_item_data)

                items.append(items_item)

        file_storage_migration_response_dto = cls(
            dry_run=dry_run,
            scanned=scanned,
            migrated=migrated,
            failed=failed,
            last_record_id=last_record_id,
            items=items,
        )

        file_storage_migration_response_dto.additional_properties = d
        return file_storage_migration_response_dto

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
