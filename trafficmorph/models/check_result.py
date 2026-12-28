from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="CheckResult")



@_attrs_define
class CheckResult:
    """ Pass/fail counts of one check over a run.

        Attributes:
            step (str | Unset): `primary` or the follow-up step name.
            name (str | Unset):
            pass_ (int | Unset):
            fail (int | Unset):
            scenario (str | Unset): The scenario whose check this is, in a test of several; absent otherwise.
     """

    step: str | Unset = UNSET
    name: str | Unset = UNSET
    pass_: int | Unset = UNSET
    fail: int | Unset = UNSET
    scenario: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        step = self.step

        name = self.name

        pass_ = self.pass_

        fail = self.fail

        scenario = self.scenario


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if step is not UNSET:
            field_dict["step"] = step
        if name is not UNSET:
            field_dict["name"] = name
        if pass_ is not UNSET:
            field_dict["pass"] = pass_
        if fail is not UNSET:
            field_dict["fail"] = fail
        if scenario is not UNSET:
            field_dict["scenario"] = scenario

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        step = d.pop("step", UNSET)

        name = d.pop("name", UNSET)

        pass_ = d.pop("pass", UNSET)

        fail = d.pop("fail", UNSET)

        scenario = d.pop("scenario", UNSET)

        check_result = cls(
            step=step,
            name=name,
            pass_=pass_,
            fail=fail,
            scenario=scenario,
        )


        check_result.additional_properties = d
        return check_result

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
