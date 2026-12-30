from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset







T = TypeVar("T", bound="RunThresholdTags")



@_attrs_define
class RunThresholdTags:
    """ Measure only the requests that have all of these tags (up to 5). The profile's own request has the tags in
    `httpOptions.tags`, a follow-up those its script gives it (`tags: {type: 'api'}`), and a value of a custom metric
    those of the request it was recorded for and its own (`metrics.trend(name, value, tags)`). Values must match
    exactly. The tag `status` is always there: the response's status, `200`, or its class, `2xx`; not with `errorRate`,
    which depends on it. Latencies are then percentiles over the whole run, accurate to about 2.5%. Not with `avgRps`
    and `peakRps`. No request with the tags is no data, so the threshold fails; for `requests` it is 0.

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
        run_threshold_tags = cls(
        )


        run_threshold_tags.additional_properties = d
        return run_threshold_tags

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
