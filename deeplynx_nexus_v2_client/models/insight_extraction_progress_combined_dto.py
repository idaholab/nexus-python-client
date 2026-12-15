# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED.

from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.insight_extraction_progress_combined_dto_progress import InsightExtractionProgressCombinedDtoProgress


T = TypeVar("T", bound="InsightExtractionProgressCombinedDto")


@_attrs_define
class InsightExtractionProgressCombinedDto:
    """
    Attributes:
        progress (InsightExtractionProgressCombinedDtoProgress | Unset):
    """

    progress: InsightExtractionProgressCombinedDtoProgress | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        progress: dict[str, Any] | Unset = UNSET
        if not isinstance(self.progress, Unset):
            progress = self.progress.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if progress is not UNSET:
            field_dict["progress"] = progress

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.insight_extraction_progress_combined_dto_progress import (
            InsightExtractionProgressCombinedDtoProgress,
        )

        d = dict(src_dict)
        _progress = d.pop("progress", UNSET)
        progress: InsightExtractionProgressCombinedDtoProgress | Unset
        if isinstance(_progress, Unset):
            progress = UNSET
        else:
            progress = InsightExtractionProgressCombinedDtoProgress.from_dict(_progress)

        insight_extraction_progress_combined_dto = cls(
            progress=progress,
        )

        insight_extraction_progress_combined_dto.additional_properties = d
        return insight_extraction_progress_combined_dto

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
