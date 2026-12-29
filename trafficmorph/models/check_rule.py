from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.check_rule_type import CheckRuleType
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="CheckRule")



@_attrs_define
class CheckRule:
    """ An assertion on every response of a step, counted as passed or failed. A response that never came back fails every
    check on its step; a request that was never sent (shed, unverified domain, chain limit) is not counted.

        Attributes:
            name (str | Unset): Name, unique per step: letters, digits, `_`, `.`, `-`, up to 32 characters. Example: status-
                ok.
            step (str | Unset): Step whose responses are checked: `primary` (the default) for the profile's own request, or
                a follow-up step name. Example: primary.
            type_ (CheckRuleType | Unset): What to check. `status`: the status matches one of `values` (`200`, `2xx`,
                `301-302`). `latency`: the response arrived within `maxMs`. `bodyContains`, `bodyNotContains`: the body
                contains, or doesn't contain, `text`. `json`: the body is JSON with a value at `path` (`data.items[0].id`),
                equal to `equals` when given. `header`: the response has `header`, equal to `equals` or containing `contains`
                when given. Body checks read at most 1 MiB of body locally and 64 KiB on remote agents; a larger body fails
                them.
            values (list[str] | Unset): `status`: codes, classes or ranges. Example: ['2xx'].
            max_ms (int | Unset): `latency`: the limit in ms. Example: 500.
            text (str | Unset): `bodyContains`, `bodyNotContains`: the text, case-sensitive.
            path (str | Unset): `json`: dot path with array indexes. Example: order.status.
            equals (str | Unset): `json`, `header`: the exact expected value. For `json`, compared with the value's text
                (`true`, `42`, `shipped`).
            header (str | Unset): `header`: the header name, case-insensitive. Example: content-type.
            contains (str | Unset): `header`: text the value must contain.
     """

    name: str | Unset = UNSET
    step: str | Unset = UNSET
    type_: CheckRuleType | Unset = UNSET
    values: list[str] | Unset = UNSET
    max_ms: int | Unset = UNSET
    text: str | Unset = UNSET
    path: str | Unset = UNSET
    equals: str | Unset = UNSET
    header: str | Unset = UNSET
    contains: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        name = self.name

        step = self.step

        type_: str | Unset = UNSET
        if not isinstance(self.type_, Unset):
            type_ = self.type_.value


        values: list[str] | Unset = UNSET
        if not isinstance(self.values, Unset):
            values = self.values



        max_ms = self.max_ms

        text = self.text

        path = self.path

        equals = self.equals

        header = self.header

        contains = self.contains


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if name is not UNSET:
            field_dict["name"] = name
        if step is not UNSET:
            field_dict["step"] = step
        if type_ is not UNSET:
            field_dict["type"] = type_
        if values is not UNSET:
            field_dict["values"] = values
        if max_ms is not UNSET:
            field_dict["maxMs"] = max_ms
        if text is not UNSET:
            field_dict["text"] = text
        if path is not UNSET:
            field_dict["path"] = path
        if equals is not UNSET:
            field_dict["equals"] = equals
        if header is not UNSET:
            field_dict["header"] = header
        if contains is not UNSET:
            field_dict["contains"] = contains

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name", UNSET)

        step = d.pop("step", UNSET)

        _type_ = d.pop("type", UNSET)
        type_: CheckRuleType | Unset
        if _type_ is None or isinstance(_type_, Unset):
            type_ = UNSET
        else:
            type_ = CheckRuleType(_type_)




        values = cast(list[str], d.pop("values", UNSET))


        max_ms = d.pop("maxMs", UNSET)

        text = d.pop("text", UNSET)

        path = d.pop("path", UNSET)

        equals = d.pop("equals", UNSET)

        header = d.pop("header", UNSET)

        contains = d.pop("contains", UNSET)

        check_rule = cls(
            name=name,
            step=step,
            type_=type_,
            values=values,
            max_ms=max_ms,
            text=text,
            path=path,
            equals=equals,
            header=header,
            contains=contains,
        )


        check_rule.additional_properties = d
        return check_rule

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
