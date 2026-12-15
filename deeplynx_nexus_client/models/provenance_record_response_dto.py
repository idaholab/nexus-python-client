# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED.

from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="ProvenanceRecordResponseDto")


@_attrs_define
class ProvenanceRecordResponseDto:
    """
    Attributes:
        id (int | str | Unset):
        record_id (int | str | Unset):
        historical_record_id (int | str | Unset):
        organization_id (int | str | Unset):
        project_id (int | str | Unset):
        prov_id (str | Unset):
        file_content_hash (None | str | Unset):
        provenance_json (str | Unset):
        signature (None | str | Unset):
        previous_hash (None | str | Unset):
        chain_hash (None | str | Unset):
        created_at (datetime.datetime | Unset):
    """

    id: int | str | Unset = UNSET
    record_id: int | str | Unset = UNSET
    historical_record_id: int | str | Unset = UNSET
    organization_id: int | str | Unset = UNSET
    project_id: int | str | Unset = UNSET
    prov_id: str | Unset = UNSET
    file_content_hash: None | str | Unset = UNSET
    provenance_json: str | Unset = UNSET
    signature: None | str | Unset = UNSET
    previous_hash: None | str | Unset = UNSET
    chain_hash: None | str | Unset = UNSET
    created_at: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id: int | str | Unset
        if isinstance(self.id, Unset):
            id = UNSET
        else:
            id = self.id

        record_id: int | str | Unset
        if isinstance(self.record_id, Unset):
            record_id = UNSET
        else:
            record_id = self.record_id

        historical_record_id: int | str | Unset
        if isinstance(self.historical_record_id, Unset):
            historical_record_id = UNSET
        else:
            historical_record_id = self.historical_record_id

        organization_id: int | str | Unset
        if isinstance(self.organization_id, Unset):
            organization_id = UNSET
        else:
            organization_id = self.organization_id

        project_id: int | str | Unset
        if isinstance(self.project_id, Unset):
            project_id = UNSET
        else:
            project_id = self.project_id

        prov_id = self.prov_id

        file_content_hash: None | str | Unset
        if isinstance(self.file_content_hash, Unset):
            file_content_hash = UNSET
        else:
            file_content_hash = self.file_content_hash

        provenance_json = self.provenance_json

        signature: None | str | Unset
        if isinstance(self.signature, Unset):
            signature = UNSET
        else:
            signature = self.signature

        previous_hash: None | str | Unset
        if isinstance(self.previous_hash, Unset):
            previous_hash = UNSET
        else:
            previous_hash = self.previous_hash

        chain_hash: None | str | Unset
        if isinstance(self.chain_hash, Unset):
            chain_hash = UNSET
        else:
            chain_hash = self.chain_hash

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if record_id is not UNSET:
            field_dict["recordId"] = record_id
        if historical_record_id is not UNSET:
            field_dict["historicalRecordId"] = historical_record_id
        if organization_id is not UNSET:
            field_dict["organizationId"] = organization_id
        if project_id is not UNSET:
            field_dict["projectId"] = project_id
        if prov_id is not UNSET:
            field_dict["provId"] = prov_id
        if file_content_hash is not UNSET:
            field_dict["fileContentHash"] = file_content_hash
        if provenance_json is not UNSET:
            field_dict["provenanceJson"] = provenance_json
        if signature is not UNSET:
            field_dict["signature"] = signature
        if previous_hash is not UNSET:
            field_dict["previousHash"] = previous_hash
        if chain_hash is not UNSET:
            field_dict["chainHash"] = chain_hash
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_id(data: object) -> int | str | Unset:
            if isinstance(data, Unset):
                return data
            return cast(int | str | Unset, data)

        id = _parse_id(d.pop("id", UNSET))

        def _parse_record_id(data: object) -> int | str | Unset:
            if isinstance(data, Unset):
                return data
            return cast(int | str | Unset, data)

        record_id = _parse_record_id(d.pop("recordId", UNSET))

        def _parse_historical_record_id(data: object) -> int | str | Unset:
            if isinstance(data, Unset):
                return data
            return cast(int | str | Unset, data)

        historical_record_id = _parse_historical_record_id(d.pop("historicalRecordId", UNSET))

        def _parse_organization_id(data: object) -> int | str | Unset:
            if isinstance(data, Unset):
                return data
            return cast(int | str | Unset, data)

        organization_id = _parse_organization_id(d.pop("organizationId", UNSET))

        def _parse_project_id(data: object) -> int | str | Unset:
            if isinstance(data, Unset):
                return data
            return cast(int | str | Unset, data)

        project_id = _parse_project_id(d.pop("projectId", UNSET))

        prov_id = d.pop("provId", UNSET)

        def _parse_file_content_hash(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        file_content_hash = _parse_file_content_hash(d.pop("fileContentHash", UNSET))

        provenance_json = d.pop("provenanceJson", UNSET)

        def _parse_signature(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        signature = _parse_signature(d.pop("signature", UNSET))

        def _parse_previous_hash(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        previous_hash = _parse_previous_hash(d.pop("previousHash", UNSET))

        def _parse_chain_hash(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        chain_hash = _parse_chain_hash(d.pop("chainHash", UNSET))

        _created_at = d.pop("createdAt", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at, Unset):
            created_at = UNSET
        else:
            created_at = isoparse(_created_at)

        provenance_record_response_dto = cls(
            id=id,
            record_id=record_id,
            historical_record_id=historical_record_id,
            organization_id=organization_id,
            project_id=project_id,
            prov_id=prov_id,
            file_content_hash=file_content_hash,
            provenance_json=provenance_json,
            signature=signature,
            previous_hash=previous_hash,
            chain_hash=chain_hash,
            created_at=created_at,
        )

        provenance_record_response_dto.additional_properties = d
        return provenance_record_response_dto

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
