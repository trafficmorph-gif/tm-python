from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.run_scenario_result_latency_series_item_additional_property import RunScenarioResultLatencySeriesItemAdditionalProperty





T = TypeVar("T", bound="RunScenarioResultLatencySeriesItem")



@_attrs_define
class RunScenarioResultLatencySeriesItem:
    """ Latency percentiles over the test's time, as the run's `latencySeries`. Only in a finished run's details.

     """

    additional_properties: dict[str, RunScenarioResultLatencySeriesItemAdditionalProperty] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.run_scenario_result_latency_series_item_additional_property import RunScenarioResultLatencySeriesItemAdditionalProperty
        
        field_dict: dict[str, Any] = {}
        for prop_name, prop in self.additional_properties.items():
            field_dict[prop_name] = prop.to_dict()


        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.run_scenario_result_latency_series_item_additional_property import RunScenarioResultLatencySeriesItemAdditionalProperty
        d = dict(src_dict)
        run_scenario_result_latency_series_item = cls(
        )


        additional_properties = {}
        for prop_name, prop_dict in d.items():
            additional_property = RunScenarioResultLatencySeriesItemAdditionalProperty.from_dict(prop_dict)



            additional_properties[prop_name] = additional_property

        run_scenario_result_latency_series_item.additional_properties = additional_properties
        return run_scenario_result_latency_series_item

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> RunScenarioResultLatencySeriesItemAdditionalProperty:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: RunScenarioResultLatencySeriesItemAdditionalProperty) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
