from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="BoxStats")



@_attrs_define
class BoxStats:
    """ 
        Attributes:
            min_ (float | Unset):
            q1 (float | Unset):
            median (float | Unset):
            q3 (float | Unset):
            max_ (float | Unset):
     """

    min_: float | Unset = UNSET
    q1: float | Unset = UNSET
    median: float | Unset = UNSET
    q3: float | Unset = UNSET
    max_: float | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        min_ = self.min_

        q1 = self.q1

        median = self.median

        q3 = self.q3

        max_ = self.max_


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if min_ is not UNSET:
            field_dict["min"] = min_
        if q1 is not UNSET:
            field_dict["q1"] = q1
        if median is not UNSET:
            field_dict["median"] = median
        if q3 is not UNSET:
            field_dict["q3"] = q3
        if max_ is not UNSET:
            field_dict["max"] = max_

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        min_ = d.pop("min", UNSET)

        q1 = d.pop("q1", UNSET)

        median = d.pop("median", UNSET)

        q3 = d.pop("q3", UNSET)

        max_ = d.pop("max", UNSET)

        box_stats = cls(
            min_=min_,
            q1=q1,
            median=median,
            q3=q3,
            max_=max_,
        )


        box_stats.additional_properties = d
        return box_stats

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
