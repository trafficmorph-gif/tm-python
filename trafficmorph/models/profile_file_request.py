from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="ProfileFileRequest")



@_attrs_define
class ProfileFileRequest:
    """ A file to store under the profile.

        Attributes:
            data_base_64 (str): The file's bytes in base64. At most the plan's request size (and 8 MiB) per file, 8 MiB for
                all of a profile's files together.
            content_type (str | Unset): Its content type. Default `application/octet-stream`. Example: image/png.
     """

    data_base_64: str
    content_type: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        data_base_64 = self.data_base_64

        content_type = self.content_type


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "dataBase64": data_base_64,
        })
        if content_type is not UNSET:
            field_dict["contentType"] = content_type

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        data_base_64 = d.pop("dataBase64")

        content_type = d.pop("contentType", UNSET)

        profile_file_request = cls(
            data_base_64=data_base_64,
            content_type=content_type,
        )


        profile_file_request.additional_properties = d
        return profile_file_request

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
