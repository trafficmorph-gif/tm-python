from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.history_profile_option import HistoryProfileOption





T = TypeVar("T", bound="ApiHistoryFiltersResponse")



@_attrs_define
class ApiHistoryFiltersResponse:
    """ Values accepted by the `GET /api/v1/history` query filters. `profiles`, `regions` and `tags` are drawn from the
    caller's run history, so each one matches at least one stored run; `triggeredBy` and `autoVerdicts` are the fixed
    value sets.

        Attributes:
            profiles (list[HistoryProfileOption] | Unset): Profiles that have at least one run in history, sorted by name.
                Includes profiles deleted since; use `id` as the `profileId` filter.
            regions (list[str] | Unset): Region codes runs were dispatched from, sorted (`local` for the in-process region).
                Use as the `region` filter.
            tags (list[str] | Unset): Every tag applied to at least one run, sorted. Use as the `tag` filter.
            triggered_by (list[str] | Unset): Accepted `triggeredBy` values: `api` (public API), `manual` (web UI),
                `scheduled` (schedule slot).
            auto_verdicts (list[str] | Unset): Accepted `autoVerdict` values: the regression verdict against the profile's
                baseline run.
     """

    profiles: list[HistoryProfileOption] | Unset = UNSET
    regions: list[str] | Unset = UNSET
    tags: list[str] | Unset = UNSET
    triggered_by: list[str] | Unset = UNSET
    auto_verdicts: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.history_profile_option import HistoryProfileOption
        profiles: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.profiles, Unset):
            profiles = []
            for profiles_item_data in self.profiles:
                profiles_item = profiles_item_data.to_dict()
                profiles.append(profiles_item)



        regions: list[str] | Unset = UNSET
        if not isinstance(self.regions, Unset):
            regions = self.regions



        tags: list[str] | Unset = UNSET
        if not isinstance(self.tags, Unset):
            tags = self.tags



        triggered_by: list[str] | Unset = UNSET
        if not isinstance(self.triggered_by, Unset):
            triggered_by = self.triggered_by



        auto_verdicts: list[str] | Unset = UNSET
        if not isinstance(self.auto_verdicts, Unset):
            auto_verdicts = self.auto_verdicts




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if profiles is not UNSET:
            field_dict["profiles"] = profiles
        if regions is not UNSET:
            field_dict["regions"] = regions
        if tags is not UNSET:
            field_dict["tags"] = tags
        if triggered_by is not UNSET:
            field_dict["triggeredBy"] = triggered_by
        if auto_verdicts is not UNSET:
            field_dict["autoVerdicts"] = auto_verdicts

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.history_profile_option import HistoryProfileOption
        d = dict(src_dict)
        _profiles = d.pop("profiles", UNSET)
        profiles: list[HistoryProfileOption] | Unset = UNSET
        if _profiles is not None and _profiles is not UNSET:
            profiles = []
            for profiles_item_data in _profiles:
                profiles_item = HistoryProfileOption.from_dict(profiles_item_data)



                profiles.append(profiles_item)


        regions = cast(list[str], d.pop("regions", UNSET))


        tags = cast(list[str], d.pop("tags", UNSET))


        triggered_by = cast(list[str], d.pop("triggeredBy", UNSET))


        auto_verdicts = cast(list[str], d.pop("autoVerdicts", UNSET))


        api_history_filters_response = cls(
            profiles=profiles,
            regions=regions,
            tags=tags,
            triggered_by=triggered_by,
            auto_verdicts=auto_verdicts,
        )


        api_history_filters_response.additional_properties = d
        return api_history_filters_response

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
