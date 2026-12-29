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






T = TypeVar("T", bound="RunSummary")



@_attrs_define
class RunSummary:
    """ 
        Attributes:
            id (int | Unset):
            profile_name (str | Unset):
            started_at (datetime.datetime | Unset):
            duration_seconds (int | Unset):
            total_requests (int | Unset):
            total_errors (int | Unset):
            avg_rps (float | Unset):
            region (str | Unset):
            region_display_name (str | Unset):
            tags (list[str] | Unset):
     """

    id: int | Unset = UNSET
    profile_name: str | Unset = UNSET
    started_at: datetime.datetime | Unset = UNSET
    duration_seconds: int | Unset = UNSET
    total_requests: int | Unset = UNSET
    total_errors: int | Unset = UNSET
    avg_rps: float | Unset = UNSET
    region: str | Unset = UNSET
    region_display_name: str | Unset = UNSET
    tags: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        id = self.id

        profile_name = self.profile_name

        started_at: str | Unset = UNSET
        if not isinstance(self.started_at, Unset):
            started_at = self.started_at.isoformat()

        duration_seconds = self.duration_seconds

        total_requests = self.total_requests

        total_errors = self.total_errors

        avg_rps = self.avg_rps

        region = self.region

        region_display_name = self.region_display_name

        tags: list[str] | Unset = UNSET
        if not isinstance(self.tags, Unset):
            tags = self.tags




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if profile_name is not UNSET:
            field_dict["profileName"] = profile_name
        if started_at is not UNSET:
            field_dict["startedAt"] = started_at
        if duration_seconds is not UNSET:
            field_dict["durationSeconds"] = duration_seconds
        if total_requests is not UNSET:
            field_dict["totalRequests"] = total_requests
        if total_errors is not UNSET:
            field_dict["totalErrors"] = total_errors
        if avg_rps is not UNSET:
            field_dict["avgRps"] = avg_rps
        if region is not UNSET:
            field_dict["region"] = region
        if region_display_name is not UNSET:
            field_dict["regionDisplayName"] = region_display_name
        if tags is not UNSET:
            field_dict["tags"] = tags

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        profile_name = d.pop("profileName", UNSET)

        _started_at = d.pop("startedAt", UNSET)
        started_at: datetime.datetime | Unset
        if _started_at is None or isinstance(_started_at, Unset):
            started_at = UNSET
        else:
            started_at = isoparse(_started_at)




        duration_seconds = d.pop("durationSeconds", UNSET)

        total_requests = d.pop("totalRequests", UNSET)

        total_errors = d.pop("totalErrors", UNSET)

        avg_rps = d.pop("avgRps", UNSET)

        region = d.pop("region", UNSET)

        region_display_name = d.pop("regionDisplayName", UNSET)

        tags = cast(list[str], d.pop("tags", UNSET))


        run_summary = cls(
            id=id,
            profile_name=profile_name,
            started_at=started_at,
            duration_seconds=duration_seconds,
            total_requests=total_requests,
            total_errors=total_errors,
            avg_rps=avg_rps,
            region=region,
            region_display_name=region_display_name,
            tags=tags,
        )


        run_summary.additional_properties = d
        return run_summary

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
