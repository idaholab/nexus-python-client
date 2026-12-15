# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED.

from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="UserActivityCountsDto")


@_attrs_define
class UserActivityCountsDto:
    """
    Attributes:
        active_last_24_hours (int | str | Unset):
        active_last_7_days (int | str | Unset):
        active_last_30_days (int | str | Unset):
        generated_at (datetime.datetime | Unset):
    """

    active_last_24_hours: int | str | Unset = UNSET
    active_last_7_days: int | str | Unset = UNSET
    active_last_30_days: int | str | Unset = UNSET
    generated_at: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        active_last_24_hours: int | str | Unset
        if isinstance(self.active_last_24_hours, Unset):
            active_last_24_hours = UNSET
        else:
            active_last_24_hours = self.active_last_24_hours

        active_last_7_days: int | str | Unset
        if isinstance(self.active_last_7_days, Unset):
            active_last_7_days = UNSET
        else:
            active_last_7_days = self.active_last_7_days

        active_last_30_days: int | str | Unset
        if isinstance(self.active_last_30_days, Unset):
            active_last_30_days = UNSET
        else:
            active_last_30_days = self.active_last_30_days

        generated_at: str | Unset = UNSET
        if not isinstance(self.generated_at, Unset):
            generated_at = self.generated_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if active_last_24_hours is not UNSET:
            field_dict["activeLast24Hours"] = active_last_24_hours
        if active_last_7_days is not UNSET:
            field_dict["activeLast7Days"] = active_last_7_days
        if active_last_30_days is not UNSET:
            field_dict["activeLast30Days"] = active_last_30_days
        if generated_at is not UNSET:
            field_dict["generatedAt"] = generated_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_active_last_24_hours(data: object) -> int | str | Unset:
            if isinstance(data, Unset):
                return data
            return cast(int | str | Unset, data)

        active_last_24_hours = _parse_active_last_24_hours(d.pop("activeLast24Hours", UNSET))

        def _parse_active_last_7_days(data: object) -> int | str | Unset:
            if isinstance(data, Unset):
                return data
            return cast(int | str | Unset, data)

        active_last_7_days = _parse_active_last_7_days(d.pop("activeLast7Days", UNSET))

        def _parse_active_last_30_days(data: object) -> int | str | Unset:
            if isinstance(data, Unset):
                return data
            return cast(int | str | Unset, data)

        active_last_30_days = _parse_active_last_30_days(d.pop("activeLast30Days", UNSET))

        _generated_at = d.pop("generatedAt", UNSET)
        generated_at: datetime.datetime | Unset
        if isinstance(_generated_at, Unset):
            generated_at = UNSET
        else:
            generated_at = isoparse(_generated_at)

        user_activity_counts_dto = cls(
            active_last_24_hours=active_last_24_hours,
            active_last_7_days=active_last_7_days,
            active_last_30_days=active_last_30_days,
            generated_at=generated_at,
        )

        user_activity_counts_dto.additional_properties = d
        return user_activity_counts_dto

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
