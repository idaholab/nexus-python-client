# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED.

from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.insight_endpoint_health_response_dto_model_metadata_type_1 import (
        InsightEndpointHealthResponseDtoModelMetadataType1,
    )


T = TypeVar("T", bound="InsightEndpointHealthResponseDto")


@_attrs_define
class InsightEndpointHealthResponseDto:
    """
    Attributes:
        reachable (bool | Unset):
        model_available (bool | Unset):
        latency_ms (float | None | str | Unset):
        model_metadata (InsightEndpointHealthResponseDtoModelMetadataType1 | None | Unset):
        detail (None | str | Unset):
    """

    reachable: bool | Unset = UNSET
    model_available: bool | Unset = UNSET
    latency_ms: float | None | str | Unset = UNSET
    model_metadata: InsightEndpointHealthResponseDtoModelMetadataType1 | None | Unset = UNSET
    detail: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.insight_endpoint_health_response_dto_model_metadata_type_1 import (
            InsightEndpointHealthResponseDtoModelMetadataType1,
        )

        reachable = self.reachable

        model_available = self.model_available

        latency_ms: float | None | str | Unset
        if isinstance(self.latency_ms, Unset):
            latency_ms = UNSET
        else:
            latency_ms = self.latency_ms

        model_metadata: dict[str, Any] | None | Unset
        if isinstance(self.model_metadata, Unset):
            model_metadata = UNSET
        elif isinstance(self.model_metadata, InsightEndpointHealthResponseDtoModelMetadataType1):
            model_metadata = self.model_metadata.to_dict()
        else:
            model_metadata = self.model_metadata

        detail: None | str | Unset
        if isinstance(self.detail, Unset):
            detail = UNSET
        else:
            detail = self.detail

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if reachable is not UNSET:
            field_dict["reachable"] = reachable
        if model_available is not UNSET:
            field_dict["model_available"] = model_available
        if latency_ms is not UNSET:
            field_dict["latency_ms"] = latency_ms
        if model_metadata is not UNSET:
            field_dict["model_metadata"] = model_metadata
        if detail is not UNSET:
            field_dict["detail"] = detail

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.insight_endpoint_health_response_dto_model_metadata_type_1 import (
            InsightEndpointHealthResponseDtoModelMetadataType1,
        )

        d = dict(src_dict)
        reachable = d.pop("reachable", UNSET)

        model_available = d.pop("model_available", UNSET)

        def _parse_latency_ms(data: object) -> float | None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | str | Unset, data)

        latency_ms = _parse_latency_ms(d.pop("latency_ms", UNSET))

        def _parse_model_metadata(data: object) -> InsightEndpointHealthResponseDtoModelMetadataType1 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                model_metadata_type_1 = InsightEndpointHealthResponseDtoModelMetadataType1.from_dict(data)

                return model_metadata_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(InsightEndpointHealthResponseDtoModelMetadataType1 | None | Unset, data)

        model_metadata = _parse_model_metadata(d.pop("model_metadata", UNSET))

        def _parse_detail(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        detail = _parse_detail(d.pop("detail", UNSET))

        insight_endpoint_health_response_dto = cls(
            reachable=reachable,
            model_available=model_available,
            latency_ms=latency_ms,
            model_metadata=model_metadata,
            detail=detail,
        )

        insight_endpoint_health_response_dto.additional_properties = d
        return insight_endpoint_health_response_dto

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
