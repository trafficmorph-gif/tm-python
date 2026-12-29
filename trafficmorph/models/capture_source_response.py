from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.capture_source_response_kind import CaptureSourceResponseKind
from ..types import UNSET, Unset
from dateutil.parser import isoparse
from typing import cast
import datetime






T = TypeVar("T", bound="CaptureSourceResponse")



@_attrs_define
class CaptureSourceResponse:
    """ A remote capture source (SFTP server or S3 bucket) configured in the web UI. Stored credentials are never returned.

        Attributes:
            id (int | Unset): Source id; use it as `sourceId` for remote capture analyse / import.
            name (str | Unset):
            kind (CaptureSourceResponseKind | Unset):
            root_path (str | Unset): Directory (SFTP) or key prefix (S3) that file listing and reads are confined to; null
                means the SFTP login directory or the bucket root.
            last_listed_at (datetime.datetime | Unset): When the source was last listed or read successfully; null if never.
            last_error (str | Unset): Error from the most recent failed test, listing or read; null after a success.
            created_at (datetime.datetime | Unset):
            updated_at (datetime.datetime | Unset):
     """

    id: int | Unset = UNSET
    name: str | Unset = UNSET
    kind: CaptureSourceResponseKind | Unset = UNSET
    root_path: str | Unset = UNSET
    last_listed_at: datetime.datetime | Unset = UNSET
    last_error: str | Unset = UNSET
    created_at: datetime.datetime | Unset = UNSET
    updated_at: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        id = self.id

        name = self.name

        kind: str | Unset = UNSET
        if not isinstance(self.kind, Unset):
            kind = self.kind.value


        root_path = self.root_path

        last_listed_at: str | Unset = UNSET
        if not isinstance(self.last_listed_at, Unset):
            last_listed_at = self.last_listed_at.isoformat()

        last_error = self.last_error

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        updated_at: str | Unset = UNSET
        if not isinstance(self.updated_at, Unset):
            updated_at = self.updated_at.isoformat()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if name is not UNSET:
            field_dict["name"] = name
        if kind is not UNSET:
            field_dict["kind"] = kind
        if root_path is not UNSET:
            field_dict["rootPath"] = root_path
        if last_listed_at is not UNSET:
            field_dict["lastListedAt"] = last_listed_at
        if last_error is not UNSET:
            field_dict["lastError"] = last_error
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if updated_at is not UNSET:
            field_dict["updatedAt"] = updated_at

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        name = d.pop("name", UNSET)

        _kind = d.pop("kind", UNSET)
        kind: CaptureSourceResponseKind | Unset
        if _kind is None or isinstance(_kind, Unset):
            kind = UNSET
        else:
            kind = CaptureSourceResponseKind(_kind)




        root_path = d.pop("rootPath", UNSET)

        _last_listed_at = d.pop("lastListedAt", UNSET)
        last_listed_at: datetime.datetime | Unset
        if _last_listed_at is None or isinstance(_last_listed_at, Unset):
            last_listed_at = UNSET
        else:
            last_listed_at = isoparse(_last_listed_at)




        last_error = d.pop("lastError", UNSET)

        _created_at = d.pop("createdAt", UNSET)
        created_at: datetime.datetime | Unset
        if _created_at is None or isinstance(_created_at, Unset):
            created_at = UNSET
        else:
            created_at = isoparse(_created_at)




        _updated_at = d.pop("updatedAt", UNSET)
        updated_at: datetime.datetime | Unset
        if _updated_at is None or isinstance(_updated_at, Unset):
            updated_at = UNSET
        else:
            updated_at = isoparse(_updated_at)




        capture_source_response = cls(
            id=id,
            name=name,
            kind=kind,
            root_path=root_path,
            last_listed_at=last_listed_at,
            last_error=last_error,
            created_at=created_at,
            updated_at=updated_at,
        )


        capture_source_response.additional_properties = d
        return capture_source_response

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
