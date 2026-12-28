from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="ProfileScenario")



@_attrs_define
class ProfileScenario:
    """ Another saved profile that runs together with this one, as a scenario of the same test.

        Attributes:
            profile_id (int | Unset): The profile to run. Its request, curve, load model, `iterations`, scripts, variables,
                HTTP options, credentials, files, checks and thresholds apply to its scenario; its region, schedule, callback,
                alerts and own `scenarios` don't. Example: 17.
            name (str | Unset): The scenario's name in results, up to 120 characters and unique in the test. Omitted: the
                profile's name. Needed to run the same profile twice. Example: search.
            start_delay_seconds (int | Unset): Seconds after the test's start at which this scenario starts: 0-3600, in
                steps of 5. Omitted: 0. Example: 30.
            profile_name (str | Unset): The profile's current name; ignored in requests.
     """

    profile_id: int | Unset = UNSET
    name: str | Unset = UNSET
    start_delay_seconds: int | Unset = UNSET
    profile_name: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        profile_id = self.profile_id

        name = self.name

        start_delay_seconds = self.start_delay_seconds

        profile_name = self.profile_name


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if profile_id is not UNSET:
            field_dict["profileId"] = profile_id
        if name is not UNSET:
            field_dict["name"] = name
        if start_delay_seconds is not UNSET:
            field_dict["startDelaySeconds"] = start_delay_seconds
        if profile_name is not UNSET:
            field_dict["profileName"] = profile_name

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        profile_id = d.pop("profileId", UNSET)

        name = d.pop("name", UNSET)

        start_delay_seconds = d.pop("startDelaySeconds", UNSET)

        profile_name = d.pop("profileName", UNSET)

        profile_scenario = cls(
            profile_id=profile_id,
            name=name,
            start_delay_seconds=start_delay_seconds,
            profile_name=profile_name,
        )


        profile_scenario.additional_properties = d
        return profile_scenario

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
