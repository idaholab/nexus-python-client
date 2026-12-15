# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED.

from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.json_object import JsonObject


T = TypeVar("T", bound="TriggerDagRunRequestDto")


@_attrs_define
class TriggerDagRunRequestDto:
    """
    Attributes:
        dag_run_id (None | str | Unset):
        logical_date (datetime.datetime | Unset):
        data_interval_start (datetime.datetime | Unset):
        data_interval_end (datetime.datetime | Unset):
        run_after (datetime.datetime | Unset):
        conf (JsonObject | None | Unset):
        note (None | str | Unset):
    """

    dag_run_id: None | str | Unset = UNSET
    logical_date: datetime.datetime | Unset = UNSET
    data_interval_start: datetime.datetime | Unset = UNSET
    data_interval_end: datetime.datetime | Unset = UNSET
    run_after: datetime.datetime | Unset = UNSET
    conf: JsonObject | None | Unset = UNSET
    note: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.json_object import JsonObject

        dag_run_id: None | str | Unset
        if isinstance(self.dag_run_id, Unset):
            dag_run_id = UNSET
        else:
            dag_run_id = self.dag_run_id

        logical_date: str | Unset = UNSET
        if not isinstance(self.logical_date, Unset):
            logical_date = self.logical_date.isoformat()

        data_interval_start: str | Unset = UNSET
        if not isinstance(self.data_interval_start, Unset):
            data_interval_start = self.data_interval_start.isoformat()

        data_interval_end: str | Unset = UNSET
        if not isinstance(self.data_interval_end, Unset):
            data_interval_end = self.data_interval_end.isoformat()

        run_after: str | Unset = UNSET
        if not isinstance(self.run_after, Unset):
            run_after = self.run_after.isoformat()

        conf: dict[str, Any] | None | Unset
        if isinstance(self.conf, Unset):
            conf = UNSET
        elif isinstance(self.conf, JsonObject):
            conf = self.conf.to_dict()
        else:
            conf = self.conf

        note: None | str | Unset
        if isinstance(self.note, Unset):
            note = UNSET
        else:
            note = self.note

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if dag_run_id is not UNSET:
            field_dict["dag_run_id"] = dag_run_id
        if logical_date is not UNSET:
            field_dict["logical_date"] = logical_date
        if data_interval_start is not UNSET:
            field_dict["data_interval_start"] = data_interval_start
        if data_interval_end is not UNSET:
            field_dict["data_interval_end"] = data_interval_end
        if run_after is not UNSET:
            field_dict["run_after"] = run_after
        if conf is not UNSET:
            field_dict["conf"] = conf
        if note is not UNSET:
            field_dict["note"] = note

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.json_object import JsonObject

        d = dict(src_dict)

        def _parse_dag_run_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        dag_run_id = _parse_dag_run_id(d.pop("dag_run_id", UNSET))

        _logical_date = d.pop("logical_date", UNSET)
        logical_date: datetime.datetime | Unset
        if isinstance(_logical_date, Unset):
            logical_date = UNSET
        else:
            logical_date = isoparse(_logical_date)

        _data_interval_start = d.pop("data_interval_start", UNSET)
        data_interval_start: datetime.datetime | Unset
        if isinstance(_data_interval_start, Unset):
            data_interval_start = UNSET
        else:
            data_interval_start = isoparse(_data_interval_start)

        _data_interval_end = d.pop("data_interval_end", UNSET)
        data_interval_end: datetime.datetime | Unset
        if isinstance(_data_interval_end, Unset):
            data_interval_end = UNSET
        else:
            data_interval_end = isoparse(_data_interval_end)

        _run_after = d.pop("run_after", UNSET)
        run_after: datetime.datetime | Unset
        if isinstance(_run_after, Unset):
            run_after = UNSET
        else:
            run_after = isoparse(_run_after)

        def _parse_conf(data: object) -> JsonObject | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                conf_type_1 = JsonObject.from_dict(data)

                return conf_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(JsonObject | None | Unset, data)

        conf = _parse_conf(d.pop("conf", UNSET))

        def _parse_note(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        note = _parse_note(d.pop("note", UNSET))

        trigger_dag_run_request_dto = cls(
            dag_run_id=dag_run_id,
            logical_date=logical_date,
            data_interval_start=data_interval_start,
            data_interval_end=data_interval_end,
            run_after=run_after,
            conf=conf,
            note=note,
        )

        trigger_dag_run_request_dto.additional_properties = d
        return trigger_dag_run_request_dto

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
