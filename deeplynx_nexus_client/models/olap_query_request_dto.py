# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED.

from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="OlapQueryRequestDto")


@_attrs_define
class OlapQueryRequestDto:
    """
    Attributes:
        query (None | str | Unset):
        limit (int | None | str | Unset):
        row_stride (int | None | str | Unset):
        start_row (int | None | str | Unset):
        stop_row (int | None | str | Unset):
        columns (list[str] | None | Unset):
    """

    query: None | str | Unset = UNSET
    limit: int | None | str | Unset = UNSET
    row_stride: int | None | str | Unset = UNSET
    start_row: int | None | str | Unset = UNSET
    stop_row: int | None | str | Unset = UNSET
    columns: list[str] | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        query: None | str | Unset
        if isinstance(self.query, Unset):
            query = UNSET
        else:
            query = self.query

        limit: int | None | str | Unset
        if isinstance(self.limit, Unset):
            limit = UNSET
        else:
            limit = self.limit

        row_stride: int | None | str | Unset
        if isinstance(self.row_stride, Unset):
            row_stride = UNSET
        else:
            row_stride = self.row_stride

        start_row: int | None | str | Unset
        if isinstance(self.start_row, Unset):
            start_row = UNSET
        else:
            start_row = self.start_row

        stop_row: int | None | str | Unset
        if isinstance(self.stop_row, Unset):
            stop_row = UNSET
        else:
            stop_row = self.stop_row

        columns: list[str] | None | Unset
        if isinstance(self.columns, Unset):
            columns = UNSET
        elif isinstance(self.columns, list):
            columns = self.columns

        else:
            columns = self.columns

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if query is not UNSET:
            field_dict["query"] = query
        if limit is not UNSET:
            field_dict["limit"] = limit
        if row_stride is not UNSET:
            field_dict["rowStride"] = row_stride
        if start_row is not UNSET:
            field_dict["startRow"] = start_row
        if stop_row is not UNSET:
            field_dict["stopRow"] = stop_row
        if columns is not UNSET:
            field_dict["columns"] = columns

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_query(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        query = _parse_query(d.pop("query", UNSET))

        def _parse_limit(data: object) -> int | None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | str | Unset, data)

        limit = _parse_limit(d.pop("limit", UNSET))

        def _parse_row_stride(data: object) -> int | None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | str | Unset, data)

        row_stride = _parse_row_stride(d.pop("rowStride", UNSET))

        def _parse_start_row(data: object) -> int | None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | str | Unset, data)

        start_row = _parse_start_row(d.pop("startRow", UNSET))

        def _parse_stop_row(data: object) -> int | None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | str | Unset, data)

        stop_row = _parse_stop_row(d.pop("stopRow", UNSET))

        def _parse_columns(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                columns_type_1 = cast(list[str], data)

                return columns_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        columns = _parse_columns(d.pop("columns", UNSET))

        olap_query_request_dto = cls(
            query=query,
            limit=limit,
            row_stride=row_stride,
            start_row=start_row,
            stop_row=stop_row,
            columns=columns,
        )

        olap_query_request_dto.additional_properties = d
        return olap_query_request_dto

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
