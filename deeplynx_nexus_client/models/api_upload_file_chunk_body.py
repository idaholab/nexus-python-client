# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED.

from __future__ import annotations

from collections.abc import Mapping
from io import BytesIO
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from .. import types
from ..types import UNSET, File, FileTypes, Unset

T = TypeVar("T", bound="ApiUploadFileChunkBody")


@_attrs_define
class ApiUploadFileChunkBody:
    """
    Attributes:
        chunk (File | Unset):
        upload_id (str | Unset):
        chunk_number (int | str | Unset):
    """

    chunk: File | Unset = UNSET
    upload_id: str | Unset = UNSET
    chunk_number: int | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        chunk: FileTypes | Unset = UNSET
        if not isinstance(self.chunk, Unset):
            chunk = self.chunk.to_tuple()

        upload_id = self.upload_id

        chunk_number: int | str | Unset
        if isinstance(self.chunk_number, Unset):
            chunk_number = UNSET
        else:
            chunk_number = self.chunk_number

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if chunk is not UNSET:
            field_dict["chunk"] = chunk
        if upload_id is not UNSET:
            field_dict["uploadId"] = upload_id
        if chunk_number is not UNSET:
            field_dict["chunkNumber"] = chunk_number

        return field_dict

    def to_multipart(self) -> types.RequestFiles:
        files: types.RequestFiles = []

        if not isinstance(self.chunk, Unset):
            files.append(("chunk", self.chunk.to_tuple()))

        if not isinstance(self.upload_id, Unset):
            files.append(("uploadId", (None, str(self.upload_id).encode(), "text/plain")))

        if not isinstance(self.chunk_number, Unset):
            if isinstance(self.chunk_number, int):
                files.append(("chunkNumber", (None, str(self.chunk_number).encode(), "text/plain")))
            else:
                files.append(("chunkNumber", (None, str(self.chunk_number).encode(), "text/plain")))

        for prop_name, prop in self.additional_properties.items():
            files.append((prop_name, (None, str(prop).encode(), "text/plain")))

        return files

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _chunk = d.pop("chunk", UNSET)
        chunk: File | Unset
        if isinstance(_chunk, Unset):
            chunk = UNSET
        else:
            chunk = File(payload=BytesIO(_chunk))

        upload_id = d.pop("uploadId", UNSET)

        def _parse_chunk_number(data: object) -> int | str | Unset:
            if isinstance(data, Unset):
                return data
            return cast(int | str | Unset, data)

        chunk_number = _parse_chunk_number(d.pop("chunkNumber", UNSET))

        api_upload_file_chunk_body = cls(
            chunk=chunk,
            upload_id=upload_id,
            chunk_number=chunk_number,
        )

        api_upload_file_chunk_body.additional_properties = d
        return api_upload_file_chunk_body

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
