from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="ClientCertificateRequest")



@_attrs_define
class ClientCertificateRequest:
    """ A client certificate to present to servers that ask for one. Send either `certificatePem` and `privateKeyPem`, or
    `pkcs12Base64` and `password`. Stored encrypted; the key is never returned.

        Attributes:
            certificate_pem (str | Unset): The certificate in PEM, optionally followed by its intermediate CAs.
            private_key_pem (str | Unset): The private key in PEM, unencrypted PKCS#8 (`-----BEGIN PRIVATE KEY-----`).
                Convert an older RSA or EC key with `openssl pkcs8 -topk8 -nocrypt -in key.pem`.
            pkcs_12_base_64 (str | Unset): A PKCS#12 file (.p12, .pfx) in base64, holding the key and its certificate.
            password (str | Unset): The PKCS#12 file's password. Used to open it, never stored.
     """

    certificate_pem: str | Unset = UNSET
    private_key_pem: str | Unset = UNSET
    pkcs_12_base_64: str | Unset = UNSET
    password: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        certificate_pem = self.certificate_pem

        private_key_pem = self.private_key_pem

        pkcs_12_base_64 = self.pkcs_12_base_64

        password = self.password


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if certificate_pem is not UNSET:
            field_dict["certificatePem"] = certificate_pem
        if private_key_pem is not UNSET:
            field_dict["privateKeyPem"] = private_key_pem
        if pkcs_12_base_64 is not UNSET:
            field_dict["pkcs12Base64"] = pkcs_12_base_64
        if password is not UNSET:
            field_dict["password"] = password

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        certificate_pem = d.pop("certificatePem", UNSET)

        private_key_pem = d.pop("privateKeyPem", UNSET)

        pkcs_12_base_64 = d.pop("pkcs12Base64", UNSET)

        password = d.pop("password", UNSET)

        client_certificate_request = cls(
            certificate_pem=certificate_pem,
            private_key_pem=private_key_pem,
            pkcs_12_base_64=pkcs_12_base_64,
            password=password,
        )


        client_certificate_request.additional_properties = d
        return client_certificate_request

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
