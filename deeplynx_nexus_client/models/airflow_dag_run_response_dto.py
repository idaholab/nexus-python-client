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


T = TypeVar("T", bound="AirflowDagRunResponseDto")


@_attrs_define
class AirflowDagRunResponseDto:
    """
    Attributes:
        dag_run_id (None | str | Unset):
        dag_id (str | Unset):
        dag_display_name (None | str | Unset):
        logical_date (datetime.datetime | Unset):
        queued_at (datetime.datetime | Unset):
        start_date (datetime.datetime | Unset):
        end_date (datetime.datetime | Unset):
        duration (float | None | str | Unset):
        data_interval_start (datetime.datetime | Unset):
        data_interval_end (datetime.datetime | Unset):
        run_after (datetime.datetime | Unset):
        last_scheduling_decision (datetime.datetime | Unset):
        run_type (None | str | Unset):
        state (None | str | Unset):
        triggered_by (None | str | Unset):
        triggering_user_name (None | str | Unset):
        conf (JsonObject | None | Unset):
        note (None | str | Unset):
        bundle_version (None | str | Unset):
    """

    dag_run_id: None | str | Unset = UNSET
    dag_id: str | Unset = UNSET
    dag_display_name: None | str | Unset = UNSET
    logical_date: datetime.datetime | Unset = UNSET
    queued_at: datetime.datetime | Unset = UNSET
    start_date: datetime.datetime | Unset = UNSET
    end_date: datetime.datetime | Unset = UNSET
    duration: float | None | str | Unset = UNSET
    data_interval_start: datetime.datetime | Unset = UNSET
    data_interval_end: datetime.datetime | Unset = UNSET
    run_after: datetime.datetime | Unset = UNSET
    last_scheduling_decision: datetime.datetime | Unset = UNSET
    run_type: None | str | Unset = UNSET
    state: None | str | Unset = UNSET
    triggered_by: None | str | Unset = UNSET
    triggering_user_name: None | str | Unset = UNSET
    conf: JsonObject | None | Unset = UNSET
    note: None | str | Unset = UNSET
    bundle_version: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.json_object import JsonObject

        dag_run_id: None | str | Unset
        if isinstance(self.dag_run_id, Unset):
            dag_run_id = UNSET
        else:
            dag_run_id = self.dag_run_id

        dag_id = self.dag_id

        dag_display_name: None | str | Unset
        if isinstance(self.dag_display_name, Unset):
            dag_display_name = UNSET
        else:
            dag_display_name = self.dag_display_name

        logical_date: str | Unset = UNSET
        if not isinstance(self.logical_date, Unset):
            logical_date = self.logical_date.isoformat()

        queued_at: str | Unset = UNSET
        if not isinstance(self.queued_at, Unset):
            queued_at = self.queued_at.isoformat()

        start_date: str | Unset = UNSET
        if not isinstance(self.start_date, Unset):
            start_date = self.start_date.isoformat()

        end_date: str | Unset = UNSET
        if not isinstance(self.end_date, Unset):
            end_date = self.end_date.isoformat()

        duration: float | None | str | Unset
        if isinstance(self.duration, Unset):
            duration = UNSET
        else:
            duration = self.duration

        data_interval_start: str | Unset = UNSET
        if not isinstance(self.data_interval_start, Unset):
            data_interval_start = self.data_interval_start.isoformat()

        data_interval_end: str | Unset = UNSET
        if not isinstance(self.data_interval_end, Unset):
            data_interval_end = self.data_interval_end.isoformat()

        run_after: str | Unset = UNSET
        if not isinstance(self.run_after, Unset):
            run_after = self.run_after.isoformat()

        last_scheduling_decision: str | Unset = UNSET
        if not isinstance(self.last_scheduling_decision, Unset):
            last_scheduling_decision = self.last_scheduling_decision.isoformat()

        run_type: None | str | Unset
        if isinstance(self.run_type, Unset):
            run_type = UNSET
        else:
            run_type = self.run_type

        state: None | str | Unset
        if isinstance(self.state, Unset):
            state = UNSET
        else:
            state = self.state

        triggered_by: None | str | Unset
        if isinstance(self.triggered_by, Unset):
            triggered_by = UNSET
        else:
            triggered_by = self.triggered_by

        triggering_user_name: None | str | Unset
        if isinstance(self.triggering_user_name, Unset):
            triggering_user_name = UNSET
        else:
            triggering_user_name = self.triggering_user_name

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

        bundle_version: None | str | Unset
        if isinstance(self.bundle_version, Unset):
            bundle_version = UNSET
        else:
            bundle_version = self.bundle_version

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if dag_run_id is not UNSET:
            field_dict["dag_run_id"] = dag_run_id
        if dag_id is not UNSET:
            field_dict["dag_id"] = dag_id
        if dag_display_name is not UNSET:
            field_dict["dag_display_name"] = dag_display_name
        if logical_date is not UNSET:
            field_dict["logical_date"] = logical_date
        if queued_at is not UNSET:
            field_dict["queued_at"] = queued_at
        if start_date is not UNSET:
            field_dict["start_date"] = start_date
        if end_date is not UNSET:
            field_dict["end_date"] = end_date
        if duration is not UNSET:
            field_dict["duration"] = duration
        if data_interval_start is not UNSET:
            field_dict["data_interval_start"] = data_interval_start
        if data_interval_end is not UNSET:
            field_dict["data_interval_end"] = data_interval_end
        if run_after is not UNSET:
            field_dict["run_after"] = run_after
        if last_scheduling_decision is not UNSET:
            field_dict["last_scheduling_decision"] = last_scheduling_decision
        if run_type is not UNSET:
            field_dict["run_type"] = run_type
        if state is not UNSET:
            field_dict["state"] = state
        if triggered_by is not UNSET:
            field_dict["triggered_by"] = triggered_by
        if triggering_user_name is not UNSET:
            field_dict["triggering_user_name"] = triggering_user_name
        if conf is not UNSET:
            field_dict["conf"] = conf
        if note is not UNSET:
            field_dict["note"] = note
        if bundle_version is not UNSET:
            field_dict["bundle_version"] = bundle_version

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

        dag_id = d.pop("dag_id", UNSET)

        def _parse_dag_display_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        dag_display_name = _parse_dag_display_name(d.pop("dag_display_name", UNSET))

        _logical_date = d.pop("logical_date", UNSET)
        logical_date: datetime.datetime | Unset
        if isinstance(_logical_date, Unset):
            logical_date = UNSET
        else:
            logical_date = isoparse(_logical_date)

        _queued_at = d.pop("queued_at", UNSET)
        queued_at: datetime.datetime | Unset
        if isinstance(_queued_at, Unset):
            queued_at = UNSET
        else:
            queued_at = isoparse(_queued_at)

        _start_date = d.pop("start_date", UNSET)
        start_date: datetime.datetime | Unset
        if isinstance(_start_date, Unset):
            start_date = UNSET
        else:
            start_date = isoparse(_start_date)

        _end_date = d.pop("end_date", UNSET)
        end_date: datetime.datetime | Unset
        if isinstance(_end_date, Unset):
            end_date = UNSET
        else:
            end_date = isoparse(_end_date)

        def _parse_duration(data: object) -> float | None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | str | Unset, data)

        duration = _parse_duration(d.pop("duration", UNSET))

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

        _last_scheduling_decision = d.pop("last_scheduling_decision", UNSET)
        last_scheduling_decision: datetime.datetime | Unset
        if isinstance(_last_scheduling_decision, Unset):
            last_scheduling_decision = UNSET
        else:
            last_scheduling_decision = isoparse(_last_scheduling_decision)

        def _parse_run_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        run_type = _parse_run_type(d.pop("run_type", UNSET))

        def _parse_state(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        state = _parse_state(d.pop("state", UNSET))

        def _parse_triggered_by(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        triggered_by = _parse_triggered_by(d.pop("triggered_by", UNSET))

        def _parse_triggering_user_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        triggering_user_name = _parse_triggering_user_name(d.pop("triggering_user_name", UNSET))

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

        def _parse_bundle_version(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        bundle_version = _parse_bundle_version(d.pop("bundle_version", UNSET))

        airflow_dag_run_response_dto = cls(
            dag_run_id=dag_run_id,
            dag_id=dag_id,
            dag_display_name=dag_display_name,
            logical_date=logical_date,
            queued_at=queued_at,
            start_date=start_date,
            end_date=end_date,
            duration=duration,
            data_interval_start=data_interval_start,
            data_interval_end=data_interval_end,
            run_after=run_after,
            last_scheduling_decision=last_scheduling_decision,
            run_type=run_type,
            state=state,
            triggered_by=triggered_by,
            triggering_user_name=triggering_user_name,
            conf=conf,
            note=note,
            bundle_version=bundle_version,
        )

        airflow_dag_run_response_dto.additional_properties = d
        return airflow_dag_run_response_dto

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
