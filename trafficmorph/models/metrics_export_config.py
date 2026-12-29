from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.metrics_export_config_temporality import MetricsExportConfigTemporality
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.metrics_export_status import MetricsExportStatus





T = TypeVar("T", bound="MetricsExportConfig")



@_attrs_define
class MetricsExportConfig:
    """ The account's metrics export settings. Header values are never returned, only their names.

        Attributes:
            configured (bool | Unset): False until settings have been saved; the other settings fields are then null.
            allowed (bool | Unset): Whether the account's plan includes metrics export (Team, Business, or any self-hosted
                install). Saved settings are kept but unused while false.
            endpoint (str | Unset): OTLP/HTTP metrics endpoint, including its path (usually ending in `/v1/metrics`).
            header_names (list[str] | Unset): Names of the headers sent with each export.
            interval_seconds (int | Unset): Seconds between exports while a run is live (5-60).
            temporality (MetricsExportConfigTemporality | Unset): `CUMULATIVE` (running totals; required by Prometheus) or
                `DELTA`.
            enabled (bool | Unset): Whether runs export. Send test works either way.
            status (MetricsExportStatus | Unset): Outcome of recent metrics exports.
     """

    configured: bool | Unset = UNSET
    allowed: bool | Unset = UNSET
    endpoint: str | Unset = UNSET
    header_names: list[str] | Unset = UNSET
    interval_seconds: int | Unset = UNSET
    temporality: MetricsExportConfigTemporality | Unset = UNSET
    enabled: bool | Unset = UNSET
    status: MetricsExportStatus | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.metrics_export_status import MetricsExportStatus
        configured = self.configured

        allowed = self.allowed

        endpoint = self.endpoint

        header_names: list[str] | Unset = UNSET
        if not isinstance(self.header_names, Unset):
            header_names = self.header_names



        interval_seconds = self.interval_seconds

        temporality: str | Unset = UNSET
        if not isinstance(self.temporality, Unset):
            temporality = self.temporality.value


        enabled = self.enabled

        status: dict[str, Any] | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if configured is not UNSET:
            field_dict["configured"] = configured
        if allowed is not UNSET:
            field_dict["allowed"] = allowed
        if endpoint is not UNSET:
            field_dict["endpoint"] = endpoint
        if header_names is not UNSET:
            field_dict["headerNames"] = header_names
        if interval_seconds is not UNSET:
            field_dict["intervalSeconds"] = interval_seconds
        if temporality is not UNSET:
            field_dict["temporality"] = temporality
        if enabled is not UNSET:
            field_dict["enabled"] = enabled
        if status is not UNSET:
            field_dict["status"] = status

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.metrics_export_status import MetricsExportStatus
        d = dict(src_dict)
        configured = d.pop("configured", UNSET)

        allowed = d.pop("allowed", UNSET)

        endpoint = d.pop("endpoint", UNSET)

        header_names = cast(list[str], d.pop("headerNames", UNSET))


        interval_seconds = d.pop("intervalSeconds", UNSET)

        _temporality = d.pop("temporality", UNSET)
        temporality: MetricsExportConfigTemporality | Unset
        if _temporality is None or isinstance(_temporality, Unset):
            temporality = UNSET
        else:
            temporality = MetricsExportConfigTemporality(_temporality)




        enabled = d.pop("enabled", UNSET)

        _status = d.pop("status", UNSET)
        status: MetricsExportStatus | Unset
        if _status is None or isinstance(_status, Unset):
            status = UNSET
        else:
            status = MetricsExportStatus.from_dict(_status)




        metrics_export_config = cls(
            configured=configured,
            allowed=allowed,
            endpoint=endpoint,
            header_names=header_names,
            interval_seconds=interval_seconds,
            temporality=temporality,
            enabled=enabled,
            status=status,
        )


        metrics_export_config.additional_properties = d
        return metrics_export_config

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
