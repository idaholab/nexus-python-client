# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED.

from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.class_response_dto import ClassResponseDto
    from ..models.edge_response_dto import EdgeResponseDto
    from ..models.record_response_dto import RecordResponseDto
    from ..models.relationship_response_dto import RelationshipResponseDto
    from ..models.tag_response_dto import TagResponseDto


T = TypeVar("T", bound="MetadataResponseDto")


@_attrs_define
class MetadataResponseDto:
    """
    Attributes:
        classes (list[ClassResponseDto] | None | Unset):
        relationships (list[RelationshipResponseDto] | None | Unset):
        tags (list[TagResponseDto] | None | Unset):
        records (list[RecordResponseDto] | None | Unset):
        edges (list[EdgeResponseDto] | None | Unset):
    """

    classes: list[ClassResponseDto] | None | Unset = UNSET
    relationships: list[RelationshipResponseDto] | None | Unset = UNSET
    tags: list[TagResponseDto] | None | Unset = UNSET
    records: list[RecordResponseDto] | None | Unset = UNSET
    edges: list[EdgeResponseDto] | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        classes: list[dict[str, Any]] | None | Unset
        if isinstance(self.classes, Unset):
            classes = UNSET
        elif isinstance(self.classes, list):
            classes = []
            for classes_type_1_item_data in self.classes:
                classes_type_1_item = classes_type_1_item_data.to_dict()
                classes.append(classes_type_1_item)

        else:
            classes = self.classes

        relationships: list[dict[str, Any]] | None | Unset
        if isinstance(self.relationships, Unset):
            relationships = UNSET
        elif isinstance(self.relationships, list):
            relationships = []
            for relationships_type_1_item_data in self.relationships:
                relationships_type_1_item = relationships_type_1_item_data.to_dict()
                relationships.append(relationships_type_1_item)

        else:
            relationships = self.relationships

        tags: list[dict[str, Any]] | None | Unset
        if isinstance(self.tags, Unset):
            tags = UNSET
        elif isinstance(self.tags, list):
            tags = []
            for tags_type_1_item_data in self.tags:
                tags_type_1_item = tags_type_1_item_data.to_dict()
                tags.append(tags_type_1_item)

        else:
            tags = self.tags

        records: list[dict[str, Any]] | None | Unset
        if isinstance(self.records, Unset):
            records = UNSET
        elif isinstance(self.records, list):
            records = []
            for records_type_1_item_data in self.records:
                records_type_1_item = records_type_1_item_data.to_dict()
                records.append(records_type_1_item)

        else:
            records = self.records

        edges: list[dict[str, Any]] | None | Unset
        if isinstance(self.edges, Unset):
            edges = UNSET
        elif isinstance(self.edges, list):
            edges = []
            for edges_type_1_item_data in self.edges:
                edges_type_1_item = edges_type_1_item_data.to_dict()
                edges.append(edges_type_1_item)

        else:
            edges = self.edges

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if classes is not UNSET:
            field_dict["classes"] = classes
        if relationships is not UNSET:
            field_dict["relationships"] = relationships
        if tags is not UNSET:
            field_dict["tags"] = tags
        if records is not UNSET:
            field_dict["records"] = records
        if edges is not UNSET:
            field_dict["edges"] = edges

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.class_response_dto import ClassResponseDto
        from ..models.edge_response_dto import EdgeResponseDto
        from ..models.record_response_dto import RecordResponseDto
        from ..models.relationship_response_dto import RelationshipResponseDto
        from ..models.tag_response_dto import TagResponseDto

        d = dict(src_dict)

        def _parse_classes(data: object) -> list[ClassResponseDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                classes_type_1 = []
                _classes_type_1 = data
                for classes_type_1_item_data in _classes_type_1:
                    classes_type_1_item = ClassResponseDto.from_dict(classes_type_1_item_data)

                    classes_type_1.append(classes_type_1_item)

                return classes_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[ClassResponseDto] | None | Unset, data)

        classes = _parse_classes(d.pop("classes", UNSET))

        def _parse_relationships(data: object) -> list[RelationshipResponseDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                relationships_type_1 = []
                _relationships_type_1 = data
                for relationships_type_1_item_data in _relationships_type_1:
                    relationships_type_1_item = RelationshipResponseDto.from_dict(relationships_type_1_item_data)

                    relationships_type_1.append(relationships_type_1_item)

                return relationships_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[RelationshipResponseDto] | None | Unset, data)

        relationships = _parse_relationships(d.pop("relationships", UNSET))

        def _parse_tags(data: object) -> list[TagResponseDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                tags_type_1 = []
                _tags_type_1 = data
                for tags_type_1_item_data in _tags_type_1:
                    tags_type_1_item = TagResponseDto.from_dict(tags_type_1_item_data)

                    tags_type_1.append(tags_type_1_item)

                return tags_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[TagResponseDto] | None | Unset, data)

        tags = _parse_tags(d.pop("tags", UNSET))

        def _parse_records(data: object) -> list[RecordResponseDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                records_type_1 = []
                _records_type_1 = data
                for records_type_1_item_data in _records_type_1:
                    records_type_1_item = RecordResponseDto.from_dict(records_type_1_item_data)

                    records_type_1.append(records_type_1_item)

                return records_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[RecordResponseDto] | None | Unset, data)

        records = _parse_records(d.pop("records", UNSET))

        def _parse_edges(data: object) -> list[EdgeResponseDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                edges_type_1 = []
                _edges_type_1 = data
                for edges_type_1_item_data in _edges_type_1:
                    edges_type_1_item = EdgeResponseDto.from_dict(edges_type_1_item_data)

                    edges_type_1.append(edges_type_1_item)

                return edges_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[EdgeResponseDto] | None | Unset, data)

        edges = _parse_edges(d.pop("edges", UNSET))

        metadata_response_dto = cls(
            classes=classes,
            relationships=relationships,
            tags=tags,
            records=records,
            edges=edges,
        )

        metadata_response_dto.additional_properties = d
        return metadata_response_dto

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
