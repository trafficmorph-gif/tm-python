from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="GroupSelection")



@_attrs_define
class GroupSelection:
    """ 
        Attributes:
            method (str): `method` of the analysis group, e.g. `GET`.
            url_skeleton (str): `urlSkeleton` of the analysis group, copied exactly.
            profile_name (str | Unset): Name for the new profile. Omitted or blank: a default such as `[capture] POST
                /api/bid`.
     """

    method: str
    url_skeleton: str
    profile_name: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        method = self.method

        url_skeleton = self.url_skeleton

        profile_name = self.profile_name


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "method": method,
            "urlSkeleton": url_skeleton,
        })
        if profile_name is not UNSET:
            field_dict["profileName"] = profile_name

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        method = d.pop("method")

        url_skeleton = d.pop("urlSkeleton")

        profile_name = d.pop("profileName", UNSET)

        group_selection = cls(
            method=method,
            url_skeleton=url_skeleton,
            profile_name=profile_name,
        )


        group_selection.additional_properties = d
        return group_selection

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
