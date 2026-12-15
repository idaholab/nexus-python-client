# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED.

from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.airflow_dag_dto import AirflowDagDto


T = TypeVar("T", bound="AirflowDagListResponseDto")


@_attrs_define
class AirflowDagListResponseDto:
    """
    Attributes:
        dags (list[AirflowDagDto] | Unset):
        total_entries (int | str | Unset):
    """

    dags: list[AirflowDagDto] | Unset = UNSET
    total_entries: int | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        dags: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.dags, Unset):
            dags = []
            for dags_item_data in self.dags:
                dags_item = dags_item_data.to_dict()
                dags.append(dags_item)

        total_entries: int | str | Unset
        if isinstance(self.total_entries, Unset):
            total_entries = UNSET
        else:
            total_entries = self.total_entries

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if dags is not UNSET:
            field_dict["dags"] = dags
        if total_entries is not UNSET:
            field_dict["total_entries"] = total_entries

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.airflow_dag_dto import AirflowDagDto

        d = dict(src_dict)
        _dags = d.pop("dags", UNSET)
        dags: list[AirflowDagDto] | Unset = UNSET
        if _dags is not UNSET:
            dags = []
            for dags_item_data in _dags:
                dags_item = AirflowDagDto.from_dict(dags_item_data)

                dags.append(dags_item)

        def _parse_total_entries(data: object) -> int | str | Unset:
            if isinstance(data, Unset):
                return data
            return cast(int | str | Unset, data)

        total_entries = _parse_total_entries(d.pop("total_entries", UNSET))

        airflow_dag_list_response_dto = cls(
            dags=dags,
            total_entries=total_entries,
        )

        airflow_dag_list_response_dto.additional_properties = d
        return airflow_dag_list_response_dto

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
