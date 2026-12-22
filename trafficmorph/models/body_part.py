from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="BodyPart")



@_attrs_define
class BodyPart:
    """ A multipart field: `value` text, or a profile `file`.

        Attributes:
            name (str | Unset): The field name. Example: avatar.
            value (str | Unset): The field's text. `$$macros$$` from init scripts and variables sets work here, as in the
                payload. Example: {"userId": $$userId$$}.
            file (str | Unset): A profile file sent as this field, instead of a value. Example: avatar.png.
            filename (str | Unset): The filename sent for a file field. Default: the file's name.
            content_type (str | Unset): This field's Content-Type. Default: none for a value, the file's for a file.
     """

    name: str | Unset = UNSET
    value: str | Unset = UNSET
    file: str | Unset = UNSET
    filename: str | Unset = UNSET
    content_type: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        name = self.name

        value = self.value

        file = self.file

        filename = self.filename

        content_type = self.content_type


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if name is not UNSET:
            field_dict["name"] = name
        if value is not UNSET:
            field_dict["value"] = value
        if file is not UNSET:
            field_dict["file"] = file
        if filename is not UNSET:
            field_dict["filename"] = filename
        if content_type is not UNSET:
            field_dict["contentType"] = content_type

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name", UNSET)

        value = d.pop("value", UNSET)

        file = d.pop("file", UNSET)

        filename = d.pop("filename", UNSET)

        content_type = d.pop("contentType", UNSET)

        body_part = cls(
            name=name,
            value=value,
            file=file,
            filename=filename,
            content_type=content_type,
        )


        body_part.additional_properties = d
        return body_part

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
