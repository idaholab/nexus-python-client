# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED.

from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="PromoteExtractionRequestDto")


@_attrs_define
class PromoteExtractionRequestDto:
    """
    Attributes:
        class_ids (list[int | str] | Unset):
        record_ids (list[int | str] | Unset):
        relationship_ids (list[int | str] | Unset):
        edge_ids (list[int | str] | Unset):
        approve_by_status (list[str] | None | Unset):
    """

    class_ids: list[int | str] | Unset = UNSET
    record_ids: list[int | str] | Unset = UNSET
    relationship_ids: list[int | str] | Unset = UNSET
    edge_ids: list[int | str] | Unset = UNSET
    approve_by_status: list[str] | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        class_ids: list[int | str] | Unset = UNSET
        if not isinstance(self.class_ids, Unset):
            class_ids = []
            for class_ids_item_data in self.class_ids:
                class_ids_item: int | str
                class_ids_item = class_ids_item_data
                class_ids.append(class_ids_item)

        record_ids: list[int | str] | Unset = UNSET
        if not isinstance(self.record_ids, Unset):
            record_ids = []
            for record_ids_item_data in self.record_ids:
                record_ids_item: int | str
                record_ids_item = record_ids_item_data
                record_ids.append(record_ids_item)

        relationship_ids: list[int | str] | Unset = UNSET
        if not isinstance(self.relationship_ids, Unset):
            relationship_ids = []
            for relationship_ids_item_data in self.relationship_ids:
                relationship_ids_item: int | str
                relationship_ids_item = relationship_ids_item_data
                relationship_ids.append(relationship_ids_item)

        edge_ids: list[int | str] | Unset = UNSET
        if not isinstance(self.edge_ids, Unset):
            edge_ids = []
            for edge_ids_item_data in self.edge_ids:
                edge_ids_item: int | str
                edge_ids_item = edge_ids_item_data
                edge_ids.append(edge_ids_item)

        approve_by_status: list[str] | None | Unset
        if isinstance(self.approve_by_status, Unset):
            approve_by_status = UNSET
        elif isinstance(self.approve_by_status, list):
            approve_by_status = self.approve_by_status

        else:
            approve_by_status = self.approve_by_status

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if class_ids is not UNSET:
            field_dict["class_ids"] = class_ids
        if record_ids is not UNSET:
            field_dict["record_ids"] = record_ids
        if relationship_ids is not UNSET:
            field_dict["relationship_ids"] = relationship_ids
        if edge_ids is not UNSET:
            field_dict["edge_ids"] = edge_ids
        if approve_by_status is not UNSET:
            field_dict["approve_by_status"] = approve_by_status

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _class_ids = d.pop("class_ids", UNSET)
        class_ids: list[int | str] | Unset = UNSET
        if _class_ids is not UNSET:
            class_ids = []
            for class_ids_item_data in _class_ids:

                def _parse_class_ids_item(data: object) -> int | str:
                    return cast(int | str, data)

                class_ids_item = _parse_class_ids_item(class_ids_item_data)

                class_ids.append(class_ids_item)

        _record_ids = d.pop("record_ids", UNSET)
        record_ids: list[int | str] | Unset = UNSET
        if _record_ids is not UNSET:
            record_ids = []
            for record_ids_item_data in _record_ids:

                def _parse_record_ids_item(data: object) -> int | str:
                    return cast(int | str, data)

                record_ids_item = _parse_record_ids_item(record_ids_item_data)

                record_ids.append(record_ids_item)

        _relationship_ids = d.pop("relationship_ids", UNSET)
        relationship_ids: list[int | str] | Unset = UNSET
        if _relationship_ids is not UNSET:
            relationship_ids = []
            for relationship_ids_item_data in _relationship_ids:

                def _parse_relationship_ids_item(data: object) -> int | str:
                    return cast(int | str, data)

                relationship_ids_item = _parse_relationship_ids_item(relationship_ids_item_data)

                relationship_ids.append(relationship_ids_item)

        _edge_ids = d.pop("edge_ids", UNSET)
        edge_ids: list[int | str] | Unset = UNSET
        if _edge_ids is not UNSET:
            edge_ids = []
            for edge_ids_item_data in _edge_ids:

                def _parse_edge_ids_item(data: object) -> int | str:
                    return cast(int | str, data)

                edge_ids_item = _parse_edge_ids_item(edge_ids_item_data)

                edge_ids.append(edge_ids_item)

        def _parse_approve_by_status(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                approve_by_status_type_1 = cast(list[str], data)

                return approve_by_status_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        approve_by_status = _parse_approve_by_status(d.pop("approve_by_status", UNSET))

        promote_extraction_request_dto = cls(
            class_ids=class_ids,
            record_ids=record_ids,
            relationship_ids=relationship_ids,
            edge_ids=edge_ids,
            approve_by_status=approve_by_status,
        )

        promote_extraction_request_dto.additional_properties = d
        return promote_extraction_request_dto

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
