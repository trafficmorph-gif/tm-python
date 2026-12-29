from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from dateutil.parser import isoparse
from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.body_spec import BodySpec
  from ..models.check_rule import CheckRule
  from ..models.client_certificate_info import ClientCertificateInfo
  from ..models.http_auth_info import HttpAuthInfo
  from ..models.http_options import HttpOptions
  from ..models.profile_file_info import ProfileFileInfo
  from ..models.profile_scenario import ProfileScenario
  from ..models.run_threshold import RunThreshold
  from ..models.scheduled_run_response import ScheduledRunResponse
  from ..models.traffic_profile_point_response import TrafficProfilePointResponse





T = TypeVar("T", bound="ApiProfileResponse")



@_attrs_define
class ApiProfileResponse:
    """ Full profile view: stored configuration + attached schedule (when present) + the current run status (`idle` /
    `running` / `paused`). Returned from create / get / update calls so the client never needs follow-up roundtrips to
    fetch related state.

        Attributes:
            id (int | Unset):
            name (str | Unset):
            duration (int | Unset):
            loop (bool | Unset):
            target_url (str | Unset):
            http_method (str | Unset):
            request_body (str | Unset):
            request_headers (str | Unset):
            points (list[TrafficProfilePointResponse] | Unset):
            response_script (str | Unset):
            init_script (str | Unset):
            cleanup_script (str | Unset):
            callback_url (str | Unset):
            callback_secret (str | Unset):
            auto_alert_enabled (bool | Unset):
            auto_alert_min_severity (str | Unset):
            auto_alert_cooldown_minutes (int | Unset):
            auto_alert_recipients (list[str] | Unset):
            variables_set_ids (list[int] | Unset):
            region (str | Unset):
            readiness_url (str | Unset):
            interpolation_mode (str | Unset):
            load_model (str | Unset):
            think_time_min_ms (int | Unset):
            think_time_max_ms (int | Unset):
            iterations (int | Unset):
            scenarios (list[ProfileScenario] | Unset):
            thresholds (list[RunThreshold] | Unset):
            checks (list[CheckRule] | Unset):
            http_options (HttpOptions | Unset): HTTP client options for the profile's requests. Omit a field for the
                default.
            client_certificate (ClientCertificateInfo | Unset): The profile's client certificate for mutual TLS: which one
                it is, never the key.
            http_auth (HttpAuthInfo | Unset): The profile's HTTP auth: its type only, never the credentials.
            body (BodySpec | Unset): How the request body is built. Omit it, or `{"mode": "raw"}`, to send `payload` as is.
            files (list[ProfileFileInfo] | Unset):
            created_at (datetime.datetime | Unset):
            schedule (ScheduledRunResponse | Unset):
            status (str | Unset):
     """

    id: int | Unset = UNSET
    name: str | Unset = UNSET
    duration: int | Unset = UNSET
    loop: bool | Unset = UNSET
    target_url: str | Unset = UNSET
    http_method: str | Unset = UNSET
    request_body: str | Unset = UNSET
    request_headers: str | Unset = UNSET
    points: list[TrafficProfilePointResponse] | Unset = UNSET
    response_script: str | Unset = UNSET
    init_script: str | Unset = UNSET
    cleanup_script: str | Unset = UNSET
    callback_url: str | Unset = UNSET
    callback_secret: str | Unset = UNSET
    auto_alert_enabled: bool | Unset = UNSET
    auto_alert_min_severity: str | Unset = UNSET
    auto_alert_cooldown_minutes: int | Unset = UNSET
    auto_alert_recipients: list[str] | Unset = UNSET
    variables_set_ids: list[int] | Unset = UNSET
    region: str | Unset = UNSET
    readiness_url: str | Unset = UNSET
    interpolation_mode: str | Unset = UNSET
    load_model: str | Unset = UNSET
    think_time_min_ms: int | Unset = UNSET
    think_time_max_ms: int | Unset = UNSET
    iterations: int | Unset = UNSET
    scenarios: list[ProfileScenario] | Unset = UNSET
    thresholds: list[RunThreshold] | Unset = UNSET
    checks: list[CheckRule] | Unset = UNSET
    http_options: HttpOptions | Unset = UNSET
    client_certificate: ClientCertificateInfo | Unset = UNSET
    http_auth: HttpAuthInfo | Unset = UNSET
    body: BodySpec | Unset = UNSET
    files: list[ProfileFileInfo] | Unset = UNSET
    created_at: datetime.datetime | Unset = UNSET
    schedule: ScheduledRunResponse | Unset = UNSET
    status: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.body_spec import BodySpec
        from ..models.check_rule import CheckRule
        from ..models.client_certificate_info import ClientCertificateInfo
        from ..models.http_auth_info import HttpAuthInfo
        from ..models.http_options import HttpOptions
        from ..models.profile_file_info import ProfileFileInfo
        from ..models.profile_scenario import ProfileScenario
        from ..models.run_threshold import RunThreshold
        from ..models.scheduled_run_response import ScheduledRunResponse
        from ..models.traffic_profile_point_response import TrafficProfilePointResponse
        id = self.id

        name = self.name

        duration = self.duration

        loop = self.loop

        target_url = self.target_url

        http_method = self.http_method

        request_body = self.request_body

        request_headers = self.request_headers

        points: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.points, Unset):
            points = []
            for points_item_data in self.points:
                points_item = points_item_data.to_dict()
                points.append(points_item)



        response_script = self.response_script

        init_script = self.init_script

        cleanup_script = self.cleanup_script

        callback_url = self.callback_url

        callback_secret = self.callback_secret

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

        interpolation_mode = self.interpolation_mode

        load_model = self.load_model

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

        client_certificate: dict[str, Any] | Unset = UNSET
        if not isinstance(self.client_certificate, Unset):
            client_certificate = self.client_certificate.to_dict()

        http_auth: dict[str, Any] | Unset = UNSET
        if not isinstance(self.http_auth, Unset):
            http_auth = self.http_auth.to_dict()

        body: dict[str, Any] | Unset = UNSET
        if not isinstance(self.body, Unset):
            body = self.body.to_dict()

        files: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.files, Unset):
            files = []
            for files_item_data in self.files:
                files_item = files_item_data.to_dict()
                files.append(files_item)



        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        schedule: dict[str, Any] | Unset = UNSET
        if not isinstance(self.schedule, Unset):
            schedule = self.schedule.to_dict()

        status = self.status


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if name is not UNSET:
            field_dict["name"] = name
        if duration is not UNSET:
            field_dict["duration"] = duration
        if loop is not UNSET:
            field_dict["loop"] = loop
        if target_url is not UNSET:
            field_dict["targetUrl"] = target_url
        if http_method is not UNSET:
            field_dict["httpMethod"] = http_method
        if request_body is not UNSET:
            field_dict["requestBody"] = request_body
        if request_headers is not UNSET:
            field_dict["requestHeaders"] = request_headers
        if points is not UNSET:
            field_dict["points"] = points
        if response_script is not UNSET:
            field_dict["responseScript"] = response_script
        if init_script is not UNSET:
            field_dict["initScript"] = init_script
        if cleanup_script is not UNSET:
            field_dict["cleanupScript"] = cleanup_script
        if callback_url is not UNSET:
            field_dict["callbackUrl"] = callback_url
        if callback_secret is not UNSET:
            field_dict["callbackSecret"] = callback_secret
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
        if client_certificate is not UNSET:
            field_dict["clientCertificate"] = client_certificate
        if http_auth is not UNSET:
            field_dict["httpAuth"] = http_auth
        if body is not UNSET:
            field_dict["body"] = body
        if files is not UNSET:
            field_dict["files"] = files
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if schedule is not UNSET:
            field_dict["schedule"] = schedule
        if status is not UNSET:
            field_dict["status"] = status

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.body_spec import BodySpec
        from ..models.check_rule import CheckRule
        from ..models.client_certificate_info import ClientCertificateInfo
        from ..models.http_auth_info import HttpAuthInfo
        from ..models.http_options import HttpOptions
        from ..models.profile_file_info import ProfileFileInfo
        from ..models.profile_scenario import ProfileScenario
        from ..models.run_threshold import RunThreshold
        from ..models.scheduled_run_response import ScheduledRunResponse
        from ..models.traffic_profile_point_response import TrafficProfilePointResponse
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        name = d.pop("name", UNSET)

        duration = d.pop("duration", UNSET)

        loop = d.pop("loop", UNSET)

        target_url = d.pop("targetUrl", UNSET)

        http_method = d.pop("httpMethod", UNSET)

        request_body = d.pop("requestBody", UNSET)

        request_headers = d.pop("requestHeaders", UNSET)

        _points = d.pop("points", UNSET)
        points: list[TrafficProfilePointResponse] | Unset = UNSET
        if _points is not None and _points is not UNSET:
            points = []
            for points_item_data in _points:
                points_item = TrafficProfilePointResponse.from_dict(points_item_data)



                points.append(points_item)


        response_script = d.pop("responseScript", UNSET)

        init_script = d.pop("initScript", UNSET)

        cleanup_script = d.pop("cleanupScript", UNSET)

        callback_url = d.pop("callbackUrl", UNSET)

        callback_secret = d.pop("callbackSecret", UNSET)

        auto_alert_enabled = d.pop("autoAlertEnabled", UNSET)

        auto_alert_min_severity = d.pop("autoAlertMinSeverity", UNSET)

        auto_alert_cooldown_minutes = d.pop("autoAlertCooldownMinutes", UNSET)

        auto_alert_recipients = cast(list[str], d.pop("autoAlertRecipients", UNSET))


        variables_set_ids = cast(list[int], d.pop("variablesSetIds", UNSET))


        region = d.pop("region", UNSET)

        readiness_url = d.pop("readinessUrl", UNSET)

        interpolation_mode = d.pop("interpolationMode", UNSET)

        load_model = d.pop("loadModel", UNSET)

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




        _client_certificate = d.pop("clientCertificate", UNSET)
        client_certificate: ClientCertificateInfo | Unset
        if _client_certificate is None or isinstance(_client_certificate, Unset):
            client_certificate = UNSET
        else:
            client_certificate = ClientCertificateInfo.from_dict(_client_certificate)




        _http_auth = d.pop("httpAuth", UNSET)
        http_auth: HttpAuthInfo | Unset
        if _http_auth is None or isinstance(_http_auth, Unset):
            http_auth = UNSET
        else:
            http_auth = HttpAuthInfo.from_dict(_http_auth)




        _body = d.pop("body", UNSET)
        body: BodySpec | Unset
        if _body is None or isinstance(_body, Unset):
            body = UNSET
        else:
            body = BodySpec.from_dict(_body)




        _files = d.pop("files", UNSET)
        files: list[ProfileFileInfo] | Unset = UNSET
        if _files is not None and _files is not UNSET:
            files = []
            for files_item_data in _files:
                files_item = ProfileFileInfo.from_dict(files_item_data)



                files.append(files_item)


        _created_at = d.pop("createdAt", UNSET)
        created_at: datetime.datetime | Unset
        if _created_at is None or isinstance(_created_at, Unset):
            created_at = UNSET
        else:
            created_at = isoparse(_created_at)




        _schedule = d.pop("schedule", UNSET)
        schedule: ScheduledRunResponse | Unset
        if _schedule is None or isinstance(_schedule, Unset):
            schedule = UNSET
        else:
            schedule = ScheduledRunResponse.from_dict(_schedule)




        status = d.pop("status", UNSET)

        api_profile_response = cls(
            id=id,
            name=name,
            duration=duration,
            loop=loop,
            target_url=target_url,
            http_method=http_method,
            request_body=request_body,
            request_headers=request_headers,
            points=points,
            response_script=response_script,
            init_script=init_script,
            cleanup_script=cleanup_script,
            callback_url=callback_url,
            callback_secret=callback_secret,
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
            client_certificate=client_certificate,
            http_auth=http_auth,
            body=body,
            files=files,
            created_at=created_at,
            schedule=schedule,
            status=status,
        )


        api_profile_response.additional_properties = d
        return api_profile_response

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
