from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.run_scenario_result_end_reason import RunScenarioResultEndReason
from ..models.run_scenario_result_load_model import RunScenarioResultLoadModel
from ..models.run_scenario_result_status import RunScenarioResultStatus
from ..models.run_scenario_result_threshold_status import RunScenarioResultThresholdStatus
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.run_scenario_result_latency_quantiles import RunScenarioResultLatencyQuantiles
  from ..models.run_scenario_result_latency_series_item import RunScenarioResultLatencySeriesItem
  from ..models.run_scenario_result_response_codes import RunScenarioResultResponseCodes
  from ..models.run_scenario_result_rps_series_item import RunScenarioResultRpsSeriesItem
  from ..models.run_scenario_result_users_series_item import RunScenarioResultUsersSeriesItem





T = TypeVar("T", bound="RunScenarioResult")



@_attrs_define
class RunScenarioResult:
    """ One scenario's own numbers in a test of several scenarios.

        Attributes:
            name (str | Unset): The scenario's name, unique in the test. The first is the profile's own.
            profile_id (int | Unset): The profile the scenario ran.
            start_delay_seconds (int | Unset): Seconds after the test's start at which it started.
            status (RunScenarioResultStatus | Unset): `WAITING` until its start delay is over, then `RUNNING` or `PAUSED`,
                then `COMPLETED`.
            http_method (str | Unset):
            target_url (str | Unset):
            load_model (RunScenarioResultLoadModel | Unset):
            iterations (int | Unset): Its iteration limit; absent when it has none.
            elapsed_seconds (float | Unset): Seconds it has run, without its start delay.
            duration_seconds (float | Unset): Seconds it runs at most.
            total_requests (int | Unset):
            total_errors (int | Unset): Responses other than 2xx, and requests without one.
            avg_rps (float | Unset):
            peak_rps (float | Unset):
            response_codes (RunScenarioResultResponseCodes | Unset):
            latency_quantiles (RunScenarioResultLatencyQuantiles | Unset): `p50`, `p75`, `p95` and `p99` in ms; empty
                without measured responses.
            active_users (int | Unset): USERS mode: users active now. Only while the test runs.
            end_reason (RunScenarioResultEndReason | Unset): How it ended: `COMPLETED` or `ABORTED`. Absent while it runs.
            abort_reason (str | Unset): Why it was aborted.
            threshold_status (RunScenarioResultThresholdStatus | Unset): Whether its own thresholds passed: `PASS` or
                `FAIL`. Absent while the test runs, and when it has none.
            rps_series (list[RunScenarioResultRpsSeriesItem] | Unset): Requests per second over the test's time, as the
                run's `rpsSeries`. Only in a finished run's details.
            latency_series (list[RunScenarioResultLatencySeriesItem] | Unset): Latency percentiles over the test's time, as
                the run's `latencySeries`. Only in a finished run's details.
            users_series (list[RunScenarioResultUsersSeriesItem] | Unset): USERS mode: average users over the test's time.
                Only in a finished run's details.
     """

    name: str | Unset = UNSET
    profile_id: int | Unset = UNSET
    start_delay_seconds: int | Unset = UNSET
    status: RunScenarioResultStatus | Unset = UNSET
    http_method: str | Unset = UNSET
    target_url: str | Unset = UNSET
    load_model: RunScenarioResultLoadModel | Unset = UNSET
    iterations: int | Unset = UNSET
    elapsed_seconds: float | Unset = UNSET
    duration_seconds: float | Unset = UNSET
    total_requests: int | Unset = UNSET
    total_errors: int | Unset = UNSET
    avg_rps: float | Unset = UNSET
    peak_rps: float | Unset = UNSET
    response_codes: RunScenarioResultResponseCodes | Unset = UNSET
    latency_quantiles: RunScenarioResultLatencyQuantiles | Unset = UNSET
    active_users: int | Unset = UNSET
    end_reason: RunScenarioResultEndReason | Unset = UNSET
    abort_reason: str | Unset = UNSET
    threshold_status: RunScenarioResultThresholdStatus | Unset = UNSET
    rps_series: list[RunScenarioResultRpsSeriesItem] | Unset = UNSET
    latency_series: list[RunScenarioResultLatencySeriesItem] | Unset = UNSET
    users_series: list[RunScenarioResultUsersSeriesItem] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.run_scenario_result_latency_quantiles import RunScenarioResultLatencyQuantiles
        from ..models.run_scenario_result_latency_series_item import RunScenarioResultLatencySeriesItem
        from ..models.run_scenario_result_response_codes import RunScenarioResultResponseCodes
        from ..models.run_scenario_result_rps_series_item import RunScenarioResultRpsSeriesItem
        from ..models.run_scenario_result_users_series_item import RunScenarioResultUsersSeriesItem
        name = self.name

        profile_id = self.profile_id

        start_delay_seconds = self.start_delay_seconds

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status.value


        http_method = self.http_method

        target_url = self.target_url

        load_model: str | Unset = UNSET
        if not isinstance(self.load_model, Unset):
            load_model = self.load_model.value


        iterations = self.iterations

        elapsed_seconds = self.elapsed_seconds

        duration_seconds = self.duration_seconds

        total_requests = self.total_requests

        total_errors = self.total_errors

        avg_rps = self.avg_rps

        peak_rps = self.peak_rps

        response_codes: dict[str, Any] | Unset = UNSET
        if not isinstance(self.response_codes, Unset):
            response_codes = self.response_codes.to_dict()

        latency_quantiles: dict[str, Any] | Unset = UNSET
        if not isinstance(self.latency_quantiles, Unset):
            latency_quantiles = self.latency_quantiles.to_dict()

        active_users = self.active_users

        end_reason: str | Unset = UNSET
        if not isinstance(self.end_reason, Unset):
            end_reason = self.end_reason.value


        abort_reason = self.abort_reason

        threshold_status: str | Unset = UNSET
        if not isinstance(self.threshold_status, Unset):
            threshold_status = self.threshold_status.value


        rps_series: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.rps_series, Unset):
            rps_series = []
            for rps_series_item_data in self.rps_series:
                rps_series_item = rps_series_item_data.to_dict()
                rps_series.append(rps_series_item)



        latency_series: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.latency_series, Unset):
            latency_series = []
            for latency_series_item_data in self.latency_series:
                latency_series_item = latency_series_item_data.to_dict()
                latency_series.append(latency_series_item)



        users_series: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.users_series, Unset):
            users_series = []
            for users_series_item_data in self.users_series:
                users_series_item = users_series_item_data.to_dict()
                users_series.append(users_series_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if name is not UNSET:
            field_dict["name"] = name
        if profile_id is not UNSET:
            field_dict["profileId"] = profile_id
        if start_delay_seconds is not UNSET:
            field_dict["startDelaySeconds"] = start_delay_seconds
        if status is not UNSET:
            field_dict["status"] = status
        if http_method is not UNSET:
            field_dict["httpMethod"] = http_method
        if target_url is not UNSET:
            field_dict["targetUrl"] = target_url
        if load_model is not UNSET:
            field_dict["loadModel"] = load_model
        if iterations is not UNSET:
            field_dict["iterations"] = iterations
        if elapsed_seconds is not UNSET:
            field_dict["elapsedSeconds"] = elapsed_seconds
        if duration_seconds is not UNSET:
            field_dict["durationSeconds"] = duration_seconds
        if total_requests is not UNSET:
            field_dict["totalRequests"] = total_requests
        if total_errors is not UNSET:
            field_dict["totalErrors"] = total_errors
        if avg_rps is not UNSET:
            field_dict["avgRps"] = avg_rps
        if peak_rps is not UNSET:
            field_dict["peakRps"] = peak_rps
        if response_codes is not UNSET:
            field_dict["responseCodes"] = response_codes
        if latency_quantiles is not UNSET:
            field_dict["latencyQuantiles"] = latency_quantiles
        if active_users is not UNSET:
            field_dict["activeUsers"] = active_users
        if end_reason is not UNSET:
            field_dict["endReason"] = end_reason
        if abort_reason is not UNSET:
            field_dict["abortReason"] = abort_reason
        if threshold_status is not UNSET:
            field_dict["thresholdStatus"] = threshold_status
        if rps_series is not UNSET:
            field_dict["rpsSeries"] = rps_series
        if latency_series is not UNSET:
            field_dict["latencySeries"] = latency_series
        if users_series is not UNSET:
            field_dict["usersSeries"] = users_series

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.run_scenario_result_latency_quantiles import RunScenarioResultLatencyQuantiles
        from ..models.run_scenario_result_latency_series_item import RunScenarioResultLatencySeriesItem
        from ..models.run_scenario_result_response_codes import RunScenarioResultResponseCodes
        from ..models.run_scenario_result_rps_series_item import RunScenarioResultRpsSeriesItem
        from ..models.run_scenario_result_users_series_item import RunScenarioResultUsersSeriesItem
        d = dict(src_dict)
        name = d.pop("name", UNSET)

        profile_id = d.pop("profileId", UNSET)

        start_delay_seconds = d.pop("startDelaySeconds", UNSET)

        _status = d.pop("status", UNSET)
        status: RunScenarioResultStatus | Unset
        if _status is None or isinstance(_status, Unset):
            status = UNSET
        else:
            status = RunScenarioResultStatus(_status)




        http_method = d.pop("httpMethod", UNSET)

        target_url = d.pop("targetUrl", UNSET)

        _load_model = d.pop("loadModel", UNSET)
        load_model: RunScenarioResultLoadModel | Unset
        if _load_model is None or isinstance(_load_model, Unset):
            load_model = UNSET
        else:
            load_model = RunScenarioResultLoadModel(_load_model)




        iterations = d.pop("iterations", UNSET)

        elapsed_seconds = d.pop("elapsedSeconds", UNSET)

        duration_seconds = d.pop("durationSeconds", UNSET)

        total_requests = d.pop("totalRequests", UNSET)

        total_errors = d.pop("totalErrors", UNSET)

        avg_rps = d.pop("avgRps", UNSET)

        peak_rps = d.pop("peakRps", UNSET)

        _response_codes = d.pop("responseCodes", UNSET)
        response_codes: RunScenarioResultResponseCodes | Unset
        if _response_codes is None or isinstance(_response_codes, Unset):
            response_codes = UNSET
        else:
            response_codes = RunScenarioResultResponseCodes.from_dict(_response_codes)




        _latency_quantiles = d.pop("latencyQuantiles", UNSET)
        latency_quantiles: RunScenarioResultLatencyQuantiles | Unset
        if _latency_quantiles is None or isinstance(_latency_quantiles, Unset):
            latency_quantiles = UNSET
        else:
            latency_quantiles = RunScenarioResultLatencyQuantiles.from_dict(_latency_quantiles)




        active_users = d.pop("activeUsers", UNSET)

        _end_reason = d.pop("endReason", UNSET)
        end_reason: RunScenarioResultEndReason | Unset
        if _end_reason is None or isinstance(_end_reason, Unset):
            end_reason = UNSET
        else:
            end_reason = RunScenarioResultEndReason(_end_reason)




        abort_reason = d.pop("abortReason", UNSET)

        _threshold_status = d.pop("thresholdStatus", UNSET)
        threshold_status: RunScenarioResultThresholdStatus | Unset
        if _threshold_status is None or isinstance(_threshold_status, Unset):
            threshold_status = UNSET
        else:
            threshold_status = RunScenarioResultThresholdStatus(_threshold_status)




        _rps_series = d.pop("rpsSeries", UNSET)
        rps_series: list[RunScenarioResultRpsSeriesItem] | Unset = UNSET
        if _rps_series is not None and _rps_series is not UNSET:
            rps_series = []
            for rps_series_item_data in _rps_series:
                rps_series_item = RunScenarioResultRpsSeriesItem.from_dict(rps_series_item_data)



                rps_series.append(rps_series_item)


        _latency_series = d.pop("latencySeries", UNSET)
        latency_series: list[RunScenarioResultLatencySeriesItem] | Unset = UNSET
        if _latency_series is not None and _latency_series is not UNSET:
            latency_series = []
            for latency_series_item_data in _latency_series:
                latency_series_item = RunScenarioResultLatencySeriesItem.from_dict(latency_series_item_data)



                latency_series.append(latency_series_item)


        _users_series = d.pop("usersSeries", UNSET)
        users_series: list[RunScenarioResultUsersSeriesItem] | Unset = UNSET
        if _users_series is not None and _users_series is not UNSET:
            users_series = []
            for users_series_item_data in _users_series:
                users_series_item = RunScenarioResultUsersSeriesItem.from_dict(users_series_item_data)



                users_series.append(users_series_item)


        run_scenario_result = cls(
            name=name,
            profile_id=profile_id,
            start_delay_seconds=start_delay_seconds,
            status=status,
            http_method=http_method,
            target_url=target_url,
            load_model=load_model,
            iterations=iterations,
            elapsed_seconds=elapsed_seconds,
            duration_seconds=duration_seconds,
            total_requests=total_requests,
            total_errors=total_errors,
            avg_rps=avg_rps,
            peak_rps=peak_rps,
            response_codes=response_codes,
            latency_quantiles=latency_quantiles,
            active_users=active_users,
            end_reason=end_reason,
            abort_reason=abort_reason,
            threshold_status=threshold_status,
            rps_series=rps_series,
            latency_series=latency_series,
            users_series=users_series,
        )


        run_scenario_result.additional_properties = d
        return run_scenario_result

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
