# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED.

from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.json_object import JsonObject


T = TypeVar("T", bound="UpdateEdgeRequestDto")


@_attrs_define
class UpdateEdgeRequestDto:
    """
    Attributes:
        origin_id (int | None | str | Unset):
        destination_id (int | None | str | Unset):
        properties (JsonObject | None | Unset):
        relationship_id (int | None | str | Unset):
    """

    origin_id: int | None | str | Unset = UNSET
    destination_id: int | None | str | Unset = UNSET
    properties: JsonObject | None | Unset = UNSET
    relationship_id: int | None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.json_object import JsonObject

        origin_id: int | None | str | Unset
        if isinstance(self.origin_id, Unset):
            origin_id = UNSET
        else:
            origin_id = self.origin_id

        destination_id: int | None | str | Unset
        if isinstance(self.destination_id, Unset):
            destination_id = UNSET
        else:
            destination_id = self.destination_id

        properties: dict[str, Any] | None | Unset
        if isinstance(self.properties, Unset):
            properties = UNSET
        elif isinstance(self.properties, JsonObject):
            properties = self.properties.to_dict()
        else:
            properties = self.properties

        relationship_id: int | None | str | Unset
        if isinstance(self.relationship_id, Unset):
            relationship_id = UNSET
        else:
            relationship_id = self.relationship_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if origin_id is not UNSET:
            field_dict["origin_id"] = origin_id
        if destination_id is not UNSET:
            field_dict["destination_id"] = destination_id
        if properties is not UNSET:
            field_dict["properties"] = properties
        if relationship_id is not UNSET:
            field_dict["relationshipId"] = relationship_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.json_object import JsonObject

        d = dict(src_dict)

        def _parse_origin_id(data: object) -> int | None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | str | Unset, data)

        origin_id = _parse_origin_id(d.pop("origin_id", UNSET))

        def _parse_destination_id(data: object) -> int | None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | str | Unset, data)

        destination_id = _parse_destination_id(d.pop("destination_id", UNSET))

        def _parse_properties(data: object) -> JsonObject | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                properties_type_1 = JsonObject.from_dict(data)

                return properties_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(JsonObject | None | Unset, data)

        properties = _parse_properties(d.pop("properties", UNSET))

        def _parse_relationship_id(data: object) -> int | None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | str | Unset, data)

        relationship_id = _parse_relationship_id(d.pop("relationshipId", UNSET))

        update_edge_request_dto = cls(
            origin_id=origin_id,
            destination_id=destination_id,
            properties=properties,
            relationship_id=relationship_id,
        )

        update_edge_request_dto.additional_properties = d
        return update_edge_request_dto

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
