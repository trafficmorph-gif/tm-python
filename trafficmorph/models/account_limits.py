from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="AccountLimits")



@_attrs_define
class AccountLimits:
    """ Effective limits for this account: the plan's defaults with any per-account admin overrides applied.

        Attributes:
            max_rps (int | Unset): Account-wide requests-per-second cap, shared by all of the account's concurrently running
                profiles (including follow-up requests sent from response scripts). Curve points above it are accepted; dispatch
                is clamped to the cap. 0 = no cap. Example: 1500.
            max_profile_rps (int | None | Unset): Per-run requests-per-second cap applied to each profile's curve on top of
                `maxRps`. Null = no per-run cap (only `maxRps` applies).
            max_concurrent_runs (int | Unset): How many runs may be `RUNNING` or `PAUSED` at the same time. Starting another
                returns 400 "Concurrent run limit reached"; restarting a profile that is already running replaces its run and
                needs no free slot. 0 = no cap. Example: 5.
            max_profiles (int | Unset): Maximum saved profiles. Creating one more returns 400 "Profile limit reached".
                Example: 200.
            max_scheduled_runs (int | Unset): Maximum schedule slots (day-of-week + time entries) across all profiles.
                Example: 100.
            max_notify_emails (int | Unset): Maximum recipient addresses per list: a schedule's notify emails and a
                profile's regression-alert recipients. Example: 10.
            max_variables_sets (int | Unset): Maximum uploaded variables sets (CSV data sets). Example: 25.
            history_retention_days (int | None | Unset): Days run history is kept before the nightly cleanup deletes it.
                Null when the account has no own setting and the server-wide default applies. Example: 30.
            max_request_bytes (int | Unset): Maximum UTF-8 size of a profile's `requestBody` plus its `requestHeaders` JSON
                string. Checked when a profile is saved and when a run starts. 0 = no cap. Example: 262144.
            max_request_headers_bytes (int | Unset): Maximum UTF-8 size of the `requestHeaders` JSON string. 0 = no cap.
                Example: 65536.
            max_request_header_count (int | Unset): Maximum number of request headers. 0 = no cap. Example: 64.
            max_request_header_bytes (int | Unset): Maximum UTF-8 size of one header line: name + value + 4 bytes for the `:
                ` separator and line break. 0 = no cap. Example: 8192.
            api_requests_per_minute (int | Unset): Public-API calls allowed per user in a sliding 60-second window, shared
                by all of the account's API keys. Beyond it the API answers 429 with a `Retry-After` header. Example: 60.
     """

    max_rps: int | Unset = UNSET
    max_profile_rps: int | None | Unset = UNSET
    max_concurrent_runs: int | Unset = UNSET
    max_profiles: int | Unset = UNSET
    max_scheduled_runs: int | Unset = UNSET
    max_notify_emails: int | Unset = UNSET
    max_variables_sets: int | Unset = UNSET
    history_retention_days: int | None | Unset = UNSET
    max_request_bytes: int | Unset = UNSET
    max_request_headers_bytes: int | Unset = UNSET
    max_request_header_count: int | Unset = UNSET
    max_request_header_bytes: int | Unset = UNSET
    api_requests_per_minute: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        max_rps = self.max_rps

        max_profile_rps: int | None | Unset
        if isinstance(self.max_profile_rps, Unset):
            max_profile_rps = UNSET
        else:
            max_profile_rps = self.max_profile_rps

        max_concurrent_runs = self.max_concurrent_runs

        max_profiles = self.max_profiles

        max_scheduled_runs = self.max_scheduled_runs

        max_notify_emails = self.max_notify_emails

        max_variables_sets = self.max_variables_sets

        history_retention_days: int | None | Unset
        if isinstance(self.history_retention_days, Unset):
            history_retention_days = UNSET
        else:
            history_retention_days = self.history_retention_days

        max_request_bytes = self.max_request_bytes

        max_request_headers_bytes = self.max_request_headers_bytes

        max_request_header_count = self.max_request_header_count

        max_request_header_bytes = self.max_request_header_bytes

        api_requests_per_minute = self.api_requests_per_minute


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if max_rps is not UNSET:
            field_dict["maxRps"] = max_rps
        if max_profile_rps is not UNSET:
            field_dict["maxProfileRps"] = max_profile_rps
        if max_concurrent_runs is not UNSET:
            field_dict["maxConcurrentRuns"] = max_concurrent_runs
        if max_profiles is not UNSET:
            field_dict["maxProfiles"] = max_profiles
        if max_scheduled_runs is not UNSET:
            field_dict["maxScheduledRuns"] = max_scheduled_runs
        if max_notify_emails is not UNSET:
            field_dict["maxNotifyEmails"] = max_notify_emails
        if max_variables_sets is not UNSET:
            field_dict["maxVariablesSets"] = max_variables_sets
        if history_retention_days is not UNSET:
            field_dict["historyRetentionDays"] = history_retention_days
        if max_request_bytes is not UNSET:
            field_dict["maxRequestBytes"] = max_request_bytes
        if max_request_headers_bytes is not UNSET:
            field_dict["maxRequestHeadersBytes"] = max_request_headers_bytes
        if max_request_header_count is not UNSET:
            field_dict["maxRequestHeaderCount"] = max_request_header_count
        if max_request_header_bytes is not UNSET:
            field_dict["maxRequestHeaderBytes"] = max_request_header_bytes
        if api_requests_per_minute is not UNSET:
            field_dict["apiRequestsPerMinute"] = api_requests_per_minute

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        max_rps = d.pop("maxRps", UNSET)

        def _parse_max_profile_rps(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        max_profile_rps = _parse_max_profile_rps(d.pop("maxProfileRps", UNSET))


        max_concurrent_runs = d.pop("maxConcurrentRuns", UNSET)

        max_profiles = d.pop("maxProfiles", UNSET)

        max_scheduled_runs = d.pop("maxScheduledRuns", UNSET)

        max_notify_emails = d.pop("maxNotifyEmails", UNSET)

        max_variables_sets = d.pop("maxVariablesSets", UNSET)

        def _parse_history_retention_days(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        history_retention_days = _parse_history_retention_days(d.pop("historyRetentionDays", UNSET))


        max_request_bytes = d.pop("maxRequestBytes", UNSET)

        max_request_headers_bytes = d.pop("maxRequestHeadersBytes", UNSET)

        max_request_header_count = d.pop("maxRequestHeaderCount", UNSET)

        max_request_header_bytes = d.pop("maxRequestHeaderBytes", UNSET)

        api_requests_per_minute = d.pop("apiRequestsPerMinute", UNSET)

        account_limits = cls(
            max_rps=max_rps,
            max_profile_rps=max_profile_rps,
            max_concurrent_runs=max_concurrent_runs,
            max_profiles=max_profiles,
            max_scheduled_runs=max_scheduled_runs,
            max_notify_emails=max_notify_emails,
            max_variables_sets=max_variables_sets,
            history_retention_days=history_retention_days,
            max_request_bytes=max_request_bytes,
            max_request_headers_bytes=max_request_headers_bytes,
            max_request_header_count=max_request_header_count,
            max_request_header_bytes=max_request_header_bytes,
            api_requests_per_minute=api_requests_per_minute,
        )


        account_limits.additional_properties = d
        return account_limits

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
