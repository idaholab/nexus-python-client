# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED.

from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.insight_extraction_progress_dto import InsightExtractionProgressDto


T = TypeVar("T", bound="InsightExtractionProgressCombinedDtoProgress")


@_attrs_define
class InsightExtractionProgressCombinedDtoProgress:
    """ """

    additional_properties: dict[str, InsightExtractionProgressDto] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:

        field_dict: dict[str, Any] = {}
        for prop_name, prop in self.additional_properties.items():
            field_dict[prop_name] = prop.to_dict()

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.insight_extraction_progress_dto import InsightExtractionProgressDto

        d = dict(src_dict)
        insight_extraction_progress_combined_dto_progress = cls()

        additional_properties = {}
        for prop_name, prop_dict in d.items():
            additional_property = InsightExtractionProgressDto.from_dict(prop_dict)

            additional_properties[prop_name] = additional_property

        insight_extraction_progress_combined_dto_progress.additional_properties = additional_properties
        return insight_extraction_progress_combined_dto_progress

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> InsightExtractionProgressDto:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: InsightExtractionProgressDto) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
