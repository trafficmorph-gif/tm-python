from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset







T = TypeVar("T", bound="HttpOptionsTags")



@_attrs_define
class HttpOptionsTags:
    """ Tags of the profile's own request, for thresholds on requests with certain tags (a threshold's `tags`) and for the
    request log: up to 10, with names of 1-32 letters, digits, _ . or - and values of up to 100 characters. They aren't
    sent. A value may have the macros of the profile's variables and its init script, so each row of an endpoint list
    can bring its own. `status`, the response's, is always there and can't be set. Follow-ups don't inherit them: the
    script tags those.

        Example:
            {'type': 'api'}

     """

    additional_properties: dict[str, str] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        
        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        http_options_tags = cls(
        )


        http_options_tags.additional_properties = d
        return http_options_tags

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> str:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: str) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
