from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="RunStatusBucket")



@_attrs_define
class RunStatusBucket:
    """ Most recent 5-second buckets, oldest first (at most 12, i.e. one minute).

        Attributes:
            t (float | Unset): Elapsed seconds at the middle of the bucket.
            rps (float | Unset):
            ok_ratio (float | Unset): Fraction of responses that were 2xx.
            bad_ratio (float | Unset): Fraction of responses that were 4xx/5xx or connection failures.
            p_50_ms (float | Unset):
            p_95_ms (float | Unset):
            p_99_ms (float | Unset):
     """

    t: float | Unset = UNSET
    rps: float | Unset = UNSET
    ok_ratio: float | Unset = UNSET
    bad_ratio: float | Unset = UNSET
    p_50_ms: float | Unset = UNSET
    p_95_ms: float | Unset = UNSET
    p_99_ms: float | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        t = self.t

        rps = self.rps

        ok_ratio = self.ok_ratio

        bad_ratio = self.bad_ratio

        p_50_ms = self.p_50_ms

        p_95_ms = self.p_95_ms

        p_99_ms = self.p_99_ms


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if t is not UNSET:
            field_dict["t"] = t
        if rps is not UNSET:
            field_dict["rps"] = rps
        if ok_ratio is not UNSET:
            field_dict["okRatio"] = ok_ratio
        if bad_ratio is not UNSET:
            field_dict["badRatio"] = bad_ratio
        if p_50_ms is not UNSET:
            field_dict["p50Ms"] = p_50_ms
        if p_95_ms is not UNSET:
            field_dict["p95Ms"] = p_95_ms
        if p_99_ms is not UNSET:
            field_dict["p99Ms"] = p_99_ms

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        t = d.pop("t", UNSET)

        rps = d.pop("rps", UNSET)

        ok_ratio = d.pop("okRatio", UNSET)

        bad_ratio = d.pop("badRatio", UNSET)

        p_50_ms = d.pop("p50Ms", UNSET)

        p_95_ms = d.pop("p95Ms", UNSET)

        p_99_ms = d.pop("p99Ms", UNSET)

        run_status_bucket = cls(
            t=t,
            rps=rps,
            ok_ratio=ok_ratio,
            bad_ratio=bad_ratio,
            p_50_ms=p_50_ms,
            p_95_ms=p_95_ms,
            p_99_ms=p_99_ms,
        )


        run_status_bucket.additional_properties = d
        return run_status_bucket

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
