# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED.

from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.object_storage_response_dto import ObjectStorageResponseDto


T = TypeVar("T", bound="ProjectResponseDto")


@_attrs_define
class ProjectResponseDto:
    """
    Attributes:
        id (int | str | Unset):
        name (str | Unset):
        description (None | str | Unset):
        abbreviation (None | str | Unset):
        last_updated_at (datetime.datetime | Unset):
        last_updated_by (int | None | str | Unset):
        is_archived (bool | Unset):
        organization_id (int | None | str | Unset):
        banner (None | str | Unset):
        require_sensitivity_label (bool | None | Unset):
        associated_object_storage (None | ObjectStorageResponseDto | Unset):
        default_object_storage_id (int | None | str | Unset):
    """

    id: int | str | Unset = UNSET
    name: str | Unset = UNSET
    description: None | str | Unset = UNSET
    abbreviation: None | str | Unset = UNSET
    last_updated_at: datetime.datetime | Unset = UNSET
    last_updated_by: int | None | str | Unset = UNSET
    is_archived: bool | Unset = UNSET
    organization_id: int | None | str | Unset = UNSET
    banner: None | str | Unset = UNSET
    require_sensitivity_label: bool | None | Unset = UNSET
    associated_object_storage: None | ObjectStorageResponseDto | Unset = UNSET
    default_object_storage_id: int | None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.object_storage_response_dto import ObjectStorageResponseDto

        id: int | str | Unset
        if isinstance(self.id, Unset):
            id = UNSET
        else:
            id = self.id

        name = self.name

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        abbreviation: None | str | Unset
        if isinstance(self.abbreviation, Unset):
            abbreviation = UNSET
        else:
            abbreviation = self.abbreviation

        last_updated_at: str | Unset = UNSET
        if not isinstance(self.last_updated_at, Unset):
            last_updated_at = self.last_updated_at.isoformat()

        last_updated_by: int | None | str | Unset
        if isinstance(self.last_updated_by, Unset):
            last_updated_by = UNSET
        else:
            last_updated_by = self.last_updated_by

        is_archived = self.is_archived

        organization_id: int | None | str | Unset
        if isinstance(self.organization_id, Unset):
            organization_id = UNSET
        else:
            organization_id = self.organization_id

        banner: None | str | Unset
        if isinstance(self.banner, Unset):
            banner = UNSET
        else:
            banner = self.banner

        require_sensitivity_label: bool | None | Unset
        if isinstance(self.require_sensitivity_label, Unset):
            require_sensitivity_label = UNSET
        else:
            require_sensitivity_label = self.require_sensitivity_label

        associated_object_storage: dict[str, Any] | None | Unset
        if isinstance(self.associated_object_storage, Unset):
            associated_object_storage = UNSET
        elif isinstance(self.associated_object_storage, ObjectStorageResponseDto):
            associated_object_storage = self.associated_object_storage.to_dict()
        else:
            associated_object_storage = self.associated_object_storage

        default_object_storage_id: int | None | str | Unset
        if isinstance(self.default_object_storage_id, Unset):
            default_object_storage_id = UNSET
        else:
            default_object_storage_id = self.default_object_storage_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if name is not UNSET:
            field_dict["name"] = name
        if description is not UNSET:
            field_dict["description"] = description
        if abbreviation is not UNSET:
            field_dict["abbreviation"] = abbreviation
        if last_updated_at is not UNSET:
            field_dict["lastUpdatedAt"] = last_updated_at
        if last_updated_by is not UNSET:
            field_dict["lastUpdatedBy"] = last_updated_by
        if is_archived is not UNSET:
            field_dict["isArchived"] = is_archived
        if organization_id is not UNSET:
            field_dict["organizationId"] = organization_id
        if banner is not UNSET:
            field_dict["banner"] = banner
        if require_sensitivity_label is not UNSET:
            field_dict["requireSensitivityLabel"] = require_sensitivity_label
        if associated_object_storage is not UNSET:
            field_dict["associatedObjectStorage"] = associated_object_storage
        if default_object_storage_id is not UNSET:
            field_dict["defaultObjectStorageId"] = default_object_storage_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.object_storage_response_dto import ObjectStorageResponseDto

        d = dict(src_dict)

        def _parse_id(data: object) -> int | str | Unset:
            if isinstance(data, Unset):
                return data
            return cast(int | str | Unset, data)

        id = _parse_id(d.pop("id", UNSET))

        name = d.pop("name", UNSET)

        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))

        def _parse_abbreviation(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        abbreviation = _parse_abbreviation(d.pop("abbreviation", UNSET))

        _last_updated_at = d.pop("lastUpdatedAt", UNSET)
        last_updated_at: datetime.datetime | Unset
        if isinstance(_last_updated_at, Unset):
            last_updated_at = UNSET
        else:
            last_updated_at = isoparse(_last_updated_at)

        def _parse_last_updated_by(data: object) -> int | None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | str | Unset, data)

        last_updated_by = _parse_last_updated_by(d.pop("lastUpdatedBy", UNSET))

        is_archived = d.pop("isArchived", UNSET)

        def _parse_organization_id(data: object) -> int | None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | str | Unset, data)

        organization_id = _parse_organization_id(d.pop("organizationId", UNSET))

        def _parse_banner(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        banner = _parse_banner(d.pop("banner", UNSET))

        def _parse_require_sensitivity_label(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        require_sensitivity_label = _parse_require_sensitivity_label(d.pop("requireSensitivityLabel", UNSET))

        def _parse_associated_object_storage(data: object) -> None | ObjectStorageResponseDto | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                associated_object_storage_type_1 = ObjectStorageResponseDto.from_dict(data)

                return associated_object_storage_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | ObjectStorageResponseDto | Unset, data)

        associated_object_storage = _parse_associated_object_storage(d.pop("associatedObjectStorage", UNSET))

        def _parse_default_object_storage_id(data: object) -> int | None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | str | Unset, data)

        default_object_storage_id = _parse_default_object_storage_id(d.pop("defaultObjectStorageId", UNSET))

        project_response_dto = cls(
            id=id,
            name=name,
            description=description,
            abbreviation=abbreviation,
            last_updated_at=last_updated_at,
            last_updated_by=last_updated_by,
            is_archived=is_archived,
            organization_id=organization_id,
            banner=banner,
            require_sensitivity_label=require_sensitivity_label,
            associated_object_storage=associated_object_storage,
            default_object_storage_id=default_object_storage_id,
        )

        project_response_dto.additional_properties = d
        return project_response_dto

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
