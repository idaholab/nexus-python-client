# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED.

from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.custom_query_request_dto import CustomQueryRequestDto


T = TypeVar("T", bound="CustomQueryResponseDto")


@_attrs_define
class CustomQueryResponseDto:
    """
    Attributes:
        text_search (None | str | Unset):
        filter_ (list[CustomQueryRequestDto] | Unset):
    """

    text_search: None | str | Unset = UNSET
    filter_: list[CustomQueryRequestDto] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        text_search: None | str | Unset
        if isinstance(self.text_search, Unset):
            text_search = UNSET
        else:
            text_search = self.text_search

        filter_: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.filter_, Unset):
            filter_ = []
            for filter_item_data in self.filter_:
                filter_item = filter_item_data.to_dict()
                filter_.append(filter_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if text_search is not UNSET:
            field_dict["textSearch"] = text_search
        if filter_ is not UNSET:
            field_dict["filter"] = filter_

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.custom_query_request_dto import CustomQueryRequestDto

        d = dict(src_dict)

        def _parse_text_search(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        text_search = _parse_text_search(d.pop("textSearch", UNSET))

        _filter_ = d.pop("filter", UNSET)
        filter_: list[CustomQueryRequestDto] | Unset = UNSET
        if _filter_ is not UNSET:
            filter_ = []
            for filter_item_data in _filter_:
                filter_item = CustomQueryRequestDto.from_dict(filter_item_data)

                filter_.append(filter_item)

        custom_query_response_dto = cls(
            text_search=text_search,
            filter_=filter_,
        )

        custom_query_response_dto.additional_properties = d
        return custom_query_response_dto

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
