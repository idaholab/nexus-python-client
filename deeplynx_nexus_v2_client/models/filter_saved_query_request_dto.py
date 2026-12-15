# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED.

from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="FilterSavedQueryRequestDto")


@_attrs_define
class FilterSavedQueryRequestDto:
    """
    Attributes:
        name (None | str | Unset):
        text_search (None | str | Unset):
        last_updated_before (datetime.datetime | Unset):
        last_updated_after (datetime.datetime | Unset):
        page_number (int | str | Unset):
        page_size (int | str | Unset):
    """

    name: None | str | Unset = UNSET
    text_search: None | str | Unset = UNSET
    last_updated_before: datetime.datetime | Unset = UNSET
    last_updated_after: datetime.datetime | Unset = UNSET
    page_number: int | str | Unset = UNSET
    page_size: int | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        text_search: None | str | Unset
        if isinstance(self.text_search, Unset):
            text_search = UNSET
        else:
            text_search = self.text_search

        last_updated_before: str | Unset = UNSET
        if not isinstance(self.last_updated_before, Unset):
            last_updated_before = self.last_updated_before.isoformat()

        last_updated_after: str | Unset = UNSET
        if not isinstance(self.last_updated_after, Unset):
            last_updated_after = self.last_updated_after.isoformat()

        page_number: int | str | Unset
        if isinstance(self.page_number, Unset):
            page_number = UNSET
        else:
            page_number = self.page_number

        page_size: int | str | Unset
        if isinstance(self.page_size, Unset):
            page_size = UNSET
        else:
            page_size = self.page_size

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if name is not UNSET:
            field_dict["name"] = name
        if text_search is not UNSET:
            field_dict["textSearch"] = text_search
        if last_updated_before is not UNSET:
            field_dict["lastUpdatedBefore"] = last_updated_before
        if last_updated_after is not UNSET:
            field_dict["lastUpdatedAfter"] = last_updated_after
        if page_number is not UNSET:
            field_dict["pageNumber"] = page_number
        if page_size is not UNSET:
            field_dict["pageSize"] = page_size

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))

        def _parse_text_search(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        text_search = _parse_text_search(d.pop("textSearch", UNSET))

        _last_updated_before = d.pop("lastUpdatedBefore", UNSET)
        last_updated_before: datetime.datetime | Unset
        if isinstance(_last_updated_before, Unset):
            last_updated_before = UNSET
        else:
            last_updated_before = isoparse(_last_updated_before)

        _last_updated_after = d.pop("lastUpdatedAfter", UNSET)
        last_updated_after: datetime.datetime | Unset
        if isinstance(_last_updated_after, Unset):
            last_updated_after = UNSET
        else:
            last_updated_after = isoparse(_last_updated_after)

        def _parse_page_number(data: object) -> int | str | Unset:
            if isinstance(data, Unset):
                return data
            return cast(int | str | Unset, data)

        page_number = _parse_page_number(d.pop("pageNumber", UNSET))

        def _parse_page_size(data: object) -> int | str | Unset:
            if isinstance(data, Unset):
                return data
            return cast(int | str | Unset, data)

        page_size = _parse_page_size(d.pop("pageSize", UNSET))

        filter_saved_query_request_dto = cls(
            name=name,
            text_search=text_search,
            last_updated_before=last_updated_before,
            last_updated_after=last_updated_after,
            page_number=page_number,
            page_size=page_size,
        )

        filter_saved_query_request_dto.additional_properties = d
        return filter_saved_query_request_dto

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
