# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED.

from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.airflow_dag_tag_dto import AirflowDagTagDto
    from ..models.json_object import JsonObject


T = TypeVar("T", bound="AirflowDagDto")


@_attrs_define
class AirflowDagDto:
    """
    Attributes:
        dag_id (str | Unset):
        dag_display_name (None | str | Unset):
        description (None | str | Unset):
        is_paused (bool | Unset):
        is_active (bool | Unset):
        owners (list[str] | Unset):
        tags (list[AirflowDagTagDto] | Unset):
        timetable_description (None | str | Unset):
        params (JsonObject | None | Unset):
    """

    dag_id: str | Unset = UNSET
    dag_display_name: None | str | Unset = UNSET
    description: None | str | Unset = UNSET
    is_paused: bool | Unset = UNSET
    is_active: bool | Unset = UNSET
    owners: list[str] | Unset = UNSET
    tags: list[AirflowDagTagDto] | Unset = UNSET
    timetable_description: None | str | Unset = UNSET
    params: JsonObject | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.json_object import JsonObject

        dag_id = self.dag_id

        dag_display_name: None | str | Unset
        if isinstance(self.dag_display_name, Unset):
            dag_display_name = UNSET
        else:
            dag_display_name = self.dag_display_name

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        is_paused = self.is_paused

        is_active = self.is_active

        owners: list[str] | Unset = UNSET
        if not isinstance(self.owners, Unset):
            owners = self.owners

        tags: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.tags, Unset):
            tags = []
            for tags_item_data in self.tags:
                tags_item = tags_item_data.to_dict()
                tags.append(tags_item)

        timetable_description: None | str | Unset
        if isinstance(self.timetable_description, Unset):
            timetable_description = UNSET
        else:
            timetable_description = self.timetable_description

        params: dict[str, Any] | None | Unset
        if isinstance(self.params, Unset):
            params = UNSET
        elif isinstance(self.params, JsonObject):
            params = self.params.to_dict()
        else:
            params = self.params

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if dag_id is not UNSET:
            field_dict["dag_id"] = dag_id
        if dag_display_name is not UNSET:
            field_dict["dag_display_name"] = dag_display_name
        if description is not UNSET:
            field_dict["description"] = description
        if is_paused is not UNSET:
            field_dict["is_paused"] = is_paused
        if is_active is not UNSET:
            field_dict["is_active"] = is_active
        if owners is not UNSET:
            field_dict["owners"] = owners
        if tags is not UNSET:
            field_dict["tags"] = tags
        if timetable_description is not UNSET:
            field_dict["timetable_description"] = timetable_description
        if params is not UNSET:
            field_dict["params"] = params

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.airflow_dag_tag_dto import AirflowDagTagDto
        from ..models.json_object import JsonObject

        d = dict(src_dict)
        dag_id = d.pop("dag_id", UNSET)

        def _parse_dag_display_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        dag_display_name = _parse_dag_display_name(d.pop("dag_display_name", UNSET))

        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))

        is_paused = d.pop("is_paused", UNSET)

        is_active = d.pop("is_active", UNSET)

        owners = cast(list[str], d.pop("owners", UNSET))

        _tags = d.pop("tags", UNSET)
        tags: list[AirflowDagTagDto] | Unset = UNSET
        if _tags is not UNSET:
            tags = []
            for tags_item_data in _tags:
                tags_item = AirflowDagTagDto.from_dict(tags_item_data)

                tags.append(tags_item)

        def _parse_timetable_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        timetable_description = _parse_timetable_description(d.pop("timetable_description", UNSET))

        def _parse_params(data: object) -> JsonObject | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                params_type_1 = JsonObject.from_dict(data)

                return params_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(JsonObject | None | Unset, data)

        params = _parse_params(d.pop("params", UNSET))

        airflow_dag_dto = cls(
            dag_id=dag_id,
            dag_display_name=dag_display_name,
            description=description,
            is_paused=is_paused,
            is_active=is_active,
            owners=owners,
            tags=tags,
            timetable_description=timetable_description,
            params=params,
        )

        airflow_dag_dto.additional_properties = d
        return airflow_dag_dto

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
