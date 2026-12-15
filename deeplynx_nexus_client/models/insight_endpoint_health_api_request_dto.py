# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED.

from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="InsightEndpointHealthApiRequestDto")


@_attrs_define
class InsightEndpointHealthApiRequestDto:
    """
    Attributes:
        model_config_id (int | None | str | Unset):
        model_type (str | Unset):
    """

    model_config_id: int | None | str | Unset = UNSET
    model_type: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        model_config_id: int | None | str | Unset
        if isinstance(self.model_config_id, Unset):
            model_config_id = UNSET
        else:
            model_config_id = self.model_config_id

        model_type = self.model_type

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if model_config_id is not UNSET:
            field_dict["modelConfigId"] = model_config_id
        if model_type is not UNSET:
            field_dict["modelType"] = model_type

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_model_config_id(data: object) -> int | None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | str | Unset, data)

        model_config_id = _parse_model_config_id(d.pop("modelConfigId", UNSET))

        model_type = d.pop("modelType", UNSET)

        insight_endpoint_health_api_request_dto = cls(
            model_config_id=model_config_id,
            model_type=model_type,
        )

        insight_endpoint_health_api_request_dto.additional_properties = d
        return insight_endpoint_health_api_request_dto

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
