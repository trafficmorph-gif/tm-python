from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from dateutil.parser import isoparse
from typing import cast
import datetime






T = TypeVar("T", bound="CaptureSourceFile")



@_attrs_define
class CaptureSourceFile:
    """ A `.jsonl` / `.ndjson` file found on a capture source.

        Attributes:
            path (str | Unset): File identifier on the source (SFTP path or S3 key). Pass it verbatim as `path` to
                `analyseRemoteCapture` / `importRemoteCapture`.
            size (int | Unset): Size in bytes as reported by the remote server; 0 or -1 when it didn't report one.
            modified_at (datetime.datetime | Unset): Last-modified time reported by the remote server (best effort;
                `1970-01-01T00:00:00Z` when unknown). Listings are ordered newest first.
     """

    path: str | Unset = UNSET
    size: int | Unset = UNSET
    modified_at: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        path = self.path

        size = self.size

        modified_at: str | Unset = UNSET
        if not isinstance(self.modified_at, Unset):
            modified_at = self.modified_at.isoformat()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if path is not UNSET:
            field_dict["path"] = path
        if size is not UNSET:
            field_dict["size"] = size
        if modified_at is not UNSET:
            field_dict["modifiedAt"] = modified_at

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        path = d.pop("path", UNSET)

        size = d.pop("size", UNSET)

        _modified_at = d.pop("modifiedAt", UNSET)
        modified_at: datetime.datetime | Unset
        if _modified_at is None or isinstance(_modified_at, Unset):
            modified_at = UNSET
        else:
            modified_at = isoparse(_modified_at)




        capture_source_file = cls(
            path=path,
            size=size,
            modified_at=modified_at,
        )


        capture_source_file.additional_properties = d
        return capture_source_file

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
