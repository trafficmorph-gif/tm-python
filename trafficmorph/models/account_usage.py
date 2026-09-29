from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="AccountUsage")



@_attrs_define
class AccountUsage:
    """ Current consumption of the account's limits.

        Attributes:
            used_requests (int | Unset): Requests sent this calendar month (UTC), including requests of runs still in
                flight. Example: 1250000.
            included_requests (int | Unset): Monthly request quota. Once `usedRequests` reaches it, starting a run returns
                409 `USAGE_LIMIT_REACHED` and looping runs complete at the end of their current iteration; a run already in
                flight is not cut short. 0 = no monthly quota (always 0 in `SELF_HOSTED`). Example: 30000000.
            active_run_count (int | Unset): Runs currently `RUNNING` or `PAUSED`; compare with `limits.maxConcurrentRuns`.
            profile_count (int | Unset): Saved profiles; compare with `limits.maxProfiles`.
            scheduled_run_count (int | Unset): Schedule slots in use; compare with `limits.maxScheduledRuns`.
            variables_set_count (int | Unset): Uploaded variables sets; compare with `limits.maxVariablesSets`.
     """

    used_requests: int | Unset = UNSET
    included_requests: int | Unset = UNSET
    active_run_count: int | Unset = UNSET
    profile_count: int | Unset = UNSET
    scheduled_run_count: int | Unset = UNSET
    variables_set_count: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        used_requests = self.used_requests

        included_requests = self.included_requests

        active_run_count = self.active_run_count

        profile_count = self.profile_count

        scheduled_run_count = self.scheduled_run_count

        variables_set_count = self.variables_set_count


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if used_requests is not UNSET:
            field_dict["usedRequests"] = used_requests
        if included_requests is not UNSET:
            field_dict["includedRequests"] = included_requests
        if active_run_count is not UNSET:
            field_dict["activeRunCount"] = active_run_count
        if profile_count is not UNSET:
            field_dict["profileCount"] = profile_count
        if scheduled_run_count is not UNSET:
            field_dict["scheduledRunCount"] = scheduled_run_count
        if variables_set_count is not UNSET:
            field_dict["variablesSetCount"] = variables_set_count

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        used_requests = d.pop("usedRequests", UNSET)

        included_requests = d.pop("includedRequests", UNSET)

        active_run_count = d.pop("activeRunCount", UNSET)

        profile_count = d.pop("profileCount", UNSET)

        scheduled_run_count = d.pop("scheduledRunCount", UNSET)

        variables_set_count = d.pop("variablesSetCount", UNSET)

        account_usage = cls(
            used_requests=used_requests,
            included_requests=included_requests,
            active_run_count=active_run_count,
            profile_count=profile_count,
            scheduled_run_count=scheduled_run_count,
            variables_set_count=variables_set_count,
        )


        account_usage.additional_properties = d
        return account_usage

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
