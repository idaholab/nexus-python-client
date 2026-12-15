# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED.

from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="GraphLink")


@_attrs_define
class GraphLink:
    """
    Attributes:
        source (int | str | Unset):
        target (int | str | Unset):
        relationship_id (int | None | str | Unset):
        relationship_name (None | str | Unset):
        edge_id (int | str | Unset):
    """

    source: int | str | Unset = UNSET
    target: int | str | Unset = UNSET
    relationship_id: int | None | str | Unset = UNSET
    relationship_name: None | str | Unset = UNSET
    edge_id: int | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        source: int | str | Unset
        if isinstance(self.source, Unset):
            source = UNSET
        else:
            source = self.source

        target: int | str | Unset
        if isinstance(self.target, Unset):
            target = UNSET
        else:
            target = self.target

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

        edge_id: int | str | Unset
        if isinstance(self.edge_id, Unset):
            edge_id = UNSET
        else:
            edge_id = self.edge_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if source is not UNSET:
            field_dict["source"] = source
        if target is not UNSET:
            field_dict["target"] = target
        if relationship_id is not UNSET:
            field_dict["relationshipId"] = relationship_id
        if relationship_name is not UNSET:
            field_dict["relationshipName"] = relationship_name
        if edge_id is not UNSET:
            field_dict["edgeId"] = edge_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_source(data: object) -> int | str | Unset:
            if isinstance(data, Unset):
                return data
            return cast(int | str | Unset, data)

        source = _parse_source(d.pop("source", UNSET))

        def _parse_target(data: object) -> int | str | Unset:
            if isinstance(data, Unset):
                return data
            return cast(int | str | Unset, data)

        target = _parse_target(d.pop("target", UNSET))

        def _parse_relationship_id(data: object) -> int | None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | str | Unset, data)

        relationship_id = _parse_relationship_id(d.pop("relationshipId", UNSET))

        def _parse_relationship_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        relationship_name = _parse_relationship_name(d.pop("relationshipName", UNSET))

        def _parse_edge_id(data: object) -> int | str | Unset:
            if isinstance(data, Unset):
                return data
            return cast(int | str | Unset, data)

        edge_id = _parse_edge_id(d.pop("edgeId", UNSET))

        graph_link = cls(
            source=source,
            target=target,
            relationship_id=relationship_id,
            relationship_name=relationship_name,
            edge_id=edge_id,
        )

        graph_link.additional_properties = d
        return graph_link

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
