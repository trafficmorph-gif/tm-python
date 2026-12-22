from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset







T = TypeVar("T", bound="HttpOptionsHosts")



@_attrs_define
class HttpOptionsHosts:
    """ DNS overrides, like curl's --resolve: host name to the IPv4 or IPv6 address its connections go to instead of what
    DNS says, for every request of the run (redirect hops and follow-ups too). Host, SNI and the certificate check keep
    the name. Up to 10. Each host must be a verified domain, and the server at the address must serve that domain's
    verification file (`/.well-known/trafficmorph-verify.txt`), checked when a run starts.

        Example:
            {'api.example.com': '203.0.113.10'}

     """

    additional_properties: dict[str, str] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        
        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        http_options_hosts = cls(
        )


        http_options_hosts.additional_properties = d
        return http_options_hosts

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> str:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: str) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
