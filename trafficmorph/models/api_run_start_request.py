from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.profile_scenario import ProfileScenario





T = TypeVar("T", bound="ApiRunStartRequest")



@_attrs_define
class ApiRunStartRequest:
    """ Optional per-run settings. The whole body may be omitted.

        Attributes:
            region (str | Unset): Dispatch region code for this run (see `GET /api/v1/regions`). Omitted or blank: the
                profile's default `region` (local when unset). Pass `local` to force in-process dispatch.
            tags (list[str] | Unset): Tags stored on the run's history row, e.g. a release or commit id; filter with `GET
                /api/v1/history?tag=`. Normalized to lowercase `[a-z0-9._-]`. At most 20 tags of 60 characters.
            iterations (int | Unset): Ends this run once it has done this many iterations (1-10000000), or at the profile's
                `duration` if that comes first. Omitted: the profile's `iterations`. `0`: no limit for this run. In a test of
                several scenarios each of them gets this limit.
            scenarios (list[ProfileScenario] | Unset): The profiles that run together with this one, for this run only.
                Omitted: the profile's own `scenarios`. `[]`: just this profile.
     """

    region: str | Unset = UNSET
    tags: list[str] | Unset = UNSET
    iterations: int | Unset = UNSET
    scenarios: list[ProfileScenario] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.profile_scenario import ProfileScenario
        region = self.region

        tags: list[str] | Unset = UNSET
        if not isinstance(self.tags, Unset):
            tags = self.tags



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
        if region is not UNSET:
            field_dict["region"] = region
        if tags is not UNSET:
            field_dict["tags"] = tags
        if iterations is not UNSET:
            field_dict["iterations"] = iterations
        if scenarios is not UNSET:
            field_dict["scenarios"] = scenarios

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.profile_scenario import ProfileScenario
        d = dict(src_dict)
        region = d.pop("region", UNSET)

        tags = cast(list[str], d.pop("tags", UNSET))


        iterations = d.pop("iterations", UNSET)

        _scenarios = d.pop("scenarios", UNSET)
        scenarios: list[ProfileScenario] | Unset = UNSET
        if _scenarios is not None and _scenarios is not UNSET:
            scenarios = []
            for scenarios_item_data in _scenarios:
                scenarios_item = ProfileScenario.from_dict(scenarios_item_data)



                scenarios.append(scenarios_item)


        api_run_start_request = cls(
            region=region,
            tags=tags,
            iterations=iterations,
            scenarios=scenarios,
        )


        api_run_start_request.additional_properties = d
        return api_run_start_request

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
