from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.custom_metric_result_values import CustomMetricResultValues





T = TypeVar("T", bound="CustomMetricResult")



@_attrs_define
class CustomMetricResult:
    """ A custom metric recorded by the run's response script with `metrics.count`, `metrics.trend`, `metrics.gauge` or
    `metrics.rate`.

        Attributes:
            name (str | Unset):
            type_ (str | Unset): `counter`, `trend`, `gauge` or `rate`.
            count (int | Unset): How many times the script recorded a value.
            values (CustomMetricResultValues | Unset): The metric's numbers, by the `stat` a `custom` threshold uses:
                `total` and `perSecond` for a counter; `avg`, `min`, `max`, `p50`, `p75`, `p95` and `p99` for a trend
                (percentiles are accurate to about 2.5%); `last`, `min` and `max` for a gauge; `percent` (0-100) for a rate.
            scenario (str | Unset): The scenario whose script recorded it, in a test of several; absent otherwise.
     """

    name: str | Unset = UNSET
    type_: str | Unset = UNSET
    count: int | Unset = UNSET
    values: CustomMetricResultValues | Unset = UNSET
    scenario: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.custom_metric_result_values import CustomMetricResultValues
        name = self.name

        type_ = self.type_

        count = self.count

        values: dict[str, Any] | Unset = UNSET
        if not isinstance(self.values, Unset):
            values = self.values.to_dict()

        scenario = self.scenario


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if name is not UNSET:
            field_dict["name"] = name
        if type_ is not UNSET:
            field_dict["type"] = type_
        if count is not UNSET:
            field_dict["count"] = count
        if values is not UNSET:
            field_dict["values"] = values
        if scenario is not UNSET:
            field_dict["scenario"] = scenario

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.custom_metric_result_values import CustomMetricResultValues
        d = dict(src_dict)
        name = d.pop("name", UNSET)

        type_ = d.pop("type", UNSET)

        count = d.pop("count", UNSET)

        _values = d.pop("values", UNSET)
        values: CustomMetricResultValues | Unset
        if _values is None or isinstance(_values, Unset):
            values = UNSET
        else:
            values = CustomMetricResultValues.from_dict(_values)




        scenario = d.pop("scenario", UNSET)

        custom_metric_result = cls(
            name=name,
            type_=type_,
            count=count,
            values=values,
            scenario=scenario,
        )


        custom_metric_result.additional_properties = d
        return custom_metric_result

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
