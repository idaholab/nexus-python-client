# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED.

from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.insight_sampling_parameters_dto import InsightSamplingParametersDto


T = TypeVar("T", bound="InsightQueryApiRequestDto")


@_attrs_define
class InsightQueryApiRequestDto:
    """
    Attributes:
        question (str | Unset):
        file_ids (list[int | str] | None | Unset):
        sampling_parameters (InsightSamplingParametersDto | None | Unset):
    """

    question: str | Unset = UNSET
    file_ids: list[int | str] | None | Unset = UNSET
    sampling_parameters: InsightSamplingParametersDto | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.insight_sampling_parameters_dto import InsightSamplingParametersDto

        question = self.question

        file_ids: list[int | str] | None | Unset
        if isinstance(self.file_ids, Unset):
            file_ids = UNSET
        elif isinstance(self.file_ids, list):
            file_ids = []
            for file_ids_type_1_item_data in self.file_ids:
                file_ids_type_1_item: int | str
                file_ids_type_1_item = file_ids_type_1_item_data
                file_ids.append(file_ids_type_1_item)

        else:
            file_ids = self.file_ids

        sampling_parameters: dict[str, Any] | None | Unset
        if isinstance(self.sampling_parameters, Unset):
            sampling_parameters = UNSET
        elif isinstance(self.sampling_parameters, InsightSamplingParametersDto):
            sampling_parameters = self.sampling_parameters.to_dict()
        else:
            sampling_parameters = self.sampling_parameters

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if question is not UNSET:
            field_dict["question"] = question
        if file_ids is not UNSET:
            field_dict["file_ids"] = file_ids
        if sampling_parameters is not UNSET:
            field_dict["sampling_parameters"] = sampling_parameters

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.insight_sampling_parameters_dto import InsightSamplingParametersDto

        d = dict(src_dict)
        question = d.pop("question", UNSET)

        def _parse_file_ids(data: object) -> list[int | str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                file_ids_type_1 = []
                _file_ids_type_1 = data
                for file_ids_type_1_item_data in _file_ids_type_1:

                    def _parse_file_ids_type_1_item(data: object) -> int | str:
                        return cast(int | str, data)

                    file_ids_type_1_item = _parse_file_ids_type_1_item(file_ids_type_1_item_data)

                    file_ids_type_1.append(file_ids_type_1_item)

                return file_ids_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[int | str] | None | Unset, data)

        file_ids = _parse_file_ids(d.pop("file_ids", UNSET))

        def _parse_sampling_parameters(data: object) -> InsightSamplingParametersDto | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                sampling_parameters_type_1 = InsightSamplingParametersDto.from_dict(data)

                return sampling_parameters_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(InsightSamplingParametersDto | None | Unset, data)

        sampling_parameters = _parse_sampling_parameters(d.pop("sampling_parameters", UNSET))

        insight_query_api_request_dto = cls(
            question=question,
            file_ids=file_ids,
            sampling_parameters=sampling_parameters,
        )

        insight_query_api_request_dto.additional_properties = d
        return insight_query_api_request_dto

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
