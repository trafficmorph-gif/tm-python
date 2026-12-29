from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.box_stats import BoxStats





T = TypeVar("T", bound="LatencyComparison")



@_attrs_define
class LatencyComparison:
    """ 
        Attributes:
            mean_a (float | Unset):
            mean_b (float | Unset):
            delta (float | Unset):
            delta_percent (float | Unset):
            t_stat (float | Unset):
            p_value (float | Unset):
            degrees_of_freedom (int | Unset):
            significant (bool | Unset):
            box_a (BoxStats | Unset):
            box_b (BoxStats | Unset):
     """

    mean_a: float | Unset = UNSET
    mean_b: float | Unset = UNSET
    delta: float | Unset = UNSET
    delta_percent: float | Unset = UNSET
    t_stat: float | Unset = UNSET
    p_value: float | Unset = UNSET
    degrees_of_freedom: int | Unset = UNSET
    significant: bool | Unset = UNSET
    box_a: BoxStats | Unset = UNSET
    box_b: BoxStats | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.box_stats import BoxStats
        mean_a = self.mean_a

        mean_b = self.mean_b

        delta = self.delta

        delta_percent = self.delta_percent

        t_stat = self.t_stat

        p_value = self.p_value

        degrees_of_freedom = self.degrees_of_freedom

        significant = self.significant

        box_a: dict[str, Any] | Unset = UNSET
        if not isinstance(self.box_a, Unset):
            box_a = self.box_a.to_dict()

        box_b: dict[str, Any] | Unset = UNSET
        if not isinstance(self.box_b, Unset):
            box_b = self.box_b.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if mean_a is not UNSET:
            field_dict["meanA"] = mean_a
        if mean_b is not UNSET:
            field_dict["meanB"] = mean_b
        if delta is not UNSET:
            field_dict["delta"] = delta
        if delta_percent is not UNSET:
            field_dict["deltaPercent"] = delta_percent
        if t_stat is not UNSET:
            field_dict["tStat"] = t_stat
        if p_value is not UNSET:
            field_dict["pValue"] = p_value
        if degrees_of_freedom is not UNSET:
            field_dict["degreesOfFreedom"] = degrees_of_freedom
        if significant is not UNSET:
            field_dict["significant"] = significant
        if box_a is not UNSET:
            field_dict["boxA"] = box_a
        if box_b is not UNSET:
            field_dict["boxB"] = box_b

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.box_stats import BoxStats
        d = dict(src_dict)
        mean_a = d.pop("meanA", UNSET)

        mean_b = d.pop("meanB", UNSET)

        delta = d.pop("delta", UNSET)

        delta_percent = d.pop("deltaPercent", UNSET)

        t_stat = d.pop("tStat", UNSET)

        p_value = d.pop("pValue", UNSET)

        degrees_of_freedom = d.pop("degreesOfFreedom", UNSET)

        significant = d.pop("significant", UNSET)

        _box_a = d.pop("boxA", UNSET)
        box_a: BoxStats | Unset
        if _box_a is None or isinstance(_box_a, Unset):
            box_a = UNSET
        else:
            box_a = BoxStats.from_dict(_box_a)




        _box_b = d.pop("boxB", UNSET)
        box_b: BoxStats | Unset
        if _box_b is None or isinstance(_box_b, Unset):
            box_b = UNSET
        else:
            box_b = BoxStats.from_dict(_box_b)




        latency_comparison = cls(
            mean_a=mean_a,
            mean_b=mean_b,
            delta=delta,
            delta_percent=delta_percent,
            t_stat=t_stat,
            p_value=p_value,
            degrees_of_freedom=degrees_of_freedom,
            significant=significant,
            box_a=box_a,
            box_b=box_b,
        )


        latency_comparison.additional_properties = d
        return latency_comparison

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
