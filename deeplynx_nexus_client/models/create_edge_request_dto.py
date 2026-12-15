# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED.

from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.json_object import JsonObject


T = TypeVar("T", bound="CreateEdgeRequestDto")


@_attrs_define
class CreateEdgeRequestDto:
    """
    Attributes:
        origin_id (int | None | str | Unset):
        properties (JsonObject | None | Unset):
        destination_id (int | None | str | Unset):
        relationship_id (int | None | str | Unset):
        relationship_name (None | str | Unset):
        origin_oid (None | str | Unset):
        destination_oid (None | str | Unset):
    """

    origin_id: int | None | str | Unset = UNSET
    properties: JsonObject | None | Unset = UNSET
    destination_id: int | None | str | Unset = UNSET
    relationship_id: int | None | str | Unset = UNSET
    relationship_name: None | str | Unset = UNSET
    origin_oid: None | str | Unset = UNSET
    destination_oid: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.json_object import JsonObject

        origin_id: int | None | str | Unset
        if isinstance(self.origin_id, Unset):
            origin_id = UNSET
        else:
            origin_id = self.origin_id

        properties: dict[str, Any] | None | Unset
        if isinstance(self.properties, Unset):
            properties = UNSET
        elif isinstance(self.properties, JsonObject):
            properties = self.properties.to_dict()
        else:
            properties = self.properties

        destination_id: int | None | str | Unset
        if isinstance(self.destination_id, Unset):
            destination_id = UNSET
        else:
            destination_id = self.destination_id

        relationship_id: int | None | str | Unset
        if isinstance(self.relationship_id, Unset):
            relationship_id = UNSET
        else:
            relationship_id = self.relationship_id

        relationship_name: None | str | Unset
        if isinstance(self.relationship_name, Unset):
            relationship_name = UNSET
        else:
            relationship_name = self.relationship_name

        origin_oid: None | str | Unset
        if isinstance(self.origin_oid, Unset):
            origin_oid = UNSET
        else:
            origin_oid = self.origin_oid

        destination_oid: None | str | Unset
        if isinstance(self.destination_oid, Unset):
            destination_oid = UNSET
        else:
            destination_oid = self.destination_oid

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if origin_id is not UNSET:
            field_dict["origin_id"] = origin_id
        if properties is not UNSET:
            field_dict["properties"] = properties
        if destination_id is not UNSET:
            field_dict["destination_id"] = destination_id
        if relationship_id is not UNSET:
            field_dict["relationship_id"] = relationship_id
        if relationship_name is not UNSET:
            field_dict["relationship_name"] = relationship_name
        if origin_oid is not UNSET:
            field_dict["origin_oid"] = origin_oid
        if destination_oid is not UNSET:
            field_dict["destination_oid"] = destination_oid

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

        def _parse_destination_id(data: object) -> int | None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | str | Unset, data)

        destination_id = _parse_destination_id(d.pop("destination_id", UNSET))

        def _parse_relationship_id(data: object) -> int | None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | str | Unset, data)

        relationship_id = _parse_relationship_id(d.pop("relationship_id", UNSET))

        def _parse_relationship_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        relationship_name = _parse_relationship_name(d.pop("relationship_name", UNSET))

        def _parse_origin_oid(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        origin_oid = _parse_origin_oid(d.pop("origin_oid", UNSET))

        def _parse_destination_oid(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        destination_oid = _parse_destination_oid(d.pop("destination_oid", UNSET))

        create_edge_request_dto = cls(
            origin_id=origin_id,
            properties=properties,
            destination_id=destination_id,
            relationship_id=relationship_id,
            relationship_name=relationship_name,
            origin_oid=origin_oid,
            destination_oid=destination_oid,
        )

        create_edge_request_dto.additional_properties = d
        return create_edge_request_dto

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
