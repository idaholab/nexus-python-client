# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED.

from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ProvenanceChainVerificationResponseDto")


@_attrs_define
class ProvenanceChainVerificationResponseDto:
    """
    Attributes:
        record_id (int | str | Unset):
        is_valid (bool | Unset):
        records_verified (int | str | Unset):
        checkpoint_record_id (int | None | str | Unset):
        first_invalid_provenance_record_id (int | None | str | Unset):
        expected_chain_hash (None | str | Unset):
        actual_chain_hash (None | str | Unset):
        message (str | Unset):
    """

    record_id: int | str | Unset = UNSET
    is_valid: bool | Unset = UNSET
    records_verified: int | str | Unset = UNSET
    checkpoint_record_id: int | None | str | Unset = UNSET
    first_invalid_provenance_record_id: int | None | str | Unset = UNSET
    expected_chain_hash: None | str | Unset = UNSET
    actual_chain_hash: None | str | Unset = UNSET
    message: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        record_id: int | str | Unset
        if isinstance(self.record_id, Unset):
            record_id = UNSET
        else:
            record_id = self.record_id

        is_valid = self.is_valid

        records_verified: int | str | Unset
        if isinstance(self.records_verified, Unset):
            records_verified = UNSET
        else:
            records_verified = self.records_verified

        checkpoint_record_id: int | None | str | Unset
        if isinstance(self.checkpoint_record_id, Unset):
            checkpoint_record_id = UNSET
        else:
            checkpoint_record_id = self.checkpoint_record_id

        first_invalid_provenance_record_id: int | None | str | Unset
        if isinstance(self.first_invalid_provenance_record_id, Unset):
            first_invalid_provenance_record_id = UNSET
        else:
            first_invalid_provenance_record_id = self.first_invalid_provenance_record_id

        expected_chain_hash: None | str | Unset
        if isinstance(self.expected_chain_hash, Unset):
            expected_chain_hash = UNSET
        else:
            expected_chain_hash = self.expected_chain_hash

        actual_chain_hash: None | str | Unset
        if isinstance(self.actual_chain_hash, Unset):
            actual_chain_hash = UNSET
        else:
            actual_chain_hash = self.actual_chain_hash

        message = self.message

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if record_id is not UNSET:
            field_dict["recordId"] = record_id
        if is_valid is not UNSET:
            field_dict["isValid"] = is_valid
        if records_verified is not UNSET:
            field_dict["recordsVerified"] = records_verified
        if checkpoint_record_id is not UNSET:
            field_dict["checkpointRecordId"] = checkpoint_record_id
        if first_invalid_provenance_record_id is not UNSET:
            field_dict["firstInvalidProvenanceRecordId"] = first_invalid_provenance_record_id
        if expected_chain_hash is not UNSET:
            field_dict["expectedChainHash"] = expected_chain_hash
        if actual_chain_hash is not UNSET:
            field_dict["actualChainHash"] = actual_chain_hash
        if message is not UNSET:
            field_dict["message"] = message

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_record_id(data: object) -> int | str | Unset:
            if isinstance(data, Unset):
                return data
            return cast(int | str | Unset, data)

        record_id = _parse_record_id(d.pop("recordId", UNSET))

        is_valid = d.pop("isValid", UNSET)

        def _parse_records_verified(data: object) -> int | str | Unset:
            if isinstance(data, Unset):
                return data
            return cast(int | str | Unset, data)

        records_verified = _parse_records_verified(d.pop("recordsVerified", UNSET))

        def _parse_checkpoint_record_id(data: object) -> int | None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | str | Unset, data)

        checkpoint_record_id = _parse_checkpoint_record_id(d.pop("checkpointRecordId", UNSET))

        def _parse_first_invalid_provenance_record_id(data: object) -> int | None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | str | Unset, data)

        first_invalid_provenance_record_id = _parse_first_invalid_provenance_record_id(
            d.pop("firstInvalidProvenanceRecordId", UNSET)
        )

        def _parse_expected_chain_hash(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        expected_chain_hash = _parse_expected_chain_hash(d.pop("expectedChainHash", UNSET))

        def _parse_actual_chain_hash(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        actual_chain_hash = _parse_actual_chain_hash(d.pop("actualChainHash", UNSET))

        message = d.pop("message", UNSET)

        provenance_chain_verification_response_dto = cls(
            record_id=record_id,
            is_valid=is_valid,
            records_verified=records_verified,
            checkpoint_record_id=checkpoint_record_id,
            first_invalid_provenance_record_id=first_invalid_provenance_record_id,
            expected_chain_hash=expected_chain_hash,
            actual_chain_hash=actual_chain_hash,
            message=message,
        )

        provenance_chain_verification_response_dto.additional_properties = d
        return provenance_chain_verification_response_dto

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
