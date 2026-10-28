from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="AccountFeatures")



@_attrs_define
class AccountFeatures:
    """ Plan-gated capabilities available to this account.

        Attributes:
            remote_regions (bool | Unset): Runs may be dispatched from regions other than `local` (`GET /api/v1/regions`
                lists them). When false, a non-local `region` is rejected with 400.
            lifecycle_scripts (bool | Unset): Profiles may carry init and cleanup scripts. When false, saving or starting a
                profile with either script returns 400. Response scripts are available on every plan.
            domain_verification_required (bool | Unset): Runs may only target domains verified via `/api/v1/domains`. False
                only for administrator accounts.
            metrics_export (bool | Unset): Live run metrics can be pushed to an OTLP endpoint (`/api/v1/account/metrics-
                export`). When false, saving export settings returns 400.
     """

    remote_regions: bool | Unset = UNSET
    lifecycle_scripts: bool | Unset = UNSET
    domain_verification_required: bool | Unset = UNSET
    metrics_export: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        remote_regions = self.remote_regions

        lifecycle_scripts = self.lifecycle_scripts

        domain_verification_required = self.domain_verification_required

        metrics_export = self.metrics_export


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if remote_regions is not UNSET:
            field_dict["remoteRegions"] = remote_regions
        if lifecycle_scripts is not UNSET:
            field_dict["lifecycleScripts"] = lifecycle_scripts
        if domain_verification_required is not UNSET:
            field_dict["domainVerificationRequired"] = domain_verification_required
        if metrics_export is not UNSET:
            field_dict["metricsExport"] = metrics_export

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        remote_regions = d.pop("remoteRegions", UNSET)

        lifecycle_scripts = d.pop("lifecycleScripts", UNSET)

        domain_verification_required = d.pop("domainVerificationRequired", UNSET)

        metrics_export = d.pop("metricsExport", UNSET)

        account_features = cls(
            remote_regions=remote_regions,
            lifecycle_scripts=lifecycle_scripts,
            domain_verification_required=domain_verification_required,
            metrics_export=metrics_export,
        )


        account_features.additional_properties = d
        return account_features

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
