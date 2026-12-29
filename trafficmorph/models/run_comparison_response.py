from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.count_comparison import CountComparison
  from ..models.run_comparison_response_latency import RunComparisonResponseLatency
  from ..models.run_comparison_response_response_code_comparisons import RunComparisonResponseResponseCodeComparisons
  from ..models.run_summary import RunSummary
  from ..models.scenario_comparison import ScenarioComparison





T = TypeVar("T", bound="RunComparisonResponse")



@_attrs_define
class RunComparisonResponse:
    """ 
        Attributes:
            run_a (RunSummary | Unset):
            run_b (RunSummary | Unset):
            latency (RunComparisonResponseLatency | Unset):
            success_comparison (CountComparison | Unset):
            error_comparison (CountComparison | Unset):
            response_code_comparisons (RunComparisonResponseResponseCodeComparisons | Unset):
            scenarios (list[ScenarioComparison] | Unset):
     """

    run_a: RunSummary | Unset = UNSET
    run_b: RunSummary | Unset = UNSET
    latency: RunComparisonResponseLatency | Unset = UNSET
    success_comparison: CountComparison | Unset = UNSET
    error_comparison: CountComparison | Unset = UNSET
    response_code_comparisons: RunComparisonResponseResponseCodeComparisons | Unset = UNSET
    scenarios: list[ScenarioComparison] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.count_comparison import CountComparison
        from ..models.run_comparison_response_latency import RunComparisonResponseLatency
        from ..models.run_comparison_response_response_code_comparisons import RunComparisonResponseResponseCodeComparisons
        from ..models.run_summary import RunSummary
        from ..models.scenario_comparison import ScenarioComparison
        run_a: dict[str, Any] | Unset = UNSET
        if not isinstance(self.run_a, Unset):
            run_a = self.run_a.to_dict()

        run_b: dict[str, Any] | Unset = UNSET
        if not isinstance(self.run_b, Unset):
            run_b = self.run_b.to_dict()

        latency: dict[str, Any] | Unset = UNSET
        if not isinstance(self.latency, Unset):
            latency = self.latency.to_dict()

        success_comparison: dict[str, Any] | Unset = UNSET
        if not isinstance(self.success_comparison, Unset):
            success_comparison = self.success_comparison.to_dict()

        error_comparison: dict[str, Any] | Unset = UNSET
        if not isinstance(self.error_comparison, Unset):
            error_comparison = self.error_comparison.to_dict()

        response_code_comparisons: dict[str, Any] | Unset = UNSET
        if not isinstance(self.response_code_comparisons, Unset):
            response_code_comparisons = self.response_code_comparisons.to_dict()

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
        if run_a is not UNSET:
            field_dict["runA"] = run_a
        if run_b is not UNSET:
            field_dict["runB"] = run_b
        if latency is not UNSET:
            field_dict["latency"] = latency
        if success_comparison is not UNSET:
            field_dict["successComparison"] = success_comparison
        if error_comparison is not UNSET:
            field_dict["errorComparison"] = error_comparison
        if response_code_comparisons is not UNSET:
            field_dict["responseCodeComparisons"] = response_code_comparisons
        if scenarios is not UNSET:
            field_dict["scenarios"] = scenarios

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.count_comparison import CountComparison
        from ..models.run_comparison_response_latency import RunComparisonResponseLatency
        from ..models.run_comparison_response_response_code_comparisons import RunComparisonResponseResponseCodeComparisons
        from ..models.run_summary import RunSummary
        from ..models.scenario_comparison import ScenarioComparison
        d = dict(src_dict)
        _run_a = d.pop("runA", UNSET)
        run_a: RunSummary | Unset
        if _run_a is None or isinstance(_run_a, Unset):
            run_a = UNSET
        else:
            run_a = RunSummary.from_dict(_run_a)




        _run_b = d.pop("runB", UNSET)
        run_b: RunSummary | Unset
        if _run_b is None or isinstance(_run_b, Unset):
            run_b = UNSET
        else:
            run_b = RunSummary.from_dict(_run_b)




        _latency = d.pop("latency", UNSET)
        latency: RunComparisonResponseLatency | Unset
        if _latency is None or isinstance(_latency, Unset):
            latency = UNSET
        else:
            latency = RunComparisonResponseLatency.from_dict(_latency)




        _success_comparison = d.pop("successComparison", UNSET)
        success_comparison: CountComparison | Unset
        if _success_comparison is None or isinstance(_success_comparison, Unset):
            success_comparison = UNSET
        else:
            success_comparison = CountComparison.from_dict(_success_comparison)




        _error_comparison = d.pop("errorComparison", UNSET)
        error_comparison: CountComparison | Unset
        if _error_comparison is None or isinstance(_error_comparison, Unset):
            error_comparison = UNSET
        else:
            error_comparison = CountComparison.from_dict(_error_comparison)




        _response_code_comparisons = d.pop("responseCodeComparisons", UNSET)
        response_code_comparisons: RunComparisonResponseResponseCodeComparisons | Unset
        if _response_code_comparisons is None or isinstance(_response_code_comparisons, Unset):
            response_code_comparisons = UNSET
        else:
            response_code_comparisons = RunComparisonResponseResponseCodeComparisons.from_dict(_response_code_comparisons)




        _scenarios = d.pop("scenarios", UNSET)
        scenarios: list[ScenarioComparison] | Unset = UNSET
        if _scenarios is not None and _scenarios is not UNSET:
            scenarios = []
            for scenarios_item_data in _scenarios:
                scenarios_item = ScenarioComparison.from_dict(scenarios_item_data)



                scenarios.append(scenarios_item)


        run_comparison_response = cls(
            run_a=run_a,
            run_b=run_b,
            latency=latency,
            success_comparison=success_comparison,
            error_comparison=error_comparison,
            response_code_comparisons=response_code_comparisons,
            scenarios=scenarios,
        )


        run_comparison_response.additional_properties = d
        return run_comparison_response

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
