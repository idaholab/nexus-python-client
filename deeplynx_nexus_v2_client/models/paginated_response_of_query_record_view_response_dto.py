# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED.

from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.query_record_view_response_dto import QueryRecordViewResponseDto


T = TypeVar("T", bound="PaginatedResponseOfQueryRecordViewResponseDto")


@_attrs_define
class PaginatedResponseOfQueryRecordViewResponseDto:
    """
    Attributes:
        items (list[QueryRecordViewResponseDto] | Unset):
        page_number (int | str | Unset):
        page_size (int | str | Unset):
        total_count (int | str | Unset):
        total_pages (int | str | Unset):
        has_previous (bool | Unset):
        has_next (bool | Unset):
    """

    items: list[QueryRecordViewResponseDto] | Unset = UNSET
    page_number: int | str | Unset = UNSET
    page_size: int | str | Unset = UNSET
    total_count: int | str | Unset = UNSET
    total_pages: int | str | Unset = UNSET
    has_previous: bool | Unset = UNSET
    has_next: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        items: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.items, Unset):
            items = []
            for items_item_data in self.items:
                items_item = items_item_data.to_dict()
                items.append(items_item)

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

        total_count: int | str | Unset
        if isinstance(self.total_count, Unset):
            total_count = UNSET
        else:
            total_count = self.total_count

        total_pages: int | str | Unset
        if isinstance(self.total_pages, Unset):
            total_pages = UNSET
        else:
            total_pages = self.total_pages

        has_previous = self.has_previous

        has_next = self.has_next

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if items is not UNSET:
            field_dict["items"] = items
        if page_number is not UNSET:
            field_dict["pageNumber"] = page_number
        if page_size is not UNSET:
            field_dict["pageSize"] = page_size
        if total_count is not UNSET:
            field_dict["totalCount"] = total_count
        if total_pages is not UNSET:
            field_dict["totalPages"] = total_pages
        if has_previous is not UNSET:
            field_dict["hasPrevious"] = has_previous
        if has_next is not UNSET:
            field_dict["hasNext"] = has_next

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.query_record_view_response_dto import QueryRecordViewResponseDto

        d = dict(src_dict)
        _items = d.pop("items", UNSET)
        items: list[QueryRecordViewResponseDto] | Unset = UNSET
        if _items is None:
            items = []
        elif _items is not UNSET:
            items = []
            for items_item_data in _items:
                items_item = QueryRecordViewResponseDto.from_dict(items_item_data)

                items.append(items_item)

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

        def _parse_total_count(data: object) -> int | str | Unset:
            if isinstance(data, Unset):
                return data
            return cast(int | str | Unset, data)

        total_count = _parse_total_count(d.pop("totalCount", UNSET))

        def _parse_total_pages(data: object) -> int | str | Unset:
            if isinstance(data, Unset):
                return data
            return cast(int | str | Unset, data)

        total_pages = _parse_total_pages(d.pop("totalPages", UNSET))

        has_previous = d.pop("hasPrevious", UNSET)

        has_next = d.pop("hasNext", UNSET)

        paginated_response_of_query_record_view_response_dto = cls(
            items=items,
            page_number=page_number,
            page_size=page_size,
            total_count=total_count,
            total_pages=total_pages,
            has_previous=has_previous,
            has_next=has_next,
        )

        paginated_response_of_query_record_view_response_dto.additional_properties = d
        return paginated_response_of_query_record_view_response_dto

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
