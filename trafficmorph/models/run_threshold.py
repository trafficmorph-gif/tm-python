from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.run_threshold_metric import RunThresholdMetric
from ..models.run_threshold_op import RunThresholdOp
from ..types import UNSET, Unset






T = TypeVar("T", bound="RunThreshold")



@_attrs_define
class RunThreshold:
    """ Pass/fail criterion checked against a run's final metrics. A run whose thresholds don't all hold is marked
    `thresholdStatus: FAIL`, and `tm runs start --wait` exits 99.

        Attributes:
            metric (RunThresholdMetric | Unset): Metric to check. `p50`, `p75`, `p95`, `p99`: latency in ms, as the run page
                shows it — a sample-weighted mean of 5-second bucket percentiles, so it can read far below the run-wide
                percentile on a spiky run, and requests that got no response add no sample. `errorRate`: percent (0-100) of
                requests that got a non-2xx status or no response. `avgRps`, `peakRps`: requests per second sent, counted when
                dispatched whether or not a response came back — they drop when a plan, profile or account limit throttles the
                run, not when the target fails, so pair them with `errorRate`. Example: p95.
            op (RunThresholdOp | Unset): Comparison the metric must satisfy. Example: <.
            value (float | Unset): Limit, in the metric's unit (ms, percent or requests/s). Example: 200.
     """

    metric: RunThresholdMetric | Unset = UNSET
    op: RunThresholdOp | Unset = UNSET
    value: float | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        metric: str | Unset = UNSET
        if not isinstance(self.metric, Unset):
            metric = self.metric.value


        op: str | Unset = UNSET
        if not isinstance(self.op, Unset):
            op = self.op.value


        value = self.value


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if metric is not UNSET:
            field_dict["metric"] = metric
        if op is not UNSET:
            field_dict["op"] = op
        if value is not UNSET:
            field_dict["value"] = value

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _metric = d.pop("metric", UNSET)
        metric: RunThresholdMetric | Unset
        if isinstance(_metric,  Unset):
            metric = UNSET
        else:
            metric = RunThresholdMetric(_metric)




        _op = d.pop("op", UNSET)
        op: RunThresholdOp | Unset
        if isinstance(_op,  Unset):
            op = UNSET
        else:
            op = RunThresholdOp(_op)




        value = d.pop("value", UNSET)

        run_threshold = cls(
            metric=metric,
            op=op,
            value=value,
        )


        run_threshold.additional_properties = d
        return run_threshold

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
