from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.histogram_bin import HistogramBin





T = TypeVar("T", bound="BootstrapResult")



@_attrs_define
class BootstrapResult:
    """ 
        Attributes:
            bins (list[HistogramBin] | Unset):
            current_percentile (float | Unset):
            ci_95_low (float | Unset):
            ci_95_high (float | Unset):
            significant (bool | Unset):
            p_value (float | Unset):
     """

    bins: list[HistogramBin] | Unset = UNSET
    current_percentile: float | Unset = UNSET
    ci_95_low: float | Unset = UNSET
    ci_95_high: float | Unset = UNSET
    significant: bool | Unset = UNSET
    p_value: float | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.histogram_bin import HistogramBin
        bins: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.bins, Unset):
            bins = []
            for bins_item_data in self.bins:
                bins_item = bins_item_data.to_dict()
                bins.append(bins_item)



        current_percentile = self.current_percentile

        ci_95_low = self.ci_95_low

        ci_95_high = self.ci_95_high

        significant = self.significant

        p_value = self.p_value


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if bins is not UNSET:
            field_dict["bins"] = bins
        if current_percentile is not UNSET:
            field_dict["currentPercentile"] = current_percentile
        if ci_95_low is not UNSET:
            field_dict["ci95Low"] = ci_95_low
        if ci_95_high is not UNSET:
            field_dict["ci95High"] = ci_95_high
        if significant is not UNSET:
            field_dict["significant"] = significant
        if p_value is not UNSET:
            field_dict["pValue"] = p_value

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.histogram_bin import HistogramBin
        d = dict(src_dict)
        _bins = d.pop("bins", UNSET)
        bins: list[HistogramBin] | Unset = UNSET
        if _bins is not None and _bins is not UNSET:
            bins = []
            for bins_item_data in _bins:
                bins_item = HistogramBin.from_dict(bins_item_data)



                bins.append(bins_item)


        current_percentile = d.pop("currentPercentile", UNSET)

        ci_95_low = d.pop("ci95Low", UNSET)

        ci_95_high = d.pop("ci95High", UNSET)

        significant = d.pop("significant", UNSET)

        p_value = d.pop("pValue", UNSET)

        bootstrap_result = cls(
            bins=bins,
            current_percentile=current_percentile,
            ci_95_low=ci_95_low,
            ci_95_high=ci_95_high,
            significant=significant,
            p_value=p_value,
        )


        bootstrap_result.additional_properties = d
        return bootstrap_result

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
