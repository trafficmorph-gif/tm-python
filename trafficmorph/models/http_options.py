from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="HttpOptions")



@_attrs_define
class HttpOptions:
    """ HTTP client options for the profile's requests. Omit a field for the default.

        Attributes:
            timeout_ms (int | Unset): Time each request may take, in ms (100-60000), from sending it until its body has
                arrived, redirects included. Default 5000. Example: 10000.
            max_redirects (int | Unset): Redirects (301, 302, 303, 307, 308) to follow per request (0-10). Default 0: a
                redirect is the response. Every hop is a request: it counts toward load on the target and toward your quota. A
                hop to a domain you haven't verified isn't followed. Example: 5.
            insecure_skip_tls_verify (bool | Unset): Accept any server certificate and host name, as k6's
                insecureSkipTLSVerify does: for targets with self-signed or internal certificates. Traffic is still encrypted,
                but anyone in between could read or change it. Default false.
     """

    timeout_ms: int | Unset = UNSET
    max_redirects: int | Unset = UNSET
    insecure_skip_tls_verify: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        timeout_ms = self.timeout_ms

        max_redirects = self.max_redirects

        insecure_skip_tls_verify = self.insecure_skip_tls_verify


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if timeout_ms is not UNSET:
            field_dict["timeoutMs"] = timeout_ms
        if max_redirects is not UNSET:
            field_dict["maxRedirects"] = max_redirects
        if insecure_skip_tls_verify is not UNSET:
            field_dict["insecureSkipTlsVerify"] = insecure_skip_tls_verify

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        timeout_ms = d.pop("timeoutMs", UNSET)

        max_redirects = d.pop("maxRedirects", UNSET)

        insecure_skip_tls_verify = d.pop("insecureSkipTlsVerify", UNSET)

        http_options = cls(
            timeout_ms=timeout_ms,
            max_redirects=max_redirects,
            insecure_skip_tls_verify=insecure_skip_tls_verify,
        )


        http_options.additional_properties = d
        return http_options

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
