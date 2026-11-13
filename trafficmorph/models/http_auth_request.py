from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.http_auth_request_type import HttpAuthRequestType






T = TypeVar("T", bound="HttpAuthRequest")



@_attrs_define
class HttpAuthRequest:
    """ Credentials the profile's requests answer HTTP authentication with. Stored encrypted; only the type is ever
    returned.

        Attributes:
            type_ (HttpAuthRequestType): `basic` sends the credentials on every request to the target. `digest` answers the
                server's challenge (RFC 7616: MD5, SHA-256 or SHA-512-256, qop `auth` or `auth-int`); the first request to each
                host takes an extra round trip to learn it.
            username (str): The username. A Basic username can't contain `:`.
            password (str): The password; may be empty.
     """

    type_: HttpAuthRequestType
    username: str
    password: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        type_ = self.type_.value

        username = self.username

        password = self.password


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "type": type_,
            "username": username,
            "password": password,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        type_ = HttpAuthRequestType(d.pop("type"))




        username = d.pop("username")

        password = d.pop("password")

        http_auth_request = cls(
            type_=type_,
            username=username,
            password=password,
        )


        http_auth_request.additional_properties = d
        return http_auth_request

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
