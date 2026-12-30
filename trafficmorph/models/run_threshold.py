from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.run_threshold_metric import RunThresholdMetric
from ..models.run_threshold_op import RunThresholdOp
from ..models.run_threshold_scope import RunThresholdScope
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.run_threshold_tags import RunThresholdTags





T = TypeVar("T", bound="RunThreshold")



@_attrs_define
class RunThreshold:
    """ Pass/fail criterion checked against a run's final metrics. A run whose thresholds don't all hold is marked
    `thresholdStatus: FAIL`, and `tm runs start --wait` exits 99. With `abortOnFail`, it is also checked about once a
    second while the run is live, and a breach stops the run early.

        Attributes:
            metric (RunThresholdMetric | Unset): Metric to check. `p50`, `p75`, `p95`, `p99`: latency in ms, as the run page
                shows it — a sample-weighted mean of 5-second bucket percentiles, so it can read far below the run-wide
                percentile on a spiky run, and requests that got no response add no sample (for a `step`, they are percentiles
                over the whole run). `errorRate`: percent (0-100) of requests that got a non-2xx status or no response.
                `avgRps`, `peakRps`: requests per second sent, counted when dispatched whether or not a response came back —
                they drop when a plan, profile or account limit throttles the run, not when the target fails, so pair them with
                `errorRate`. `requests`: how many there were, 0 when none: the profile's own, counted when dispatched; with a
                `step`, that step's follow-ups; with `tags`, every request that has them. Ones that failed or were never sent
                count too, so add the tag `status`, such as `2xx`, to count only responses. `checks`: percent (0-100) of check
                evaluations that passed. `blocked`, `dns`, `connecting`, `tls`, `sending`, `waiting`, `receiving`: ms in that
                request phase, accurate to about 12%. `bytesSent`, `bytesReceived`: HTTP message bytes, counted as in the run's
                `httpStats`. Phases and bytes cover every request of the run, redirect hops and follow-ups included. `custom`:
                the metric `name` that the response script records with `metrics.count`, `trend`, `gauge` or `rate`. Example:
                p95.
            op (RunThresholdOp | Unset): Comparison the metric must satisfy. Example: <.
            value (float | Unset): Limit, in the metric's unit (ms, percent, requests, requests/s, bytes or bytes/s; for
                `custom`, whatever the script records). Example: 200.
            step (str | Unset): Follow-up step to measure instead of the profile's own request. Only for latency,
                `errorRate`, `requests` and `checks`. For `checks`, omit it to count every check, or give a step (`primary` for
                the profile's request) to count only that step's. With `tags`, all of them read it as `checks` does: omitted,
                every request that has the tags. Example: checkout.
            check (str | Unset): `checks` only: the name of one check to measure. Example: status-ok.
            abort_on_fail (bool | Unset): Also check while the run is live and stop it as soon as this threshold fails. Not
                allowed with `avgRps`/`peakRps` or the stat `perSecond`; a `total` or `max` needs `<` or `<=`, as it only rises,
                and a `min` `>` or `>=`. The run is recorded with `endReason: ABORTED` and fails its thresholds.
            delay_abort_seconds (int | Unset): With `abortOnFail`: seconds into the run before it may abort, so warm-up
                noise doesn't stop it (0-3600, default 10). It also waits for at least 50 samples of the metric, except for a
                `total`, which can't come back under its limit. Example: 30.
            stat (str | Unset): Which number of the metric to check. Phases: `p50`, `p95` (default) or `p99`. Bytes and
                `requests`: `total` (default) or `perSecond`. `custom` requires one that fits how the script records the metric:
                `total` or `perSecond` for `metrics.count`; `avg`, `min`, `max`, `p50`, `p75`, `p95` or `p99` for
                `metrics.trend`; `last`, `min` or `max` for `metrics.gauge`; `percent` for `metrics.rate`. Not allowed with
                other metrics. Example: p95.
            name (str | Unset): `custom` only: the metric's name in the script. A metric the run never recorded has no data,
                so its threshold fails. Example: search_hits.
            scope (RunThresholdScope | Unset): What the threshold is on when the profile runs together with others
                (`scenarios`): omitted, the profile's own scenario; `test`, the whole test. Not with `step`, `check` or
                `custom`, which belong to one scenario. A run without other scenarios is the whole test, so there it makes no
                difference.
            tags (RunThresholdTags | Unset): Measure only the requests that have all of these tags (up to 5). The profile's
                own request has the tags in `httpOptions.tags`, a follow-up those its script gives it (`tags: {type: 'api'}`),
                and a value of a custom metric those of the request it was recorded for and its own (`metrics.trend(name, value,
                tags)`). Values must match exactly. The tag `status` is always there: the response's status, `200`, or its
                class, `2xx`; not with `errorRate`, which depends on it. Latencies are then percentiles over the whole run,
                accurate to about 2.5%. Not with `avgRps` and `peakRps`. No request with the tags is no data, so the threshold
                fails; for `requests` it is 0. Example: {'type': 'api'}.
     """

    metric: RunThresholdMetric | Unset = UNSET
    op: RunThresholdOp | Unset = UNSET
    value: float | Unset = UNSET
    step: str | Unset = UNSET
    check: str | Unset = UNSET
    abort_on_fail: bool | Unset = UNSET
    delay_abort_seconds: int | Unset = UNSET
    stat: str | Unset = UNSET
    name: str | Unset = UNSET
    scope: RunThresholdScope | Unset = UNSET
    tags: RunThresholdTags | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.run_threshold_tags import RunThresholdTags
        metric: str | Unset = UNSET
        if not isinstance(self.metric, Unset):
            metric = self.metric.value


        op: str | Unset = UNSET
        if not isinstance(self.op, Unset):
            op = self.op.value


        value = self.value

        step = self.step

        check = self.check

        abort_on_fail = self.abort_on_fail

        delay_abort_seconds = self.delay_abort_seconds

        stat = self.stat

        name = self.name

        scope: str | Unset = UNSET
        if not isinstance(self.scope, Unset):
            scope = self.scope.value


        tags: dict[str, Any] | Unset = UNSET
        if not isinstance(self.tags, Unset):
            tags = self.tags.to_dict()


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
        if step is not UNSET:
            field_dict["step"] = step
        if check is not UNSET:
            field_dict["check"] = check
        if abort_on_fail is not UNSET:
            field_dict["abortOnFail"] = abort_on_fail
        if delay_abort_seconds is not UNSET:
            field_dict["delayAbortSeconds"] = delay_abort_seconds
        if stat is not UNSET:
            field_dict["stat"] = stat
        if name is not UNSET:
            field_dict["name"] = name
        if scope is not UNSET:
            field_dict["scope"] = scope
        if tags is not UNSET:
            field_dict["tags"] = tags

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.run_threshold_tags import RunThresholdTags
        d = dict(src_dict)
        _metric = d.pop("metric", UNSET)
        metric: RunThresholdMetric | Unset
        if _metric is None or isinstance(_metric, Unset):
            metric = UNSET
        else:
            metric = RunThresholdMetric(_metric)




        _op = d.pop("op", UNSET)
        op: RunThresholdOp | Unset
        if _op is None or isinstance(_op, Unset):
            op = UNSET
        else:
            op = RunThresholdOp(_op)




        value = d.pop("value", UNSET)

        step = d.pop("step", UNSET)

        check = d.pop("check", UNSET)

        abort_on_fail = d.pop("abortOnFail", UNSET)

        delay_abort_seconds = d.pop("delayAbortSeconds", UNSET)

        stat = d.pop("stat", UNSET)

        name = d.pop("name", UNSET)

        _scope = d.pop("scope", UNSET)
        scope: RunThresholdScope | Unset
        if _scope is None or isinstance(_scope, Unset):
            scope = UNSET
        else:
            scope = RunThresholdScope(_scope)




        _tags = d.pop("tags", UNSET)
        tags: RunThresholdTags | Unset
        if _tags is None or isinstance(_tags, Unset):
            tags = UNSET
        else:
            tags = RunThresholdTags.from_dict(_tags)




        run_threshold = cls(
            metric=metric,
            op=op,
            value=value,
            step=step,
            check=check,
            abort_on_fail=abort_on_fail,
            delay_abort_seconds=delay_abort_seconds,
            stat=stat,
            name=name,
            scope=scope,
            tags=tags,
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
