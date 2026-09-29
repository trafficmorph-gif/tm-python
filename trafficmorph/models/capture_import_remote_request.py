from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.capture_import_request import CaptureImportRequest





T = TypeVar("T", bound="CaptureImportRemoteRequest")



@_attrs_define
class CaptureImportRemoteRequest:
    """ 
        Attributes:
            source_id (int): Id of one of the caller's capture sources. Example: 7.
            path (str): File `path` as returned by the source's file listing; the same file you analysed. Example:
                captures/2026-09-01.jsonl.
            selections (CaptureImportRequest): Groups to import, keyed by `(method, urlSkeleton)` from the analysis. An
                empty `groups` list is a no-op.
     """

    source_id: int
    path: str
    selections: CaptureImportRequest
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.capture_import_request import CaptureImportRequest
        source_id = self.source_id

        path = self.path

        selections = self.selections.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "sourceId": source_id,
            "path": path,
            "selections": selections,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.capture_import_request import CaptureImportRequest
        d = dict(src_dict)
        source_id = d.pop("sourceId")

        path = d.pop("path")

        selections = CaptureImportRequest.from_dict(d.pop("selections"))




        capture_import_remote_request = cls(
            source_id=source_id,
            path=path,
            selections=selections,
        )


        capture_import_remote_request.additional_properties = d
        return capture_import_remote_request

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
