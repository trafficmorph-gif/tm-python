from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.metrics_export_config_request_temporality import MetricsExportConfigRequestTemporality
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.metrics_export_config_request_headers import MetricsExportConfigRequestHeaders





T = TypeVar("T", bound="MetricsExportConfigRequest")



@_attrs_define
class MetricsExportConfigRequest:
    """ Creates or updates the metrics export settings. Omitted or null fields keep their saved value.

        Attributes:
            endpoint (str | Unset): OTLP/HTTP metrics endpoint, including its path. Required on first save. No credentials,
                query string or fragment: put API keys in `headers`. Must be https on the hosted service. Example:
                https://otlp.example.com/v1/metrics.
            headers (MetricsExportConfigRequestHeaders | Unset): Headers sent with each export, e.g. the backend's
                `Authorization`. Replaces all saved headers; `{}` removes them; omit to keep them. At most 10. Values are stored
                encrypted and never returned.
            interval_seconds (int | Unset): Seconds between exports while a run is live, 5-60. Defaults to 10.
            temporality (MetricsExportConfigRequestTemporality | Unset): Defaults to `CUMULATIVE`.
            enabled (bool | Unset): Defaults to true.
     """

    endpoint: str | Unset = UNSET
    headers: MetricsExportConfigRequestHeaders | Unset = UNSET
    interval_seconds: int | Unset = UNSET
    temporality: MetricsExportConfigRequestTemporality | Unset = UNSET
    enabled: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.metrics_export_config_request_headers import MetricsExportConfigRequestHeaders
        endpoint = self.endpoint

        headers: dict[str, Any] | Unset = UNSET
        if not isinstance(self.headers, Unset):
            headers = self.headers.to_dict()

        interval_seconds = self.interval_seconds

        temporality: str | Unset = UNSET
        if not isinstance(self.temporality, Unset):
            temporality = self.temporality.value


        enabled = self.enabled


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if endpoint is not UNSET:
            field_dict["endpoint"] = endpoint
        if headers is not UNSET:
            field_dict["headers"] = headers
        if interval_seconds is not UNSET:
            field_dict["intervalSeconds"] = interval_seconds
        if temporality is not UNSET:
            field_dict["temporality"] = temporality
        if enabled is not UNSET:
            field_dict["enabled"] = enabled

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.metrics_export_config_request_headers import MetricsExportConfigRequestHeaders
        d = dict(src_dict)
        endpoint = d.pop("endpoint", UNSET)

        _headers = d.pop("headers", UNSET)
        headers: MetricsExportConfigRequestHeaders | Unset
        if _headers is None or isinstance(_headers, Unset):
            headers = UNSET
        else:
            headers = MetricsExportConfigRequestHeaders.from_dict(_headers)




        interval_seconds = d.pop("intervalSeconds", UNSET)

        _temporality = d.pop("temporality", UNSET)
        temporality: MetricsExportConfigRequestTemporality | Unset
        if _temporality is None or isinstance(_temporality, Unset):
            temporality = UNSET
        else:
            temporality = MetricsExportConfigRequestTemporality(_temporality)




        enabled = d.pop("enabled", UNSET)

        metrics_export_config_request = cls(
            endpoint=endpoint,
            headers=headers,
            interval_seconds=interval_seconds,
            temporality=temporality,
            enabled=enabled,
        )


        metrics_export_config_request.additional_properties = d
        return metrics_export_config_request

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
