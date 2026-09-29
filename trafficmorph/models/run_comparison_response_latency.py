from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.latency_comparison import LatencyComparison





T = TypeVar("T", bound="RunComparisonResponseLatency")



@_attrs_define
class RunComparisonResponseLatency:
    """ 
     """

    additional_properties: dict[str, LatencyComparison] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.latency_comparison import LatencyComparison
        
        field_dict: dict[str, Any] = {}
        for prop_name, prop in self.additional_properties.items():
            field_dict[prop_name] = prop.to_dict()


        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.latency_comparison import LatencyComparison
        d = dict(src_dict)
        run_comparison_response_latency = cls(
        )


        from ..models.box_stats import BoxStats
        additional_properties = {}
        for prop_name, prop_dict in d.items():
            additional_property = LatencyComparison.from_dict(prop_dict)



            additional_properties[prop_name] = additional_property

        run_comparison_response_latency.additional_properties = additional_properties
        return run_comparison_response_latency

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> LatencyComparison:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: LatencyComparison) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
