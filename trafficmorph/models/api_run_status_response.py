from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.api_run_status_response_end_reason import ApiRunStatusResponseEndReason
from ..models.api_run_status_response_status import ApiRunStatusResponseStatus
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.api_run_status_response_response_code_counts import ApiRunStatusResponseResponseCodeCounts
  from ..models.check_result import CheckResult
  from ..models.custom_metric_result import CustomMetricResult
  from ..models.run_scenario_result import RunScenarioResult
  from ..models.run_status_bucket import RunStatusBucket





T = TypeVar("T", bound="ApiRunStatusResponse")



@_attrs_define
class ApiRunStatusResponse:
    """ Live state of the profile's current run. `IDLE` when nothing is running; a finished run reports `COMPLETED` with its
    final counters until the profile is started or stopped again. Final metrics and the verdict land in
    `/api/v1/history`.

        Attributes:
            profile_id (int | Unset):
            run_id (str | Unset): In-memory run id (matches `runId` on the history row); null when idle.
            status (ApiRunStatusResponseStatus | Unset):
            region (str | Unset): Dispatch region code; null when idle.
            elapsed_seconds (float | Unset): Seconds of the RPS curve played so far (paused time excluded).
            duration_seconds (float | Unset):
            requests_sent (int | Unset): Requests dispatched so far.
            response_code_counts (ApiRunStatusResponseResponseCodeCounts | Unset): HTTP status code → responses so far.
            current_rps (float | Unset): Achieved RPS in the most recent bucket; null before the first bucket.
            recent_buckets (list[RunStatusBucket] | Unset): Most recent 5-second buckets, oldest first (at most 12, i.e. one
                minute).
            script_ok (int | Unset): Response-script invocations that ran cleanly.
            script_errors (int | Unset): Response-script invocations that threw.
            refresh_ok (int | Unset): Init-script refreshes (`$refreshIn` timer or `$refreshOn` status) that swapped in new
                values.
            refresh_failed (int | Unset): Init-script refreshes that failed; the run kept its previous values.
            generator_saturated (bool | Unset): The load generator can't fire ticks at the configured rate (CPU-bound).
            downstream_saturated (bool | Unset): Target p99 latency is approaching the request timeout (the target is the
                bottleneck).
            flaky_dispatch (bool | Unset): A sustained share of dispatch batches are failing (agent or network).
            tags (list[str] | Unset):
            active_users (int | Unset): USERS-mode profiles: users currently looping. Null for RPS runs.
            target_users (int | Unset): USERS-mode profiles: users the curve asks for right now, after the plan's cap. Null
                for RPS runs.
            checks (list[CheckResult] | Unset): Pass/fail counts so far for each of the profile's checks; empty when it has
                none.
            end_reason (ApiRunStatusResponseEndReason | Unset): Once the run has ended: `COMPLETED`, or `ABORTED` when an
                `abortOnFail` threshold stopped it or its agents were lost before their `iterations` were done. Null while it
                runs.
            abort_reason (str | Unset): Why an aborted run stopped, e.g. `p95 was 812.4 ms (limit < 500 ms)`.
            custom_metrics (list[CustomMetricResult] | Unset): The response script's own metrics so far, by name; empty when
                it recorded none.
            iterations (int | Unset): The run's iteration limit; it ends once `requestsSent` reaches it, or at
                `durationSeconds` if that comes first. Null when it has none. In a test of several scenarios: the sum of their
                limits, null unless all have one.
            scenarios (list[RunScenarioResult] | Unset): Each scenario's own numbers so far, when the run is a test of
                several; the other fields are then the whole test's. Absent for any other run.
     """

    profile_id: int | Unset = UNSET
    run_id: str | Unset = UNSET
    status: ApiRunStatusResponseStatus | Unset = UNSET
    region: str | Unset = UNSET
    elapsed_seconds: float | Unset = UNSET
    duration_seconds: float | Unset = UNSET
    requests_sent: int | Unset = UNSET
    response_code_counts: ApiRunStatusResponseResponseCodeCounts | Unset = UNSET
    current_rps: float | Unset = UNSET
    recent_buckets: list[RunStatusBucket] | Unset = UNSET
    script_ok: int | Unset = UNSET
    script_errors: int | Unset = UNSET
    refresh_ok: int | Unset = UNSET
    refresh_failed: int | Unset = UNSET
    generator_saturated: bool | Unset = UNSET
    downstream_saturated: bool | Unset = UNSET
    flaky_dispatch: bool | Unset = UNSET
    tags: list[str] | Unset = UNSET
    active_users: int | Unset = UNSET
    target_users: int | Unset = UNSET
    checks: list[CheckResult] | Unset = UNSET
    end_reason: ApiRunStatusResponseEndReason | Unset = UNSET
    abort_reason: str | Unset = UNSET
    custom_metrics: list[CustomMetricResult] | Unset = UNSET
    iterations: int | Unset = UNSET
    scenarios: list[RunScenarioResult] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.api_run_status_response_response_code_counts import ApiRunStatusResponseResponseCodeCounts
        from ..models.check_result import CheckResult
        from ..models.custom_metric_result import CustomMetricResult
        from ..models.run_scenario_result import RunScenarioResult
        from ..models.run_status_bucket import RunStatusBucket
        profile_id = self.profile_id

        run_id = self.run_id

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status.value


        region = self.region

        elapsed_seconds = self.elapsed_seconds

        duration_seconds = self.duration_seconds

        requests_sent = self.requests_sent

        response_code_counts: dict[str, Any] | Unset = UNSET
        if not isinstance(self.response_code_counts, Unset):
            response_code_counts = self.response_code_counts.to_dict()

        current_rps = self.current_rps

        recent_buckets: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.recent_buckets, Unset):
            recent_buckets = []
            for recent_buckets_item_data in self.recent_buckets:
                recent_buckets_item = recent_buckets_item_data.to_dict()
                recent_buckets.append(recent_buckets_item)



        script_ok = self.script_ok

        script_errors = self.script_errors

        refresh_ok = self.refresh_ok

        refresh_failed = self.refresh_failed

        generator_saturated = self.generator_saturated

        downstream_saturated = self.downstream_saturated

        flaky_dispatch = self.flaky_dispatch

        tags: list[str] | Unset = UNSET
        if not isinstance(self.tags, Unset):
            tags = self.tags



        active_users = self.active_users

        target_users = self.target_users

        checks: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.checks, Unset):
            checks = []
            for checks_item_data in self.checks:
                checks_item = checks_item_data.to_dict()
                checks.append(checks_item)



        end_reason: str | Unset = UNSET
        if not isinstance(self.end_reason, Unset):
            end_reason = self.end_reason.value


        abort_reason = self.abort_reason

        custom_metrics: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.custom_metrics, Unset):
            custom_metrics = []
            for custom_metrics_item_data in self.custom_metrics:
                custom_metrics_item = custom_metrics_item_data.to_dict()
                custom_metrics.append(custom_metrics_item)



        iterations = self.iterations

        scenarios: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.scenarios, Unset):
            scenarios = []
            for scenarios_item_data in self.scenarios:
                scenarios_item = scenarios_item_data.to_dict()
                scenarios.append(scenarios_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if profile_id is not UNSET:
            field_dict["profileId"] = profile_id
        if run_id is not UNSET:
            field_dict["runId"] = run_id
        if status is not UNSET:
            field_dict["status"] = status
        if region is not UNSET:
            field_dict["region"] = region
        if elapsed_seconds is not UNSET:
            field_dict["elapsedSeconds"] = elapsed_seconds
        if duration_seconds is not UNSET:
            field_dict["durationSeconds"] = duration_seconds
        if requests_sent is not UNSET:
            field_dict["requestsSent"] = requests_sent
        if response_code_counts is not UNSET:
            field_dict["responseCodeCounts"] = response_code_counts
        if current_rps is not UNSET:
            field_dict["currentRps"] = current_rps
        if recent_buckets is not UNSET:
            field_dict["recentBuckets"] = recent_buckets
        if script_ok is not UNSET:
            field_dict["scriptOk"] = script_ok
        if script_errors is not UNSET:
            field_dict["scriptErrors"] = script_errors
        if refresh_ok is not UNSET:
            field_dict["refreshOk"] = refresh_ok
        if refresh_failed is not UNSET:
            field_dict["refreshFailed"] = refresh_failed
        if generator_saturated is not UNSET:
            field_dict["generatorSaturated"] = generator_saturated
        if downstream_saturated is not UNSET:
            field_dict["downstreamSaturated"] = downstream_saturated
        if flaky_dispatch is not UNSET:
            field_dict["flakyDispatch"] = flaky_dispatch
        if tags is not UNSET:
            field_dict["tags"] = tags
        if active_users is not UNSET:
            field_dict["activeUsers"] = active_users
        if target_users is not UNSET:
            field_dict["targetUsers"] = target_users
        if checks is not UNSET:
            field_dict["checks"] = checks
        if end_reason is not UNSET:
            field_dict["endReason"] = end_reason
        if abort_reason is not UNSET:
            field_dict["abortReason"] = abort_reason
        if custom_metrics is not UNSET:
            field_dict["customMetrics"] = custom_metrics
        if iterations is not UNSET:
            field_dict["iterations"] = iterations
        if scenarios is not UNSET:
            field_dict["scenarios"] = scenarios

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.api_run_status_response_response_code_counts import ApiRunStatusResponseResponseCodeCounts
        from ..models.check_result import CheckResult
        from ..models.custom_metric_result import CustomMetricResult
        from ..models.run_scenario_result import RunScenarioResult
        from ..models.run_status_bucket import RunStatusBucket
        d = dict(src_dict)
        profile_id = d.pop("profileId", UNSET)

        run_id = d.pop("runId", UNSET)

        _status = d.pop("status", UNSET)
        status: ApiRunStatusResponseStatus | Unset
        if _status is None or isinstance(_status, Unset):
            status = UNSET
        else:
            status = ApiRunStatusResponseStatus(_status)




        region = d.pop("region", UNSET)

        elapsed_seconds = d.pop("elapsedSeconds", UNSET)

        duration_seconds = d.pop("durationSeconds", UNSET)

        requests_sent = d.pop("requestsSent", UNSET)

        _response_code_counts = d.pop("responseCodeCounts", UNSET)
        response_code_counts: ApiRunStatusResponseResponseCodeCounts | Unset
        if _response_code_counts is None or isinstance(_response_code_counts, Unset):
            response_code_counts = UNSET
        else:
            response_code_counts = ApiRunStatusResponseResponseCodeCounts.from_dict(_response_code_counts)




        current_rps = d.pop("currentRps", UNSET)

        _recent_buckets = d.pop("recentBuckets", UNSET)
        recent_buckets: list[RunStatusBucket] | Unset = UNSET
        if _recent_buckets is not None and _recent_buckets is not UNSET:
            recent_buckets = []
            for recent_buckets_item_data in _recent_buckets:
                recent_buckets_item = RunStatusBucket.from_dict(recent_buckets_item_data)



                recent_buckets.append(recent_buckets_item)


        script_ok = d.pop("scriptOk", UNSET)

        script_errors = d.pop("scriptErrors", UNSET)

        refresh_ok = d.pop("refreshOk", UNSET)

        refresh_failed = d.pop("refreshFailed", UNSET)

        generator_saturated = d.pop("generatorSaturated", UNSET)

        downstream_saturated = d.pop("downstreamSaturated", UNSET)

        flaky_dispatch = d.pop("flakyDispatch", UNSET)

        tags = cast(list[str], d.pop("tags", UNSET))


        active_users = d.pop("activeUsers", UNSET)

        target_users = d.pop("targetUsers", UNSET)

        _checks = d.pop("checks", UNSET)
        checks: list[CheckResult] | Unset = UNSET
        if _checks is not None and _checks is not UNSET:
            checks = []
            for checks_item_data in _checks:
                checks_item = CheckResult.from_dict(checks_item_data)



                checks.append(checks_item)


        _end_reason = d.pop("endReason", UNSET)
        end_reason: ApiRunStatusResponseEndReason | Unset
        if _end_reason is None or isinstance(_end_reason, Unset):
            end_reason = UNSET
        else:
            end_reason = ApiRunStatusResponseEndReason(_end_reason)




        abort_reason = d.pop("abortReason", UNSET)

        _custom_metrics = d.pop("customMetrics", UNSET)
        custom_metrics: list[CustomMetricResult] | Unset = UNSET
        if _custom_metrics is not None and _custom_metrics is not UNSET:
            custom_metrics = []
            for custom_metrics_item_data in _custom_metrics:
                custom_metrics_item = CustomMetricResult.from_dict(custom_metrics_item_data)



                custom_metrics.append(custom_metrics_item)


        iterations = d.pop("iterations", UNSET)

        _scenarios = d.pop("scenarios", UNSET)
        scenarios: list[RunScenarioResult] | Unset = UNSET
        if _scenarios is not None and _scenarios is not UNSET:
            scenarios = []
            for scenarios_item_data in _scenarios:
                scenarios_item = RunScenarioResult.from_dict(scenarios_item_data)



                scenarios.append(scenarios_item)


        api_run_status_response = cls(
            profile_id=profile_id,
            run_id=run_id,
            status=status,
            region=region,
            elapsed_seconds=elapsed_seconds,
            duration_seconds=duration_seconds,
            requests_sent=requests_sent,
            response_code_counts=response_code_counts,
            current_rps=current_rps,
            recent_buckets=recent_buckets,
            script_ok=script_ok,
            script_errors=script_errors,
            refresh_ok=refresh_ok,
            refresh_failed=refresh_failed,
            generator_saturated=generator_saturated,
            downstream_saturated=downstream_saturated,
            flaky_dispatch=flaky_dispatch,
            tags=tags,
            active_users=active_users,
            target_users=target_users,
            checks=checks,
            end_reason=end_reason,
            abort_reason=abort_reason,
            custom_metrics=custom_metrics,
            iterations=iterations,
            scenarios=scenarios,
        )


        api_run_status_response.additional_properties = d
        return api_run_status_response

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
