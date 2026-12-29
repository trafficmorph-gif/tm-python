from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.api_profile_request_interpolation_mode import ApiProfileRequestInterpolationMode
from ..models.api_profile_request_load_model import ApiProfileRequestLoadModel
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.body_spec import BodySpec
  from ..models.check_rule import CheckRule
  from ..models.http_options import HttpOptions
  from ..models.profile_scenario import ProfileScenario
  from ..models.run_threshold import RunThreshold
  from ..models.schedule_block import ScheduleBlock
  from ..models.traffic_profile_point_request import TrafficProfilePointRequest





T = TypeVar("T", bound="ApiProfileRequest")



@_attrs_define
class ApiProfileRequest:
    """ Create or update payload for a traffic profile. The `points` array defines the RPS curve (one or more (x,y)
    coordinates where x is seconds since run-start and y is target RPS). The optional `schedule` block atomically
    creates or replaces an automated schedule alongside the profile.

        Attributes:
            name (str):
            duration (int):
            target_url (str):
            points (list[TrafficProfilePointRequest]):
            loop (bool | Unset):
            http_method (str | Unset):
            request_body (str | Unset):
            request_headers (str | Unset):
            response_script (str | Unset):
            init_script (str | Unset):
            cleanup_script (str | Unset):
            callback_url (str | Unset):
            auto_alert_enabled (bool | Unset):
            auto_alert_min_severity (str | Unset):
            auto_alert_cooldown_minutes (int | Unset):
            auto_alert_recipients (list[str] | Unset):
            variables_set_ids (list[int] | Unset): Attached variables-set ids; their CSV columns fill `$$column$$` macros.
                Null keeps the current attachments; `[]` detaches all.
            region (str | Unset): Default dispatch region code for the profile's runs — web UI, scheduled, and API runs that
                don't pick one (see `GET /api/v1/regions`). Null keeps the current value; `""` clears it (local).
            readiness_url (str | Unset): URL checked before a scheduled run fires; while it isn't ready the run is postponed
                (up to 15 minutes) or skipped. Null keeps the current value; `""` clears it.
            interpolation_mode (ApiProfileRequestInterpolationMode | Unset): How RPS is interpolated between curve points:
                `SPLINE` (smooth) or `LINEAR`. Null keeps the current mode (`SPLINE` for new profiles).
            load_model (ApiProfileRequestLoadModel | Unset): What the curve's y means: `RPS` (requests per second, sent
                regardless of response times) or `USERS` (concurrent users; each sends a request, waits for it and its follow-up
                chain, pauses for the think time, and repeats, so throughput follows from the target's speed). Users are capped
                by the account's max RPS. Null keeps the current model (`RPS` for new profiles).
            think_time_min_ms (int | Unset): USERS mode: shortest pause between a user's iterations, in ms (0-60000). Null
                keeps the current value (0 for new profiles).
            think_time_max_ms (int | Unset): USERS mode: longest pause between a user's iterations, in ms (0-60000); each
                pause is picked uniformly between the two. Null keeps the current value.
            iterations (int | Unset): Ends a run once it has done this many iterations (1-10000000), or at `duration` if
                that comes first; such a run doesn't `loop`. An iteration is one request with its redirects and follow-ups. `0`
                removes the limit; null keeps the current value (no limit for new profiles).
            scenarios (list[ProfileScenario] | Unset): Other saved profiles that run together with this one: each run is
                then a test of several scenarios, this profile's request and curve being the first. The test is one run: it
                takes one concurrent-run slot, runs in this profile's region and is stored in this profile's history, with the
                whole test's numbers and each scenario's. Each profile's `thresholds` judge its scenario; those of this profile
                with `scope: test` judge the whole. At most 7. Such a run doesn't `loop`. Null keeps the current scenarios; `[]`
                removes them.
            thresholds (list[RunThreshold] | Unset): Pass/fail criteria checked when a run ends, e.g.
                `[{"metric":"p95","op":"<","value":200}]`. Up to 20. A run that breaks any of them gets `thresholdStatus: FAIL`
                in its history, and `tm runs start --wait` exits 99. Null keeps the current thresholds; `[]` removes them.
            checks (list[CheckRule] | Unset): Response checks: assertions counted pass/fail on every response of a step (see
                `CheckRule`). Up to 20. Runs report pass rates live and in history, and a `checks` threshold gates on them. Null
                keeps the current checks; `[]` removes them.
            http_options (HttpOptions | Unset): HTTP client options for the profile's requests. Omit a field for the
                default.
            body (BodySpec | Unset): How the request body is built. Omit it, or `{"mode": "raw"}`, to send `payload` as is.
            schedule (ScheduleBlock | Unset):
     """

    name: str
    duration: int
    target_url: str
    points: list[TrafficProfilePointRequest]
    loop: bool | Unset = UNSET
    http_method: str | Unset = UNSET
    request_body: str | Unset = UNSET
    request_headers: str | Unset = UNSET
    response_script: str | Unset = UNSET
    init_script: str | Unset = UNSET
    cleanup_script: str | Unset = UNSET
    callback_url: str | Unset = UNSET
    auto_alert_enabled: bool | Unset = UNSET
    auto_alert_min_severity: str | Unset = UNSET
    auto_alert_cooldown_minutes: int | Unset = UNSET
    auto_alert_recipients: list[str] | Unset = UNSET
    variables_set_ids: list[int] | Unset = UNSET
    region: str | Unset = UNSET
    readiness_url: str | Unset = UNSET
    interpolation_mode: ApiProfileRequestInterpolationMode | Unset = UNSET
    load_model: ApiProfileRequestLoadModel | Unset = UNSET
    think_time_min_ms: int | Unset = UNSET
    think_time_max_ms: int | Unset = UNSET
    iterations: int | Unset = UNSET
    scenarios: list[ProfileScenario] | Unset = UNSET
    thresholds: list[RunThreshold] | Unset = UNSET
    checks: list[CheckRule] | Unset = UNSET
    http_options: HttpOptions | Unset = UNSET
    body: BodySpec | Unset = UNSET
    schedule: ScheduleBlock | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.body_spec import BodySpec
        from ..models.check_rule import CheckRule
        from ..models.http_options import HttpOptions
        from ..models.profile_scenario import ProfileScenario
        from ..models.run_threshold import RunThreshold
        from ..models.schedule_block import ScheduleBlock
        from ..models.traffic_profile_point_request import TrafficProfilePointRequest
        name = self.name

        duration = self.duration

        target_url = self.target_url

        points = []
        for points_item_data in self.points:
            points_item = points_item_data.to_dict()
            points.append(points_item)



        loop = self.loop

        http_method = self.http_method

        request_body = self.request_body

        request_headers = self.request_headers

        response_script = self.response_script

        init_script = self.init_script

        cleanup_script = self.cleanup_script

        callback_url = self.callback_url

        auto_alert_enabled = self.auto_alert_enabled

        auto_alert_min_severity = self.auto_alert_min_severity

        auto_alert_cooldown_minutes = self.auto_alert_cooldown_minutes

        auto_alert_recipients: list[str] | Unset = UNSET
        if not isinstance(self.auto_alert_recipients, Unset):
            auto_alert_recipients = self.auto_alert_recipients



        variables_set_ids: list[int] | Unset = UNSET
        if not isinstance(self.variables_set_ids, Unset):
            variables_set_ids = self.variables_set_ids



        region = self.region

        readiness_url = self.readiness_url

        interpolation_mode: str | Unset = UNSET
        if not isinstance(self.interpolation_mode, Unset):
            interpolation_mode = self.interpolation_mode.value


        load_model: str | Unset = UNSET
        if not isinstance(self.load_model, Unset):
            load_model = self.load_model.value


        think_time_min_ms = self.think_time_min_ms

        think_time_max_ms = self.think_time_max_ms

        iterations = self.iterations

        scenarios: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.scenarios, Unset):
            scenarios = []
            for scenarios_item_data in self.scenarios:
                scenarios_item = scenarios_item_data.to_dict()
                scenarios.append(scenarios_item)



        thresholds: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.thresholds, Unset):
            thresholds = []
            for thresholds_item_data in self.thresholds:
                thresholds_item = thresholds_item_data.to_dict()
                thresholds.append(thresholds_item)



        checks: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.checks, Unset):
            checks = []
            for checks_item_data in self.checks:
                checks_item = checks_item_data.to_dict()
                checks.append(checks_item)



        http_options: dict[str, Any] | Unset = UNSET
        if not isinstance(self.http_options, Unset):
            http_options = self.http_options.to_dict()

        body: dict[str, Any] | Unset = UNSET
        if not isinstance(self.body, Unset):
            body = self.body.to_dict()

        schedule: dict[str, Any] | Unset = UNSET
        if not isinstance(self.schedule, Unset):
            schedule = self.schedule.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "name": name,
            "duration": duration,
            "targetUrl": target_url,
            "points": points,
        })
        if loop is not UNSET:
            field_dict["loop"] = loop
        if http_method is not UNSET:
            field_dict["httpMethod"] = http_method
        if request_body is not UNSET:
            field_dict["requestBody"] = request_body
        if request_headers is not UNSET:
            field_dict["requestHeaders"] = request_headers
        if response_script is not UNSET:
            field_dict["responseScript"] = response_script
        if init_script is not UNSET:
            field_dict["initScript"] = init_script
        if cleanup_script is not UNSET:
            field_dict["cleanupScript"] = cleanup_script
        if callback_url is not UNSET:
            field_dict["callbackUrl"] = callback_url
        if auto_alert_enabled is not UNSET:
            field_dict["autoAlertEnabled"] = auto_alert_enabled
        if auto_alert_min_severity is not UNSET:
            field_dict["autoAlertMinSeverity"] = auto_alert_min_severity
        if auto_alert_cooldown_minutes is not UNSET:
            field_dict["autoAlertCooldownMinutes"] = auto_alert_cooldown_minutes
        if auto_alert_recipients is not UNSET:
            field_dict["autoAlertRecipients"] = auto_alert_recipients
        if variables_set_ids is not UNSET:
            field_dict["variablesSetIds"] = variables_set_ids
        if region is not UNSET:
            field_dict["region"] = region
        if readiness_url is not UNSET:
            field_dict["readinessUrl"] = readiness_url
        if interpolation_mode is not UNSET:
            field_dict["interpolationMode"] = interpolation_mode
        if load_model is not UNSET:
            field_dict["loadModel"] = load_model
        if think_time_min_ms is not UNSET:
            field_dict["thinkTimeMinMs"] = think_time_min_ms
        if think_time_max_ms is not UNSET:
            field_dict["thinkTimeMaxMs"] = think_time_max_ms
        if iterations is not UNSET:
            field_dict["iterations"] = iterations
        if scenarios is not UNSET:
            field_dict["scenarios"] = scenarios
        if thresholds is not UNSET:
            field_dict["thresholds"] = thresholds
        if checks is not UNSET:
            field_dict["checks"] = checks
        if http_options is not UNSET:
            field_dict["httpOptions"] = http_options
        if body is not UNSET:
            field_dict["body"] = body
        if schedule is not UNSET:
            field_dict["schedule"] = schedule

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.body_spec import BodySpec
        from ..models.check_rule import CheckRule
        from ..models.http_options import HttpOptions
        from ..models.profile_scenario import ProfileScenario
        from ..models.run_threshold import RunThreshold
        from ..models.schedule_block import ScheduleBlock
        from ..models.traffic_profile_point_request import TrafficProfilePointRequest
        d = dict(src_dict)
        name = d.pop("name")

        duration = d.pop("duration")

        target_url = d.pop("targetUrl")

        points = []
        _points = d.pop("points")
        for points_item_data in (_points):
            points_item = TrafficProfilePointRequest.from_dict(points_item_data)



            points.append(points_item)


        loop = d.pop("loop", UNSET)

        http_method = d.pop("httpMethod", UNSET)

        request_body = d.pop("requestBody", UNSET)

        request_headers = d.pop("requestHeaders", UNSET)

        response_script = d.pop("responseScript", UNSET)

        init_script = d.pop("initScript", UNSET)

        cleanup_script = d.pop("cleanupScript", UNSET)

        callback_url = d.pop("callbackUrl", UNSET)

        auto_alert_enabled = d.pop("autoAlertEnabled", UNSET)

        auto_alert_min_severity = d.pop("autoAlertMinSeverity", UNSET)

        auto_alert_cooldown_minutes = d.pop("autoAlertCooldownMinutes", UNSET)

        auto_alert_recipients = cast(list[str], d.pop("autoAlertRecipients", UNSET))


        variables_set_ids = cast(list[int], d.pop("variablesSetIds", UNSET))


        region = d.pop("region", UNSET)

        readiness_url = d.pop("readinessUrl", UNSET)

        _interpolation_mode = d.pop("interpolationMode", UNSET)
        interpolation_mode: ApiProfileRequestInterpolationMode | Unset
        if _interpolation_mode is None or isinstance(_interpolation_mode, Unset):
            interpolation_mode = UNSET
        else:
            interpolation_mode = ApiProfileRequestInterpolationMode(_interpolation_mode)




        _load_model = d.pop("loadModel", UNSET)
        load_model: ApiProfileRequestLoadModel | Unset
        if _load_model is None or isinstance(_load_model, Unset):
            load_model = UNSET
        else:
            load_model = ApiProfileRequestLoadModel(_load_model)




        think_time_min_ms = d.pop("thinkTimeMinMs", UNSET)

        think_time_max_ms = d.pop("thinkTimeMaxMs", UNSET)

        iterations = d.pop("iterations", UNSET)

        _scenarios = d.pop("scenarios", UNSET)
        scenarios: list[ProfileScenario] | Unset = UNSET
        if _scenarios is not None and _scenarios is not UNSET:
            scenarios = []
            for scenarios_item_data in _scenarios:
                scenarios_item = ProfileScenario.from_dict(scenarios_item_data)



                scenarios.append(scenarios_item)


        _thresholds = d.pop("thresholds", UNSET)
        thresholds: list[RunThreshold] | Unset = UNSET
        if _thresholds is not None and _thresholds is not UNSET:
            thresholds = []
            for thresholds_item_data in _thresholds:
                thresholds_item = RunThreshold.from_dict(thresholds_item_data)



                thresholds.append(thresholds_item)


        _checks = d.pop("checks", UNSET)
        checks: list[CheckRule] | Unset = UNSET
        if _checks is not None and _checks is not UNSET:
            checks = []
            for checks_item_data in _checks:
                checks_item = CheckRule.from_dict(checks_item_data)



                checks.append(checks_item)


        _http_options = d.pop("httpOptions", UNSET)
        http_options: HttpOptions | Unset
        if _http_options is None or isinstance(_http_options, Unset):
            http_options = UNSET
        else:
            http_options = HttpOptions.from_dict(_http_options)




        _body = d.pop("body", UNSET)
        body: BodySpec | Unset
        if _body is None or isinstance(_body, Unset):
            body = UNSET
        else:
            body = BodySpec.from_dict(_body)




        _schedule = d.pop("schedule", UNSET)
        schedule: ScheduleBlock | Unset
        if _schedule is None or isinstance(_schedule, Unset):
            schedule = UNSET
        else:
            schedule = ScheduleBlock.from_dict(_schedule)




        api_profile_request = cls(
            name=name,
            duration=duration,
            target_url=target_url,
            points=points,
            loop=loop,
            http_method=http_method,
            request_body=request_body,
            request_headers=request_headers,
            response_script=response_script,
            init_script=init_script,
            cleanup_script=cleanup_script,
            callback_url=callback_url,
            auto_alert_enabled=auto_alert_enabled,
            auto_alert_min_severity=auto_alert_min_severity,
            auto_alert_cooldown_minutes=auto_alert_cooldown_minutes,
            auto_alert_recipients=auto_alert_recipients,
            variables_set_ids=variables_set_ids,
            region=region,
            readiness_url=readiness_url,
            interpolation_mode=interpolation_mode,
            load_model=load_model,
            think_time_min_ms=think_time_min_ms,
            think_time_max_ms=think_time_max_ms,
            iterations=iterations,
            scenarios=scenarios,
            thresholds=thresholds,
            checks=checks,
            http_options=http_options,
            body=body,
            schedule=schedule,
        )


        api_profile_request.additional_properties = d
        return api_profile_request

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
