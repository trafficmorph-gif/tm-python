from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.http_options_cookies import HttpOptionsCookies
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.http_options_hosts import HttpOptionsHosts
  from ..models.http_options_tags import HttpOptionsTags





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
            hosts (HttpOptionsHosts | Unset): DNS overrides, like curl's --resolve: host name to the IPv4 or IPv6 address
                its connections go to instead of what DNS says, for every request of the run (redirect hops and follow-ups too).
                Host, SNI and the certificate check keep the name. Up to 10. Each host must be a verified domain, and the server
                at the address must serve that domain's verification file (`/.well-known/trafficmorph-verify.txt`), checked when
                a run starts. Example: {'api.example.com': '203.0.113.10'}.
            cookies (HttpOptionsCookies | Unset): Keep cookies as a browser would: what responses set (`Set-Cookie`) goes
                back with later requests, redirect hops and follow-ups included. `iteration`: every iteration (a request with
                its redirects and follow-ups) starts without cookies, as in k6. `user`: a concurrent user keeps them between its
                iterations; in RPS mode, which has no users, the same as `iteration`. Only for your verified domains. Omit it to
                ignore cookies. Example: iteration.
            trace_sampling (float | Unset): Send a W3C `traceparent` header with every request, each starting a trace of its
                own, so your tracing backend shows the traces the run caused. The value is the share marked as sampled, 0 to 1:
                0.01 has the target record about 1% of the requests, 1 every one of them, which can overload its tracing. Hex
                digits 9-16 of each trace id are the first 8 of the run's `runId`. A request that sets its own `traceparent`
                keeps it, and follow-ups to domains you haven't verified get none. Omit it to send no header. Example: 0.01.
            request_log (int | Unset): Keep up to this many of a run's requests one by one (up to 50000), its follow-ups
                included, to download with `GET /history/{id}/requests`: time, status, error, latency by phase, bytes, failed
                checks, tags. A run with more keeps an even sample, in which failed requests are sure of half the places.
                Headers, bodies and filled-in values are never kept, but for `tags`: rows have the profile's own URL with its
                macros, and the number of the CSV row used. In a test of several scenarios the main profile's value holds for
                all of them. A run that loops keeps none, as it has no history. 0 or omitted keeps none. Example: 10000.
            tags (HttpOptionsTags | Unset): Tags of the profile's own request, for thresholds on requests with certain tags
                (a threshold's `tags`) and for the request log: up to 10, with names of 1-32 letters, digits, _ . or - and
                values of up to 100 characters. They aren't sent. A value may have the macros of the profile's variables and its
                init script, so each row of an endpoint list can bring its own. `status`, the response's, is always there and
                can't be set. Follow-ups don't inherit them: the script tags those. Example: {'type': 'api'}.
     """

    timeout_ms: int | Unset = UNSET
    max_redirects: int | Unset = UNSET
    insecure_skip_tls_verify: bool | Unset = UNSET
    hosts: HttpOptionsHosts | Unset = UNSET
    cookies: HttpOptionsCookies | Unset = UNSET
    trace_sampling: float | Unset = UNSET
    request_log: int | Unset = UNSET
    tags: HttpOptionsTags | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.http_options_hosts import HttpOptionsHosts
        from ..models.http_options_tags import HttpOptionsTags
        timeout_ms = self.timeout_ms

        max_redirects = self.max_redirects

        insecure_skip_tls_verify = self.insecure_skip_tls_verify

        hosts: dict[str, Any] | Unset = UNSET
        if not isinstance(self.hosts, Unset):
            hosts = self.hosts.to_dict()

        cookies: str | Unset = UNSET
        if not isinstance(self.cookies, Unset):
            cookies = self.cookies.value


        trace_sampling = self.trace_sampling

        request_log = self.request_log

        tags: dict[str, Any] | Unset = UNSET
        if not isinstance(self.tags, Unset):
            tags = self.tags.to_dict()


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
        if hosts is not UNSET:
            field_dict["hosts"] = hosts
        if cookies is not UNSET:
            field_dict["cookies"] = cookies
        if trace_sampling is not UNSET:
            field_dict["traceSampling"] = trace_sampling
        if request_log is not UNSET:
            field_dict["requestLog"] = request_log
        if tags is not UNSET:
            field_dict["tags"] = tags

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.http_options_hosts import HttpOptionsHosts
        from ..models.http_options_tags import HttpOptionsTags
        d = dict(src_dict)
        timeout_ms = d.pop("timeoutMs", UNSET)

        max_redirects = d.pop("maxRedirects", UNSET)

        insecure_skip_tls_verify = d.pop("insecureSkipTlsVerify", UNSET)

        _hosts = d.pop("hosts", UNSET)
        hosts: HttpOptionsHosts | Unset
        if _hosts is None or isinstance(_hosts, Unset):
            hosts = UNSET
        else:
            hosts = HttpOptionsHosts.from_dict(_hosts)




        _cookies = d.pop("cookies", UNSET)
        cookies: HttpOptionsCookies | Unset
        if _cookies is None or isinstance(_cookies, Unset):
            cookies = UNSET
        else:
            cookies = HttpOptionsCookies(_cookies)




        trace_sampling = d.pop("traceSampling", UNSET)

        request_log = d.pop("requestLog", UNSET)

        _tags = d.pop("tags", UNSET)
        tags: HttpOptionsTags | Unset
        if _tags is None or isinstance(_tags, Unset):
            tags = UNSET
        else:
            tags = HttpOptionsTags.from_dict(_tags)




        http_options = cls(
            timeout_ms=timeout_ms,
            max_redirects=max_redirects,
            insecure_skip_tls_verify=insecure_skip_tls_verify,
            hosts=hosts,
            cookies=cookies,
            trace_sampling=trace_sampling,
            request_log=request_log,
            tags=tags,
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
