from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.run_threshold import RunThreshold





T = TypeVar("T", bound="UpdateThresholdsRequest")



@_attrs_define
class UpdateThresholdsRequest:
    """ 
        Attributes:
            thresholds (list[RunThreshold]): The profile's complete new set of thresholds; `[]` removes them. Required: a
                body without it (e.g. a mistyped key) is rejected rather than read as `[]`.
     """

    thresholds: list[RunThreshold]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.run_threshold import RunThreshold
        thresholds = []
        for thresholds_item_data in self.thresholds:
            thresholds_item = thresholds_item_data.to_dict()
            thresholds.append(thresholds_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "thresholds": thresholds,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.run_threshold import RunThreshold
        d = dict(src_dict)
        thresholds = []
        _thresholds = d.pop("thresholds")
        for thresholds_item_data in (_thresholds):
            thresholds_item = RunThreshold.from_dict(thresholds_item_data)



            thresholds.append(thresholds_item)


        update_thresholds_request = cls(
            thresholds=thresholds,
        )


        update_thresholds_request.additional_properties = d
        return update_thresholds_request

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
