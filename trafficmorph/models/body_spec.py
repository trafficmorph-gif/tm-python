from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.body_spec_mode import BodySpecMode
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.body_part import BodyPart





T = TypeVar("T", bound="BodySpec")



@_attrs_define
class BodySpec:
    """ How the request body is built. Omit it, or `{"mode": "raw"}`, to send `payload` as is.

        Attributes:
            mode (BodySpecMode | Unset): `raw` sends `payload`. `multipart` sends `parts` as multipart/form-data, with a
                random boundary per request and the Content-Type set to match. `file` sends one of the profile's files as the
                whole body, with its content type unless a Content-Type header says otherwise. Example: multipart.
            parts (list[BodyPart] | Unset): The fields of a `multipart` body, in order. Up to 50.
            file (str | Unset): The profile file a `file` body sends. Example: payload.bin.
     """

    mode: BodySpecMode | Unset = UNSET
    parts: list[BodyPart] | Unset = UNSET
    file: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.body_part import BodyPart
        mode: str | Unset = UNSET
        if not isinstance(self.mode, Unset):
            mode = self.mode.value


        parts: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.parts, Unset):
            parts = []
            for parts_item_data in self.parts:
                parts_item = parts_item_data.to_dict()
                parts.append(parts_item)



        file = self.file


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if mode is not UNSET:
            field_dict["mode"] = mode
        if parts is not UNSET:
            field_dict["parts"] = parts
        if file is not UNSET:
            field_dict["file"] = file

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.body_part import BodyPart
        d = dict(src_dict)
        _mode = d.pop("mode", UNSET)
        mode: BodySpecMode | Unset
        if _mode is None or isinstance(_mode, Unset):
            mode = UNSET
        else:
            mode = BodySpecMode(_mode)




        _parts = d.pop("parts", UNSET)
        parts: list[BodyPart] | Unset = UNSET
        if _parts is not None and _parts is not UNSET:
            parts = []
            for parts_item_data in _parts:
                parts_item = BodyPart.from_dict(parts_item_data)



                parts.append(parts_item)


        file = d.pop("file", UNSET)

        body_spec = cls(
            mode=mode,
            parts=parts,
            file=file,
        )


        body_spec.additional_properties = d
        return body_spec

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
