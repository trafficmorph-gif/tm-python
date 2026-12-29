from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.bootstrap_result import BootstrapResult





T = TypeVar("T", bound="CountComparison")



@_attrs_define
class CountComparison:
    """ 
        Attributes:
            value_a (float | Unset):
            value_b (float | Unset):
            delta (float | Unset):
            bootstrap (BootstrapResult | Unset):
     """

    value_a: float | Unset = UNSET
    value_b: float | Unset = UNSET
    delta: float | Unset = UNSET
    bootstrap: BootstrapResult | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.bootstrap_result import BootstrapResult
        value_a = self.value_a

        value_b = self.value_b

        delta = self.delta

        bootstrap: dict[str, Any] | Unset = UNSET
        if not isinstance(self.bootstrap, Unset):
            bootstrap = self.bootstrap.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if value_a is not UNSET:
            field_dict["valueA"] = value_a
        if value_b is not UNSET:
            field_dict["valueB"] = value_b
        if delta is not UNSET:
            field_dict["delta"] = delta
        if bootstrap is not UNSET:
            field_dict["bootstrap"] = bootstrap

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.bootstrap_result import BootstrapResult
        d = dict(src_dict)
        value_a = d.pop("valueA", UNSET)

        value_b = d.pop("valueB", UNSET)

        delta = d.pop("delta", UNSET)

        _bootstrap = d.pop("bootstrap", UNSET)
        bootstrap: BootstrapResult | Unset
        if _bootstrap is None or isinstance(_bootstrap, Unset):
            bootstrap = UNSET
        else:
            bootstrap = BootstrapResult.from_dict(_bootstrap)




        count_comparison = cls(
            value_a=value_a,
            value_b=value_b,
            delta=delta,
            bootstrap=bootstrap,
        )


        count_comparison.additional_properties = d
        return count_comparison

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
