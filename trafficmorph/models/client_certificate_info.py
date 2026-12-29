from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from dateutil.parser import isoparse
from typing import cast
import datetime






T = TypeVar("T", bound="ClientCertificateInfo")



@_attrs_define
class ClientCertificateInfo:
    """ The profile's client certificate for mutual TLS: which one it is, never the key.

        Attributes:
            subject (str | Unset): Subject of the certificate, e.g. `CN=load-test,O=Example`.
            issuer (str | Unset): Issuer of the certificate.
            not_before (datetime.datetime | Unset):
            not_after (datetime.datetime | Unset):
            sha256 (str | Unset): SHA-256 fingerprint of the certificate, lower-case hex, as `openssl x509 -noout
                -fingerprint -sha256` shows it (without the colons).
            warnings (list[str] | Unset): Why it might not work, e.g. it has expired; empty when none.
     """

    subject: str | Unset = UNSET
    issuer: str | Unset = UNSET
    not_before: datetime.datetime | Unset = UNSET
    not_after: datetime.datetime | Unset = UNSET
    sha256: str | Unset = UNSET
    warnings: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        subject = self.subject

        issuer = self.issuer

        not_before: str | Unset = UNSET
        if not isinstance(self.not_before, Unset):
            not_before = self.not_before.isoformat()

        not_after: str | Unset = UNSET
        if not isinstance(self.not_after, Unset):
            not_after = self.not_after.isoformat()

        sha256 = self.sha256

        warnings: list[str] | Unset = UNSET
        if not isinstance(self.warnings, Unset):
            warnings = self.warnings




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if subject is not UNSET:
            field_dict["subject"] = subject
        if issuer is not UNSET:
            field_dict["issuer"] = issuer
        if not_before is not UNSET:
            field_dict["notBefore"] = not_before
        if not_after is not UNSET:
            field_dict["notAfter"] = not_after
        if sha256 is not UNSET:
            field_dict["sha256"] = sha256
        if warnings is not UNSET:
            field_dict["warnings"] = warnings

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        subject = d.pop("subject", UNSET)

        issuer = d.pop("issuer", UNSET)

        _not_before = d.pop("notBefore", UNSET)
        not_before: datetime.datetime | Unset
        if _not_before is None or isinstance(_not_before, Unset):
            not_before = UNSET
        else:
            not_before = isoparse(_not_before)




        _not_after = d.pop("notAfter", UNSET)
        not_after: datetime.datetime | Unset
        if _not_after is None or isinstance(_not_after, Unset):
            not_after = UNSET
        else:
            not_after = isoparse(_not_after)




        sha256 = d.pop("sha256", UNSET)

        warnings = cast(list[str], d.pop("warnings", UNSET))


        client_certificate_info = cls(
            subject=subject,
            issuer=issuer,
            not_before=not_before,
            not_after=not_after,
            sha256=sha256,
            warnings=warnings,
        )


        client_certificate_info.additional_properties = d
        return client_certificate_info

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
